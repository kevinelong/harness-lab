#!/usr/bin/env python3
"""Gate for s7-gaia-skill-trimming-readback.

Fails at base because docs/evidence/s7-gaia-skill-trimming-readback.md does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "s7-gaia-skill-trimming-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s7-gaia-skill-trimming-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["#12200", "#12189", "#12201", "#10994", "240", "final-check",
        "0.28.3"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - gaia rc16 findings recorded against the 240-char check")
sys.exit(0)
