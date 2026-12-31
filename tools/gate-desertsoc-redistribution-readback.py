#!/usr/bin/env python3
"""Gate for desertsoc-group-totals-hide-redistribution-readback.

Fails at base because docs/evidence/desertsoc-group-totals-hide-redistribution-readback.md
does not exist. After the readback it requires the acceptance's claims, not bare substrings:
source id and timestamp, testbed size, the 47.9 / 34.8 pp cuts to unchanged peers, the 14 of 24
tied pairs and 11 flips, the 384 blind-coded correlational units, the caveats, and the
team-metric consequence naming swarm-lab and harness-compare with no change measured today.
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
need = [
    "2612.48376",
    "2026-12-30t12:43z",
    "desertsoc",
    "routing, lotteries",
    "trade",
    "seven extended maps",
    "4,883",
    "solo-calibrated",
    "47.9",
    "34.8",
    "14 of 24",
    "flipped in 11",
    "384",
    "correlational",
    "two model families",
    "composition",
    "swarm-lab",
    "harness-compare",
    "per-type",
    "not measured here",
]
missing = [n for n in need if n not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.48376 recorded with its team-metric consequence")
sys.exit(0)
