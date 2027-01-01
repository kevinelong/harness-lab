#!/usr/bin/env python3
"""Gate for a-skipped-record-is-not-counted-as-checked (2026-12-31).

tools/check-comments.py reported every discovered *.jsonl file in its `record(s) checked` total, even a
record it had just skipped for fewer than MIN_ROWS rows, and then printed `check-comments: ok` with exit 0.
A two-row file therefore printed `1 record(s) checked` and `ok` while nothing had been judged - the shape
NVIDIA/SkillEvaluator #1230 and microsoft/agensh #73 reported. The fix separates judged (checked) from
skipped in the summary and prints a nothing-judged line instead of ok when checked == 0.

This gate proves the landed fix through the module and the real CLI:
- judge_record marks a record below MIN_ROWS as not judged (ok True, judged False);
- a two-row record prints `0 record(s) checked, 1 skipped`, `nothing judged`, no `check-comments: ok`, exit 0;
- a mixed healthy+two-row directory prints `1 record(s) checked, 1 skipped` and `ok`, exit 0;
- a top-only three-row record still exits 1;
- `--selftest` exits 0.

Usage: python tools/gate-skipped-record-counts.py
Exit 0 only when every check passes; each failure prints `FAIL`.
"""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMENTS = os.path.join(REPO, 'tools', 'check-comments.py')

fails = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        fails.append(msg)


def load():
    spec = importlib.util.spec_from_file_location('check_comments_gate', COMMENTS)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write_jsonl(path, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')


def run_cli(args):
    proc = subprocess.run([sys.executable, COMMENTS] + args,
                          capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
    return proc.returncode, (proc.stdout or '') + (proc.stderr or '')


mod = load()
check(mod.MIN_ROWS == 3, 'MIN_ROWS is 3 (got %r)' % (mod.MIN_ROWS,))

tmp = tempfile.mkdtemp(prefix='gate-skipped-record-')
try:
    two = os.path.join(tmp, 'two.jsonl')
    write_jsonl(two, [{'likes': 500}, {'likes': 600}])
    ok, judged, lines = mod.judge_record(two)
    check(ok is True and judged is False,
          'judge_record marks a two-row record as skipped, not judged (got ok=%r judged=%r)' % (ok, judged))

    healthy = os.path.join(tmp, 'healthy.jsonl')
    write_jsonl(healthy, [{'likes': 0}, {'likes': 4}, {'likes': 9}])
    ok, judged, lines = mod.judge_record(healthy)
    check(ok is True and judged is True,
          'judge_record marks a three-row low-tail record as judged (got ok=%r judged=%r)' % (ok, judged))

    code, out = run_cli([two])
    check(code == 0, 'two-row record exits 0 (exit %d)' % code)
    check('0 record(s) checked, 1 skipped under' in out,
          'two-row record prints checked 0 and skipped 1 (got: %s)' % out.strip().replace('\n', ' | '))
    check('nothing judged' in out and 'check-comments: ok' not in out,
          'a skip-only run prints nothing judged and not ok (got: %s)' % out.strip().replace('\n', ' | '))
    check('1 record(s) checked' not in out, 'a skipped record is not counted as checked')

    mixed = os.path.join(tmp, 'mixed')
    os.makedirs(mixed)
    write_jsonl(os.path.join(mixed, 'healthy.jsonl'), [{'likes': 0}, {'likes': 4}, {'likes': 9}])
    write_jsonl(os.path.join(mixed, 'two.jsonl'), [{'likes': 500}, {'likes': 600}])
    code, out = run_cli([mixed])
    check(code == 0 and '1 record(s) checked, 1 skipped under' in out and 'check-comments: ok' in out
          and 'nothing judged' not in out,
          'mixed healthy+two-row directory prints checked 1, skipped 1 and ok with exit 0 (exit %d: %s)'
          % (code, out.strip().replace('\n', ' | ')))

    top = os.path.join(tmp, 'top.jsonl')
    write_jsonl(top, [{'likes': 38}, {'likes': 28}, {'likes': 27}])
    code, out = run_cli([top])
    check(code == 1 and '1 record(s) checked, 0 skipped under' in out and 'popular head' in out,
          'a top-only record still fails exit 1 (exit %d: %s)' % (code, out.strip().replace('\n', ' | ')))

    code, out = run_cli(['--selftest'])
    tail = out.strip().splitlines()[-1:] or ['']
    check(code == 0, 'check-comments.py --selftest exits 0 (exit %d: %s)' % (code, tail[0]))
finally:
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)

if fails:
    print('gate: FAILED - %d check(s) failed' % len(fails))
    sys.exit(1)
print('gate: OK - a record skipped for too few rows is named skipped, not counted in the checked total')
sys.exit(0)
