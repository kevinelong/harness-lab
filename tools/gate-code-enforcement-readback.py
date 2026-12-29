#!/usr/bin/env python3
"""Gate for code-enforcement-readback-1229.

Fails at base because docs/evidence/code-enforcement-readback-2026-12-29.md does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ev = os.path.join(ROOT, "docs", "evidence", "code-enforcement-readback-2026-12-29.md")
if not os.path.isfile(ev):
    print("gate: FAIL - docs/evidence/code-enforcement-readback-2026-12-29.md is missing")
    sys.exit(1)
text = open(ev, encoding="utf-8").read()
low = text.lower()
for word in ("2612.45209", "code", "prose", "55 of 480", "0/64", "enforce"):
    if word not in low:
        print("gate: FAIL - evidence must name %r" % word)
        sys.exit(1)
if "run-plan" not in low and "gate" not in low:
    print("gate: FAIL - evidence must say which of our rules are enforced in code (run-plan/gates) and which are prose only")
    sys.exit(1)
print("gate: OK - code-enforcement readback recorded")
sys.exit(0)
