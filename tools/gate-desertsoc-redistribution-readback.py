#!/usr/bin/env python3
"""Gate for desertsoc-group-totals-hide-redistribution-readback.

Fails at base because docs/evidence/desertsoc-group-totals-hide-redistribution-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "desertsoc-group-totals-hide-redistribution-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/desertsoc-group-totals-hide-redistribution-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.48376", "desertsoc", "4,883", "47.9", "34.8", "14 of 24",
        "flipped in 11", "correlational", "solo-calibrated", "composition",
        "swarm-lab"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.48376 recorded with its team-metric consequence")
sys.exit(0)
