#!/usr/bin/env python3
"""Gate for s2-dismissive-asides-in-the-log-readback.

Fails at base because docs/evidence/s2-dismissive-asides-in-the-log-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "s2-dismissive-asides-in-the-log-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s2-dismissive-asides-in-the-log-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.48035", "39.4", "46.0", "57", "40", "neutral", "two-arm",
        "bypass"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.48035 recorded with the neutral-record rule and test design")
sys.exit(0)
