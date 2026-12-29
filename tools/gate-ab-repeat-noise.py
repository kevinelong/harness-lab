#!/usr/bin/env python3
"""Gate for ab-repeat-baseline-noise-floor.

Checks that the repeated baseline arm is recorded: results/ab-repeat-noise.json carries at least
3 runs per arm with numeric scores, a mean and a spread/sd for each arm, and cites arXiv
2612.42874; docs/evidence/ab-repeat-baseline-noise.md names the task used, the run count, the
noise floor and a verdict. Fails at base because the results and evidence files do not exist.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, "results", "ab-repeat-noise.json")
ev = os.path.join(ROOT, "docs", "evidence", "ab-repeat-baseline-noise.md")
if not os.path.isfile(path):
    print("gate: FAIL - results/ab-repeat-noise.json is missing")
    sys.exit(1)
if not os.path.isfile(ev):
    print("gate: FAIL - docs/evidence/ab-repeat-baseline-noise.md is missing")
    sys.exit(1)
try:
    data = json.load(open(path, encoding="utf-8"))
except Exception as exc:
    print("gate: FAIL - results JSON does not parse: %s" % exc)
    sys.exit(1)
evtext = open(ev, encoding="utf-8").read()
text = json.dumps(data)
if "2612.42874" not in text and "2612.42874" not in evtext:
    print("gate: FAIL - results or evidence must cite arXiv 2612.42874")
    sys.exit(1)
arms = data.get("arms")
if not isinstance(arms, dict) or not arms:
    print("gate: FAIL - results must carry an arms object")
    sys.exit(1)
for name, arm in arms.items():
    if not isinstance(arm, dict):
        print("gate: FAIL - arm %r is not an object" % name)
        sys.exit(1)
    runs = arm.get("runs")
    if isinstance(runs, list):
        scores = [r.get("score") if isinstance(r, dict) else None for r in runs]
    else:
        scores = arm.get("scores")
    if not isinstance(scores, list) or len(scores) < 3:
        print("gate: FAIL - arm %r must carry at least 3 runs" % name)
        sys.exit(1)
    if not all(isinstance(s, (int, float)) and not isinstance(s, bool) for s in scores):
        print("gate: FAIL - arm %r must carry numeric scores" % name)
        sys.exit(1)
    mean = arm.get("mean")
    if not isinstance(mean, (int, float)) or isinstance(mean, bool):
        print("gate: FAIL - arm %r must record a numeric mean" % name)
        sys.exit(1)
    spread = arm.get("spread", arm.get("sd"))
    if not isinstance(spread, (int, float)) or isinstance(spread, bool):
        print("gate: FAIL - arm %r must record a numeric spread/sd" % name)
        sys.exit(1)
flat = data.get("runs")
if not isinstance(flat, list) or len(flat) < 3 or not all(
        isinstance(r, dict) and isinstance(r.get("score"), (int, float)) and not isinstance(r.get("score"), bool)
        for r in flat):
    print("gate: FAIL - results must carry at least 3 numeric runs in a list under runs")
    sys.exit(1)
low = evtext.lower()
for word in ("noise", "baseline", "verdict", "repeat", "run"):
    if word not in low:
        print("gate: FAIL - evidence must name %r" % word)
        sys.exit(1)
print("gate: OK - repeat-baseline noise floor measured and recorded (%d arm(s), %d runs)" % (len(arms), len(flat)))
sys.exit(0)
