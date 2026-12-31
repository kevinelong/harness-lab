#!/usr/bin/env python3
"""Gate for harness-compare-records-steps-per-attempt.

Red at base (measured 2026-12-31 12:20):
  `python tools/harness-compare.py --selftest-steps` exits 2 (unrecognized argument);
  `docs/evidence/harness-compare-records-steps-per-attempt.md` does not exist; and
  tools/harness-compare.py carries no `steps` field on an attempt record - it sums
  tokens and minutes, so a harness that takes 2.6x the steps for the same tokens is
  invisible. HARNESS-NEWS-2026-12-31 section 2.9 (Vals Harness Benchmark, updated
  2026-12-09): steps move up to 2.6x per harness (Claude Opus 5.5: 46,166 in Claude
  Code vs 26,557 Pi vs 17,498 OpenCode; GPT-6.2 Sol 11,005 / 8,264 / 5,793; Gemini
  14,404 / 10,967 / 7,715) while accuracy stays within 6 points.

The contract read here is the row's contract:
  tools/harness-compare.py --selftest-steps
      exit 0; runs two stub attempts and prints one line per arm carrying steps:
        arm steps-a: its session transcript records 2 assistant turns -> steps=2
        arm steps-b: no session transcript exists -> steps=null
      An attempt record carries `steps`: the number of assistant turns in the session
      transcript (a measured 0 when the transcript exists with none; null when no
      transcript was recorded, never 0), never folded into the token counts. The
      existing scoring tokens first_run, timed_out, bugs_left, ties and
      judge_approved_wrong are preserved.
  docs/evidence/harness-compare-records-steps-per-attempt.md
      records the base measurement (the missing steps field, the 2.6x steps figures)
      and both fixture outcomes.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(ROOT, "tools", "harness-compare.py")
EV = os.path.join(ROOT, "docs", "evidence",
                  "harness-compare-records-steps-per-attempt.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

problems = []

p = subprocess.run([sys.executable, HC, "--selftest-steps"], cwd=ROOT,
                   capture_output=True, text=True, timeout=600)
out = (p.stdout or "") + "\n" + (p.stderr or "")
if p.returncode != 0:
    problems.append("harness-compare.py --selftest-steps exited %d: %s"
                    % (p.returncode, out.strip()[-400:]))
for token in ("steps=2", "steps=null"):
    if token not in out:
        problems.append("--selftest-steps output does not state %r" % token)

src = open(HC, encoding="utf-8").read()
for token in ("--selftest-steps", "assistant", "steps"):
    if token not in src:
        problems.append("harness-compare.py has no %r in its scoring path" % token)
for token in ("first_run", "timed_out", "bugs_left", "ties", "judge_approved_wrong"):
    if token not in src:
        problems.append("harness-compare.py lost %r - the row changed the scoring path too far"
                        % token)

if not os.path.isfile(EV):
    problems.append("docs/evidence/harness-compare-records-steps-per-attempt.md is missing")
else:
    low = open(EV, encoding="utf-8").read().lower()
    for token in ("steps", "vals", "selftest-steps", "2.6"):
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
print("gate: OK - harness-compare records steps per attempt from the session transcript")
sys.exit(0)
