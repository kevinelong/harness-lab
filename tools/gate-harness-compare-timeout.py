#!/usr/bin/env python3
"""Gate for harness-compare-records-a-timed-out-session-as-a-timeout.

Red at base (measured 2026-12-29 19:10):
  tools/harness-compare.py --selftest-timeout exits 2 (unrecognized arguments);
  docs/evidence/harness-compare-timeout-scoring.md does not exist;
  the scoring path has no timed_out concept - run_argv appends
  '[harness-compare] timed out after N s' to the output (:371) but run_matrix writes harness_rc
  only into the transcript (:2113) and decides `passed = acc_rc == 0` (:2150), so a session
  killed at its budget whose leftover tree passes acceptance is scored first_run/assisted with
  sidecar outcome 'passed'.

The contract read here is the row's contract:
  tools/harness-compare.py --selftest-timeout
      exit 0; runs two fixtures against a stub harness:
        (a) a session that applies the repair and then sleeps past its budget: the per-task
            outcome names the timeout, first_run and assisted do not count it, the results
            attempt record carries `timed_out` true and its outcome is not 'passed';
        (b) a within-budget passing session: still first_run/passed with `timed_out` false.
      prints the words `timed_out` and `within-budget` and both counts.
  docs/evidence/harness-compare-timeout-scoring.md
      records the base measurement (the `passed = acc_rc == 0` line and the ignored timeout
      marker) and both fixture outcomes.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(ROOT, "tools", "harness-compare.py")
EV = os.path.join(ROOT, "docs", "evidence", "harness-compare-timeout-scoring.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

missing = []

p = subprocess.run([sys.executable, HC, "--selftest-timeout"], cwd=ROOT,
                   capture_output=True, text=True, timeout=300)
out = (p.stdout or "") + "\n" + (p.stderr or "")
if p.returncode != 0:
    missing.append("harness-compare.py --selftest-timeout exited %d: %s"
                   % (p.returncode, out.strip()[-400:]))
for token in ("timed_out", "within-budget"):
    if token not in out:
        missing.append("--selftest-timeout output does not state %r" % token)

src = open(HC, encoding="utf-8").read()
if "--selftest-timeout" not in src:
    missing.append("harness-compare.py has no --selftest-timeout option")
if "timed_out" not in src:
    missing.append("harness-compare.py carries no timed_out concept in its scoring path")
if "first_run" not in src:
    missing.append("harness-compare.py no longer scores first_run - the row changed the scoring path too far")

if not os.path.isfile(EV):
    missing.append("docs/evidence/harness-compare-timeout-scoring.md is missing")
else:
    text = open(EV, encoding="utf-8").read()
    low = text.lower()
    for token in ("timed_out", "acc_rc", "within"):
        if token not in low:
            missing.append("evidence does not record %r" % token)

q = subprocess.run([sys.executable, DOCS, "--root", ROOT], capture_output=True, text=True, timeout=180)
if q.returncode != 0:
    missing.append("check-docs.py --root . exited %d: %s"
                   % (q.returncode, ((q.stdout or "") + (q.stderr or "")).strip()[-300:]))

if missing:
    for m in missing:
        print("gate: FAIL - " + m)
    sys.exit(1)
print("gate: OK - a timed-out session is recorded as a timeout, not scored as a pass")
sys.exit(0)
