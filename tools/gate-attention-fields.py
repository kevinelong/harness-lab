#!/usr/bin/env python3
"""Gate for harness-compare-writes-attention-fields-into-attempts.

Fails at base: tools/attention-fields.py does not exist.

The contract read here is the row's contract:

  tools/attention-fields.py --selftest
      exit 0 and print both interruptions and review_minutes.
  tools/attention-fields.py --interruptions <transcript>
      print one JSON integer on stdout: the number of lines in the transcript matching the prompt-marker regex
      (?i)\\b(approve|approval|allow this command|permission request)\\b. 0 is a measured count for a transcript
      that exists and contains none; a missing transcript exits non-zero and names the file.
  tools/attention-fields.py --review-minutes <sidecar.json> --key <harness/task/session>
      print one JSON number, or JSON null with a named reason when the key is absent - never an invented 0.
  tools/harness-compare.py
      loads tools/attention-fields.py, carries --review-minutes <sidecar.json> on the command line, and writes
      `interruptions` and `review_minutes` into each attempt record.
  docs/evidence/harness-compare-writes-attention-fields-into-attempts.md
      states the prompt markers, the sidecar schema, and what stays `not captured`.
"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, 'tools', 'attention-fields.py')
EVIDENCE = os.path.join(
    ROOT, 'docs', 'evidence',
    'harness-compare-writes-attention-fields-into-attempts.md')


def _run(args):
    return subprocess.run([sys.executable, TOOL] + args, cwd=ROOT,
                          capture_output=True, text=True, timeout=60)


def _json_value(text):
    """The last non-empty stdout line parsed as JSON, or a sentinel when it does not parse."""
    for line in reversed((text or '').splitlines()):
        line = line.strip()
        if not line:
            continue
        try:
            return True, json.loads(line)
        except ValueError:
            continue
    return False, None


def _write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    return path


def main():
    missing = []
    if not os.path.isfile(TOOL):
        print('gate: FAIL - tools/attention-fields.py is missing')
        sys.exit(1)

    p = _run(['--selftest'])
    out = (p.stdout or '') + '\n' + (p.stderr or '')
    if p.returncode != 0:
        missing.append('attention-fields.py --selftest exit %d' % p.returncode)
    for key in ('interruptions', 'review_minutes'):
        if key not in out:
            missing.append('selftest output does not print %s' % key)

    with tempfile.TemporaryDirectory(prefix='attention-fields-gate-') as td:
        t1 = _write(os.path.join(td, 'one.txt'),
                    'hello\nApprove running `cargo test`? [y/N]\nbuild ok\n')
        t2 = _write(os.path.join(td, 'three.txt'),
                    'Approve x\nAllow this command? (y/n)\napproval required\nno prompt here\n')
        t3 = _write(os.path.join(td, 'none.txt'),
                    'plain model output\nno interaction\n')
        cases = [(t1, 1), (t2, 3), (t3, 0)]
        for path, expect in cases:
            q = _run(['--interruptions', path])
            ok, value = _json_value(q.stdout)
            if q.returncode != 0:
                missing.append('--interruptions %s exit %d' % (os.path.basename(path), q.returncode))
            elif not ok or value != expect:
                missing.append('--interruptions %s printed %r, expected %d'
                               % (os.path.basename(path), value, expect))
        q = _run(['--interruptions', os.path.join(td, 'absent.txt')])
        if q.returncode == 0:
            missing.append('--interruptions on a missing transcript exited 0')
        elif 'absent.txt' not in ((q.stdout or '') + (q.stderr or '')):
            missing.append('--interruptions on a missing transcript did not name the file')

        sidecar = _write(os.path.join(td, 'review.json'),
                         json.dumps({'omp/task-a/s1': 4.5, 'codex/task-b/s2': 12}))
        q = _run(['--review-minutes', sidecar, '--key', 'omp/task-a/s1'])
        ok, value = _json_value(q.stdout)
        if q.returncode != 0 or not ok or value != 4.5:
            missing.append('--review-minutes omp/task-a/s1 printed %r (exit %d), expected 4.5'
                           % (value, q.returncode))
        q = _run(['--review-minutes', sidecar, '--key', 'omp/missing/s1'])
        ok, value = _json_value(q.stdout)
        if q.returncode != 0 or not ok or value is not None:
            missing.append('--review-minutes on an absent key printed %r (exit %d), expected null'
                           % (value, q.returncode))
        if 'omp/missing/s1' not in ((q.stdout or '') + (q.stderr or '')):
            missing.append('--review-minutes on an absent key did not name the key it looked for')

    src = open(os.path.join(ROOT, 'tools', 'harness-compare.py'), encoding='utf-8').read()
    if 'attention-fields' not in src and 'attention_fields' not in src:
        missing.append('harness-compare.py does not load tools/attention-fields.py')
    if '--review-minutes' not in src:
        missing.append('harness-compare.py carries no --review-minutes <sidecar.json> option')
    for key in ("'interruptions'", "'review_minutes'", '"interruptions"', '"review_minutes"'):
        if key not in src:
            continue
        break
    else:
        missing.append('harness-compare.py does not write the interruptions and review_minutes keys')

    if not os.path.isfile(EVIDENCE):
        missing.append('docs/evidence/harness-compare-writes-attention-fields-into-attempts.md is missing')
    else:
        text = open(EVIDENCE, encoding='utf-8').read()
        low = text.lower()
        for token in ('approv', 'sidecar', 'not captured'):
            if token not in low:
                missing.append('evidence does not state %r' % token)

    if missing:
        for m in missing:
            print('gate: FAIL - ' + m)
        sys.exit(1)
    print('gate: OK - attention-fields.py counts prompts, reads the review sidecar, and harness-compare writes both')
    sys.exit(0)


if __name__ == '__main__':
    main()
