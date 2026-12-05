#!/usr/bin/env python3
"""Run one input through the same responder twice and refuse the measurement when the replies differ.

Measured 2026-12-04: f16 against itself produced two different 25-fact lists at temperature 0 on 16
CPU threads. A single-run A/B on sampled text therefore cannot attribute anything - the difference
it reports may be the sampler, the thread schedule, or the change under test, and nothing in the
record says which. This gate costs about a second and stands in front of every accuracy claim:
the same input goes in, and if the responder does not return the same text twice, there is no
measurement to report.

Responder contract (any program, so the gate is not married to one engine):

    <command>          receives the prompt on stdin, writes one reply on stdout, exits 0.

The command is run through the shell, so `python my_responder.py --url http://127.0.0.1:8080`
works as written. Comparison is on the reply text after normalising line endings and trailing
blank lines - that framing is not a token. Every other character difference is a refusal.

Usage:
    python tools/check-determinism.py --cmd "<responder>" --input prompt.txt [--repeat 2]
    python tools/check-determinism.py --cmd "<responder>" --text "one sentence"
    python tools/check-determinism.py --selftest

Options:
    --label NAME     name printed in the pass/refusal line (default: the command)
    --repeat N       how many runs of the one input (default 2, the minimum)
    --timeout SEC    per-run deadline (default 600)
    --report PATH    write a JSON record of an agreeing run; on disagreement NOTHING is written,
                     because a divergent run is not a measurement.

Exit codes:
    0  every run returned the same reply (and, with --report, the record was written)
    1  REFUSED: two runs of one input produced different replies, or every run was empty;
       the divergence is named
    2  the responder itself failed (non-zero exit, timeout, unreadable input) - never green

Non-vacuity: every invocation runs the selftest first unless --no-selftest is passed. The selftest
seeds throwaway responders in a temporary directory and requires, through this same CLI as a
subprocess, that a stable one passes, a one-token flip is refused by name at the diverging
character, a crashing responder exits 2, a silent one is refused as empty, and a refused run
writes no report. A determinism gate that has never been shown a refusal is green over nothing
(README rule 7).
"""
import argparse
import hashlib
import json
import os
import shlex
import subprocess
import sys
import tempfile

STABLE = '''\
import sys
sys.stdin.read()
sys.stdout.write("the answer is 42\\n")
'''

FLIP = '''\
import os, sys
sys.stdin.read()
here = os.path.dirname(os.path.abspath(__file__))
state = os.path.join(here, "flip.count")
n = int(open(state).read()) if os.path.exists(state) else 0
open(state, "w").write(str(n + 1))
sys.stdout.write("the answer is %d\\n" % (42 if n % 2 == 0 else 24))
'''

BOOM = '''\
import sys
sys.stdin.read()
sys.stderr.write("responder exploded\\n")
sys.exit(3)
'''

SILENT = '''\
import sys
sys.stdin.read()
'''


def normalize(reply):
    """Return the reply with framing differences removed: line endings, trailing blank lines."""
    return reply.replace('\r\n', '\n').replace('\r', '\n').rstrip('\n')


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


def run_responder(cmd, prompt, timeout):
    """Return (reply, None) or (None, why). A responder failure is never a green run."""
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    try:
        p = subprocess.run(cmd, shell=True, input=prompt, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return None, 'timed out after %ss' % timeout
    except OSError as e:
        return None, 'could not start (%s)' % e
    if p.returncode != 0:
        err = (p.stderr or '').strip().replace('\n', ' ')[:200]
        return None, 'exited %d%s' % (p.returncode, ' (stderr: %s)' % err if err else '')
    return p.stdout, None


def first_difference(a, b):
    n = min(len(a), len(b))
    i = 0
    while i < n and a[i] == b[i]:
        i += 1
    return i


def token_at(text, i, span=40):
    """The whitespace-delimited token starting at i, repr-quoted; '<end>' past the end."""
    if i >= len(text):
        return '<end of reply>'
    if text[i].isspace():
        return repr(text[i])
    j = i
    while j < len(text) and not text[j].isspace() and j - i < span:
        j += 1
    return repr(text[i:j])


def window(text, i, before=10, after=20):
    return text[max(0, i - before):i + after]


def gate(cmd, prompt, label, repeat, timeout, report):
    """Run the one input `repeat` times and return 0 (identical), 1 (REFUSED) or 2 (responder failed)."""
    prompt_bytes = len(prompt.encode('utf-8'))
    print('check-determinism: %s: %d run(s) of one input (sha256=%s, %d bytes)'
          % (label, repeat, digest(prompt), prompt_bytes))
    replies = []
    for run_no in range(1, repeat + 1):
        out, why = run_responder(cmd, prompt, timeout)
        if why:
            print('check-determinism: responder FAILED on run %d: %s' % (run_no, why))
            print('check-determinism: a failed responder is not a measurement')
            return 2
        reply = normalize(out)
        replies.append(reply)
        print('  run %d: %d bytes, sha256=%s' % (run_no, len(reply), digest(reply)))

    reference = replies[0]
    if not reference.strip():
        print('check-determinism: REFUSED %s: every run returned an empty reply - nothing to measure'
              % label)
        if report:
            print('  report not written: %s' % report)
        return 1
    differing = []
    seen = {reference}
    for run_no, reply in enumerate(replies[1:], start=2):
        if reply not in seen:
            seen.add(reply)
            differing.append((run_no, reply))
    if differing:
        print('check-determinism: REFUSED %s: %d run(s) of one input produced %d different replies'
              % (label, repeat, len(set(replies))))
        for run_no, reply in differing[:3]:
            i = first_difference(reference, reply)
            print('  first difference: run 1 vs run %d at character %d' % (run_no, i))
            print('    run 1: %r  token %s' % (window(reference, i), token_at(reference, i)))
            print('    run %d: %r  token %s' % (run_no, window(reply, i), token_at(reply, i)))
        print('  a difference between two runs of one input cannot be attributed to a change')
        if report:
            print('  report not written: %s (a divergent run is not a measurement)' % report)
        return 1

    print('check-determinism: %s: identical across %d run(s) - deterministic '
          '(reply sha256=%s, %d bytes)' % (label, repeat, digest(reference), len(reference)))
    if report:
        parent = os.path.dirname(os.path.abspath(report))
        os.makedirs(parent, exist_ok=True)
        record = {
            'label': label,
            'command': cmd,
            'input_sha256': digest(prompt),
            'input_bytes': prompt_bytes,
            'runs': repeat,
            'deterministic': True,
            'reply_sha256': digest(reference),
            'reply': reference,
        }
        with open(report, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(record, f, indent=1, ensure_ascii=False)
            f.write('\n')
        print('  report written: %s' % report)
    print('check-determinism: ok')
    return 0


def quote(path):
    return '"%s"' % path if os.name == 'nt' else shlex.quote(path)


def selftest():
    """Prove, through this CLI, that a one-token flip is refused and a stable reply passes."""
    script = os.path.abspath(__file__)
    failures = []

    def expect(name, cond, detail):
        print('  selftest %-9s %s' % (name + ':', 'ok' if cond else 'FAILED - ' + detail))
        if not cond:
            failures.append(name)

    with tempfile.TemporaryDirectory(prefix='check-determinism-') as tmp:
        for name, body in (('stable.py', STABLE), ('flip.py', FLIP), ('boom.py', BOOM),
                           ('silent.py', SILENT)):
            path = os.path.join(tmp, name)
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                f.write(body)

        def run(label, report=None, repeat=2):
            cmd = '%s %s' % (quote(sys.executable), quote(os.path.join(tmp, label + '.py')))
            argv = [sys.executable, script, '--cmd', cmd, '--label', label,
                    '--text', 'What is the answer?', '--repeat', str(repeat),
                    '--timeout', '120', '--no-selftest']
            if report:
                argv += ['--report', report]
            return subprocess.run(argv, capture_output=True, text=True, encoding='utf-8',
                                  errors='replace', timeout=600)

        stable_report = os.path.join(tmp, 'stable.json')
        stable = run('stable', report=stable_report)
        expect('stable', stable.returncode == 0 and 'deterministic' in stable.stdout,
               'a responder that returns the same text twice exited %d\n%s'
               % (stable.returncode, stable.stdout + stable.stderr))
        record_ok = False
        if os.path.isfile(stable_report):
            with open(stable_report, encoding='utf-8') as f:
                record_ok = json.load(f).get('deterministic') is True
        expect('report', record_ok, 'an agreeing run wrote no deterministic report')

        flip_report = os.path.join(tmp, 'flip.json')
        flip = run('flip', report=flip_report)
        refused_by_name = ('REFUSED flip' in flip.stdout)
        named_tokens = ("token '42'" in flip.stdout and "token '24'" in flip.stdout)
        expect('flip', flip.returncode == 1 and refused_by_name and named_tokens,
               'a one-token flip did not exit 1 naming flip and its tokens (exit %d)\n%s'
               % (flip.returncode, flip.stdout + flip.stderr))
        expect('no-report', not os.path.exists(flip_report),
               'a refused run still wrote %s' % flip_report)

        boom = run('boom')
        expect('crash', boom.returncode == 2 and 'FAILED' in boom.stdout,
               'a crashing responder exited %d instead of 2\n%s'
               % (boom.returncode, boom.stdout + boom.stderr))

        distinct = run('flip', repeat=3)
        expect('repeat', distinct.returncode == 1 and '3 run(s)' in distinct.stdout,
               '--repeat 3 did not compare three runs (exit %d)\n%s'
               % (distinct.returncode, distinct.stdout + distinct.stderr))

        silent = run('silent')
        expect('silent', silent.returncode == 1 and 'empty reply' in silent.stdout,
               'two empty replies were not refused (exit %d)\n%s'
               % (silent.returncode, silent.stdout + silent.stderr))

    if failures:
        print('check-determinism: SELFTEST FAILED: %s' % ', '.join(failures))
        return False
    print('check-determinism: selftest ok (stable passed; one-token flip REFUSED by name; '
          'refusal wrote no report; crashing responder exited 2; three runs compared; '
          'two empty replies refused)')
    return True


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(errors='replace')
    ap = argparse.ArgumentParser(
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description='Run one input through one responder twice; refuse to report when the replies differ.')
    ap.add_argument('--cmd', help='responder command: prompt on stdin, one reply on stdout, exit 0')
    ap.add_argument('--input', help='file holding the prompt (UTF-8)')
    ap.add_argument('--text', help='the prompt itself')
    ap.add_argument('--label', help='name shown in the pass/refusal line (default: the command)')
    ap.add_argument('--repeat', type=int, default=2, help='runs of the one input (default 2)')
    ap.add_argument('--timeout', type=float, default=600.0, help='per-run deadline in seconds')
    ap.add_argument('--report', help='write a JSON record of an agreeing run; nothing on refusal')
    ap.add_argument('--selftest', action='store_true',
                    help='prove a one-token flip is refused and a stable reply passes, then exit')
    ap.add_argument('--no-selftest', action='store_true', help=argparse.SUPPRESS)
    a = ap.parse_args()

    if a.selftest or not a.no_selftest:
        if not selftest():
            return 1
        if a.selftest:
            return 0

    if not a.cmd:
        ap.error('--cmd is required: a responder that reads the prompt on stdin and prints one reply (--selftest needs neither)')
    if bool(a.input) == bool(a.text):
        ap.error('give exactly one of --input FILE or --text PROMPT')
    if a.repeat < 2:
        ap.error('--repeat must be at least 2: one run cannot disagree with itself')

    if a.text is not None:
        prompt = a.text
    else:
        try:
            with open(a.input, 'rb') as f:
                prompt = f.read().decode('utf-8-sig')
        except (OSError, UnicodeDecodeError) as e:
            print('check-determinism: input %r unreadable: %s' % (a.input, e))
            return 2

    return gate(a.cmd, prompt, a.label or a.cmd, a.repeat, a.timeout, a.report)


if __name__ == '__main__':
    sys.exit(main())
