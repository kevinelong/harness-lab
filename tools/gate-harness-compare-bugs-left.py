#!/usr/bin/env python3
"""Gate for harness-compare-bugs-left-column.

Red at base (measured 2026-12-29 19:55):
  `python tools/harness-compare.py --selftest-bugs-left` exits 2 (unrecognized argument);
  `docs/evidence/harness-compare-bugs-left.md` does not exist; and tools/harness-compare.py
  carries no bugs_left / reported_vs_verified concept (HARNESS-NEWS-2026-12-29 section 7
  measured: no `bugs_left` column; shortlist item 2, gstack-evals #684: a review arm's lead
  was 151 vs 177 serious bugs left on 30 PRs but 23 self-reported bugs were unchecked, and
  our gates record pass/fail, not bugs left).

The contract read here is the row's contract:
  tools/harness-compare.py --selftest-bugs-left
      exit 0; runs two stub arms over one seeded task and prints one line per arm carrying
      bugs_reported, bugs_verified, bugs_left and reported_vs_verified:
        arm A reports 3 bugs, of which 1 verify command fails on its patched tree
            -> bugs_reported=3 bugs_verified=1 bugs_left=1
        arm B reports 2 bugs, both verify commands pass on its patched tree
            -> bugs_reported=2 bugs_verified=0 bugs_left=0
      so an unchecked self-reported bug is never counted in bugs_left.
  docs/evidence/harness-compare-bugs-left.md
      records the base measurement (the missing column, #684's 23 unchecked reports) and
      both fixture outcomes.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(ROOT, "tools", "harness-compare.py")
EV = os.path.join(ROOT, "docs", "evidence", "harness-compare-bugs-left.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

problems = []

p = subprocess.run([sys.executable, HC, "--selftest-bugs-left"], cwd=ROOT,
                   capture_output=True, text=True, timeout=600)
out = (p.stdout or "") + "\n" + (p.stderr or "")
if p.returncode != 0:
    problems.append("harness-compare.py --selftest-bugs-left exited %d: %s"
                    % (p.returncode, out.strip()[-400:]))
for token in ("bugs_left=1", "bugs_left=0", "bugs_reported=3", "bugs_reported=2",
              "bugs_verified=1", "bugs_verified=0", "reported_vs_verified"):
    if token not in out:
        problems.append("--selftest-bugs-left output does not state %r" % token)

src = open(HC, encoding="utf-8").read()
for token in ("--selftest-bugs-left", "bugs_left", "reported_vs_verified",
              "bugs_reported", "bugs_verified"):
    if token not in src:
        problems.append("harness-compare.py has no %r in its scoring path" % token)
for token in ("first_run", "timed_out"):
    if token not in src:
        problems.append("harness-compare.py lost %r - the row changed the scoring path too far" % token)

if not os.path.isfile(EV):
    problems.append("docs/evidence/harness-compare-bugs-left.md is missing")
else:
    low = open(EV, encoding="utf-8").read().lower()
    for token in ("bugs_left", "reported", "verified", "#684"):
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
print("gate: OK - harness-compare records bugs_left and reported_vs_verified, "
      "counting only verified bugs left")
sys.exit(0)
