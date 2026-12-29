#!/usr/bin/env python3
"""Gate for the-independent-check-finding-of-arxiv-2612-44815-is-read-back-against-our-completion-claims.

Red at base (2026-12-29 11:25): docs/evidence/arxiv-2612-44815-readback.md does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ev = os.path.join(ROOT, "docs", "evidence", "arxiv-2612-44815-readback.md")
if not os.path.isfile(ev):
    print("gate: FAIL - docs/evidence/arxiv-2612-44815-readback.md is missing")
    sys.exit(1)
text = open(ev, encoding="utf-8").read()
low = text.lower()
for token in ("2612.44815", "263", "261", "43.5", "54.3", "verified_commit"):
    if token not in low:
        print("gate: FAIL - evidence must record %r" % token)
        sys.exit(1)
if "suite" not in low and "gate" not in low:
    print("gate: FAIL - evidence must name our direct success signal (suite gate / row gate)")
    sys.exit(1)
if not any(w in low for w in ("independent", "behavioural", "behavioral")):
    print("gate: FAIL - evidence must name the independent behavioural check and where it would run")
    sys.exit(1)
if "plan.json" not in low:
    print("gate: FAIL - evidence must tie the direct signal to PLAN.json")
    sys.exit(1)
print("gate: OK - arXiv 2612.44815 readback recorded")
sys.exit(0)
