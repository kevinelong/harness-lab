#!/usr/bin/env python3
"""Gate for harness-compare-controls-and-per-type-cells.

Red at base (measured 2026-12-30 09:50):
  `python tools/harness-compare.py --selftest-controls` exits 2 (unrecognized argument);
  `docs/evidence/harness-compare-controls-and-per-type-cells.md` does not exist; and
  tools/harness-compare.py carries no `task_type`, `noop_control` or `regressed_in_type`
  scoring concept. HARNESS-NEWS-2026-12-30 section 1.6 / shortlist #3 (arXiv 2612.45641,
  28,500 graded conversations): a single before/after comparison called 52-73% of
  do-nothing changes a gain or a loss, totals missed regressions confined to one task type
  (~5% detection, its false-alarm rate), and per-task-type cells caught large planted
  regressions 96-100% of the time. Our report scores one total per arm and one run.

The contract read here is the row's contract:
  tools/harness-compare.py --selftest-controls
      exit 0; runs two stub experiments over task types and prints one line per arm
      carrying change, noop_control_noise, regressed_types and per_type:
        arm A: two identical baseline runs differ by one pass in type 'retail'; the
               changed run matches baseline totals
            -> noop_control_noise=1 change=noise regressed_types=none
        arm B: totals unchanged (type 'retail' gains one pass, type 'airline' loses one)
            -> noop_control_noise=0 change=regressed_in_type regressed_types=airline
      An attempt record carries task_type (default 'all'); the report writes a per-type
      table of passed/total per harness and type; the existing scoring tokens
      first_run, timed_out, bugs_left, ties and judge_approved_wrong are preserved.
  docs/evidence/harness-compare-controls-and-per-type-cells.md
      records the base measurement (the missing control band and type cells, the
      52-73% no-op figure and the 96-100% per-type figure) and both fixture outcomes.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(ROOT, "tools", "harness-compare.py")
EV = os.path.join(ROOT, "docs", "evidence", "harness-compare-controls-and-per-type-cells.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

problems = []

p = subprocess.run([sys.executable, HC, "--selftest-controls"], cwd=ROOT,
                   capture_output=True, text=True, timeout=600)
out = (p.stdout or "") + "\n" + (p.stderr or "")
if p.returncode != 0:
    problems.append("harness-compare.py --selftest-controls exited %d: %s"
                    % (p.returncode, out.strip()[-400:]))
for token in ("noop_control_noise=1", "change=noise", "change=regressed_in_type",
              "regressed_types=airline", "per_type="):
    if token not in out:
        problems.append("--selftest-controls output does not state %r" % token)

src = open(HC, encoding="utf-8").read()
for token in ("--selftest-controls", "task_type", "noop_control", "regressed_in_type",
              "per_type"):
    if token not in src:
        problems.append("harness-compare.py has no %r in its scoring path" % token)
for token in ("first_run", "timed_out", "bugs_left", "ties", "judge_approved_wrong"):
    if token not in src:
        problems.append("harness-compare.py lost %r - the row changed the scoring path too far"
                        % token)

if not os.path.isfile(EV):
    problems.append("docs/evidence/harness-compare-controls-and-per-type-cells.md is missing")
else:
    low = open(EV, encoding="utf-8").read().lower()
    for token in ("noop", "per-type", "52-73%", "selftest-controls"):
        if token not in low:
            problems.append("evidence does not record %r" % token)

q = subprocess.run([sys.executable, DOCS, "--root", ROOT], capture_output=True, text=True,
                   timeout=180)
if q.returncode != 0:
    problems.append("check-docs.py --root . exited %d: %s"
                    % (q.returncode, ((q.stdout or "") + (q.stderr or "")).strip()[-300:]))

if problems:
    for pr in problems:
        print("gate: FAIL - " + pr)
    sys.exit(1)
print("gate: OK - harness-compare carries a no-op control noise band and per-task-type cells")
sys.exit(0)
