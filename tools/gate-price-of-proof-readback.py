#!/usr/bin/env python3
"""Gate for s5-price-of-proof-readback.

Fails at base because docs/evidence/s5-price-of-proof-readback.md does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence", "s5-price-of-proof-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s5-price-of-proof-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.49132", "2.8", "verifier-accepted", "1.7", "6", "2",
        "hidden reasoning"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.49132 The Price of Proof recorded")
sys.exit(0)
