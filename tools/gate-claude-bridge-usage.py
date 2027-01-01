#!/usr/bin/env python3
"""Gate for claude-bridge-keeps-usage-across-zero-chunks (2026-12-31).

An OpenAI-compatible stream can report usage 21/2 and then an intermediate 0/0 chunk before the final totals.
The translator must keep the last non-zero prompt/completion counts across a zero chunk, a later non-zero chunk
replaces them, and a stream that ENDS on zero usage after having reported usage is refused by name - an SSE
`error` event naming zero usage and no normal `message_stop` - instead of finishing with 0 tokens.

Fails at base: `StreamTranslator.usage` (:318-324) assigns any non-None count, including 0, and `finish()` emits
those totals with no validation.
"""
import importlib.util
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRIDGE = os.path.join(REPO, 'tools', 'claude-bridge.py')

fails = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        fails.append(msg)


def load():
    spec = importlib.util.spec_from_file_location('claude_bridge_gate', BRIDGE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Out:
    def __init__(self):
        self.chunks = []

    def write(self, b):
        self.chunks.append(b)


def events(out):
    text = b''.join(out.chunks).decode('utf-8', 'replace')
    evs = []
    for block in text.split('\n\n'):
        name = None
        payload = None
        for line in block.splitlines():
            if line.startswith('event: '):
                name = line[7:].strip()
            elif line.startswith('data: '):
                try:
                    payload = json.loads(line[6:])
                except ValueError:
                    payload = None
        if name:
            evs.append((name, payload))
    return evs


def usage_of(out):
    for name, payload in events(out):
        if name == 'message_delta' and isinstance(payload, dict):
            return payload.get('usage') or {}
    return {}


mod = load()

# A zero-usage chunk after a reported total keeps the total.
out = Out()
t = mod.StreamTranslator('m', out.write)
t.text('hi')
t.usage({'prompt_tokens': 21, 'completion_tokens': 2})
t.usage({'prompt_tokens': 0, 'completion_tokens': 0})
t.finish()
u = usage_of(out)
check(u.get('input_tokens') == 21 and u.get('output_tokens') == 2,
      'a zero-usage chunk after 21/2 keeps message_delta usage 21/2 (got %r)' % (u,))

# A later non-zero chunk replaces the kept total.
out = Out()
t = mod.StreamTranslator('m', out.write)
t.text('hi')
t.usage({'prompt_tokens': 21, 'completion_tokens': 2})
t.usage({'prompt_tokens': 0, 'completion_tokens': 0})
t.usage({'prompt_tokens': 30, 'completion_tokens': 5})
t.finish()
u = usage_of(out)
check(u.get('input_tokens') == 30 and u.get('output_tokens') == 5,
      'a later non-zero chunk replaces the kept total (got %r)' % (u,))

# A stream that ends on zero usage after reporting usage is refused by name.
out = Out()
t = mod.StreamTranslator('m', out.write)
t.text('hi')
t.usage({'prompt_tokens': 21, 'completion_tokens': 2})
t.usage({'prompt_tokens': 0, 'completion_tokens': 0})
t.finish()
evs = events(out)
names = [n for n, _ in evs]
check('error' in names and 'message_stop' not in names,
      'a stream ending on zero usage after reporting usage emits an error event and no message_stop (events: %r)' % (names,))
errs = [p for n, p in evs if n == 'error']
check(any('zero' in json.dumps(p or {}).lower() for p in errs),
      'the error event names zero usage (payloads: %r)' % (errs,))

# The module's own selftest stays green.
rc = subprocess.run([sys.executable, BRIDGE, '--selftest'], capture_output=True, text=True)
tail = ((rc.stdout or '') + (rc.stderr or '')).strip().splitlines()[-1:]
check(rc.returncode == 0, 'claude-bridge.py --selftest exits 0 (exit %d: %s)' % (rc.returncode, tail))

if fails:
    print('gate: FAILED - %d check(s) failed' % len(fails))
    sys.exit(1)
print('gate: OK - the bridge keeps usage across a zero chunk and refuses a stream that ends on zero usage')
sys.exit(0)
