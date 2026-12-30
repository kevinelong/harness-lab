#!/usr/bin/env python3
"""Gate for harness-compare-records-ties-and-wrong-approvals.

Red at base (measured 2026-12-30 01:05):
  `python tools/harness-compare.py --selftest-judge` exits 2 (unrecognized argument);
  `docs/evidence/harness-compare-ties-and-wrong-approvals.md` does not exist; and
  tools/harness-compare.py carries no `ties` / `judge_approved_wrong` scoring concept
  (HARNESS-NEWS-2026-12-29 section 7 measured: no `ties` or `judge_approved_wrong` column;
  HARNESS-NEWS-2026-12-26 item 2, BichengWang/multi-agents rerun + g-harness-evals #164:
  a judge arm approved 18 wrong patches and tied 46 of 47 tasks, and our report scores only
  pass/fail, so a tie or a wrong approval reads as "no regression").

The contract read here is the row's contract:
  tools/harness-compare.py --selftest-judge
      exit 0; runs two stub judge arms over one seeded task and prints one line per arm
      carrying ties, judge_approved_wrong and judge_approved_checked:
        arm A: candidates A-1 (top score, verify command exits non-zero) and A-2 (same top
               score, verify command passes), approved A-1
            -> ties=1 judge_approved_wrong=1 judge_approved_checked=true
        arm B: candidates B-1 (unique top score, verify command passes) and B-2 (lower score)
            approved B-1
            -> ties=0 judge_approved_wrong=0 judge_approved_checked=true
      A judge arm writes `.harness-compare-judge.json` at the root of its tree:
      {"candidates": [{"id": str, "score": number, "verify": [argv]}], "approved": str}.
      ties is 1 when two or more candidates share the top score; judge_approved_wrong is 1
      only when the approved candidate's verify command exits non-zero on that tree - an
      approved candidate with no verify command is unchecked and never counted wrong.
  docs/evidence/harness-compare-ties-and-wrong-approvals.md
      records the base measurement (the missing columns, the 46 of 47 tie and 18 wrong
      approvals datum) and both fixture outcomes.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(ROOT, "tools", "harness-compare.py")
EV = os.path.join(ROOT, "docs", "evidence", "harness-compare-ties-and-wrong-approvals.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

problems = []

p = subprocess.run([sys.executable, HC, "--selftest-judge"], cwd=ROOT,
                   capture_output=True, text=True, timeout=600)
out = (p.stdout or "") + "\n" + (p.stderr or "")
if p.returncode != 0:
    problems.append("harness-compare.py --selftest-judge exited %d: %s"
                    % (p.returncode, out.strip()[-400:]))
for token in ("ties=1", "ties=0", "judge_approved_wrong=1", "judge_approved_wrong=0",
              "judge_approved_checked"):
    if token not in out:
        problems.append("--selftest-judge output does not state %r" % token)

src = open(HC, encoding="utf-8").read()
for token in ("--selftest-judge", "ties", "judge_approved_wrong", "judge_approved_checked",
              ".harness-compare-judge.json"):
    if token not in src:
        problems.append("harness-compare.py has no %r in its scoring path" % token)
for token in ("first_run", "timed_out", "bugs_left"):
    if token not in src:
        problems.append("harness-compare.py lost %r - the row changed the scoring path too far" % token)

if not os.path.isfile(EV):
    problems.append("docs/evidence/harness-compare-ties-and-wrong-approvals.md is missing")
else:
    low = open(EV, encoding="utf-8").read().lower()
    for token in ("ties", "judge_approved_wrong", "46 of 47"):
        if token not in low:
            problems.append("evidence does not record %r" % token)

q = subprocess.run([sys.executable, DOCS, "--root", ROOT], capture_output=True, text=True, timeout=180)
if q.returncode != 0:
    problems.append("check-docs.py --root . exited %d: %s"
                    % (q.returncode, ((q.stdout or "") + (q.stderr or "")).strip()[-300:]))

if problems:
    for pr in problems:
        print("gate: FAIL - " + pr)
    sys.exit(1)
print("gate: OK - harness-compare records ties and judge_approved_wrong per judge arm, "
      "counting only verified wrong approvals")
sys.exit(0)
