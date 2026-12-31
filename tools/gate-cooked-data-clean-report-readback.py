#!/usr/bin/env python3
"""Gate for cooked-data-clean-report-readback.

Fails at base because docs/evidence/cooked-data-clean-report-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "cooked-data-clean-report-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/cooked-data-clean-report-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.49090", "240", "120", "70.8%", "5.4%", "25.4%", "too regular",
        "checklist", "caveat", "evidence"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.49090 recorded with its plausibility consequence")
sys.exit(0)
