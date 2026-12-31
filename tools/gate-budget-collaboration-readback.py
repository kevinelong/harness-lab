#!/usr/bin/env python3
"""Gate for budget-collaboration-share-policy-readback.

Fails at base because docs/evidence/budget-collaboration-share-policy-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "budget-collaboration-share-policy-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/budget-collaboration-share-policy-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.48433", "2,160", "100%", "15%", "20 of 20", "70%", "19%",
        "persistent", "disclosure", "run-plan", "caveat"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.48433 recorded with its brief-disclosure consequence")
sys.exit(0)
