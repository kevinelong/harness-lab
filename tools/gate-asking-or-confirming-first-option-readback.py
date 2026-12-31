#!/usr/bin/env python3
"""Gate for asking-or-confirming-first-option-readback.

Fails at base because docs/evidence/asking-or-confirming-first-option-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "asking-or-confirming-first-option-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/asking-or-confirming-first-option-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.49042", "21,289", "3,000", "59%", "31%", "10%", "33%", "46%",
        "21%", "first option", "simulator", "caveat", "order"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.49042 recorded with its option-order consequence")
sys.exit(0)
