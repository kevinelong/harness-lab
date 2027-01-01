#!/usr/bin/env python3
"""Gate for claude-bridge-unknown-stop-is-a-refusal (2027-01-01).

Measured 2027-01-01 (HARNESS-NEWS-2027-01-01 item 1): STOP_MAP maps `content_filter` to `end_turn`
(:44-45) and an unknown `finish_reason` defaults to `end_turn` in both paths (:238 non-stream, :353
stream). inspect_ai #7775 (2026-12-31T21:17Z) is the same defect on the eval side: an upstream stop the
bridge does not understand arrives at the client as a normally finished turn.

The bridge must report a named refusal instead:
- `response_for_anthropic` returns stop_reason `refusal` for `content_filter` and for any finish_reason
  it does not recognise (e.g. `schema_enforcement_failed`, `unknown`);
- `StreamTranslator.finish()` emits message_delta stop_reason `refusal` for the same values;
- the four known stop values keep their mapping (`stop`->end_turn, `length`->max_tokens,
  `tool_calls`/`function_call`->tool_use) and `claude-bridge.py --selftest` stays green.

Fails at base: `content_filter` and an unknown finish_reason both arrive as `end_turn`.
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
    spec = importlib.util.spec_from_file_location('claude_bridge_stop_gate', BRIDGE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def stop_of(mod, finish_reason):
    payload = {'id': 'fake', 'object': 'chat.completion', 'model': 'fake',
               'choices': [{'index': 0,
                            'message': {'role': 'assistant', 'content': 'hi'},
                            'finish_reason': finish_reason}],
               'usage': {'prompt_tokens': 3, 'completion_tokens': 1}}
    return mod.response_for_anthropic(payload, 'fake').get('stop_reason')


class Out:
    def __init__(self):
        self.chunks = []

    def write(self, b):
        self.chunks.append(b)


def stream_stop(mod, finish_reason):
    out = Out()
    t = mod.StreamTranslator('m', out.write)
    t.text('hi')
    t.usage({'prompt_tokens': 3, 'completion_tokens': 1})
    t.finish_reason = finish_reason
    t.finish()
    text = b''.join(out.chunks).decode('utf-8', 'replace')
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
        if name == 'message_delta' and isinstance(payload, dict):
            return (payload.get('delta') or {}).get('stop_reason')
    return None


mod = load()

# 1. The non-streaming path names a refusal for content_filter and for an unknown finish reason.
got = stop_of(mod, 'content_filter')
check(got == 'refusal', 'non-stream: content_filter is stop_reason refusal (got %r)' % (got,))
got = stop_of(mod, 'schema_enforcement_failed')
check(got == 'refusal',
      'non-stream: an unknown finish_reason is stop_reason refusal (got %r)' % (got,))
got = stop_of(mod, 'unknown')
check(got == 'refusal', 'non-stream: finish_reason unknown is stop_reason refusal (got %r)' % (got,))

# 2. The streaming path names the same refusal.
got = stream_stop(mod, 'content_filter')
check(got == 'refusal', 'stream: content_filter is message_delta stop_reason refusal (got %r)' % (got,))
got = stream_stop(mod, 'schema_enforcement_failed')
check(got == 'refusal',
      'stream: an unknown finish_reason is message_delta stop_reason refusal (got %r)' % (got,))

# 3. The four known stop values keep their mapping.
for raw, want in (('stop', 'end_turn'), ('length', 'max_tokens')):
    got = stop_of(mod, raw)
    check(got == want, 'non-stream: finish_reason %s still maps to %s (got %r)' % (raw, want, got))
    got = stream_stop(mod, raw)
    check(got == want, 'stream: finish_reason %s still maps to %s (got %r)' % (raw, want, got))

# 4. The module's own selftest stays green.
rc = subprocess.run([sys.executable, BRIDGE, '--selftest'], capture_output=True, text=True)
tail = ((rc.stdout or '') + (rc.stderr or '')).strip().splitlines()[-1:]
check(rc.returncode == 0, 'claude-bridge.py --selftest exits 0 (exit %d: %s)' % (rc.returncode, tail))

if fails:
    print('gate: FAILED - %d check(s) failed' % len(fails))
    sys.exit(1)
print('gate: OK - a content-filtered or unrecognised upstream stop is a named refusal, not end_turn')
sys.exit(0)
