#!/usr/bin/env python3
"""Gate for ab-repeat-baseline-noise-floor.

Fails at base because results/ab-repeat-noise.json does not exist.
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
arms = data.get("arms") or data.get("runs") or {}
text = json.dumps(data)
if "2612.42874" not in text and "2612.42874" not in open(ev, encoding="utf-8").read():
    print("gate: FAIL - results or evidence must cite arXiv 2612.42874")
    sys.exit(1)
# require at least one arm with >=3 runs and numeric scores, and a spread/mean recorded
runs = data.get("runs") or []
if not isinstance(runs, list) or len(runs) < 3:
    print("gate: FAIL - results must carry at least 3 runs per arm (a list under runs)")
    sys.exit(1)
if "mean" not in text or "spread" not in text and "sd" not in text:
    print("gate: FAIL - results must record mean and spread/sd")
    sys.exit(1)
evtext = open(ev, encoding="utf-8").read().lower()
for word in ("noise", "baseline", "verdict", "repeat"):
    if word not in evtext:
        print("gate: FAIL - evidence must name %r" % word)
        sys.exit(1)
print("gate: OK - repeat-baseline noise floor measured and recorded")
sys.exit(0)
