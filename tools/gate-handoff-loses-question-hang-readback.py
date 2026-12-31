#!/usr/bin/env python3
"""Gate for handoff-loses-question-hang-readback.

Fails at base because docs/evidence/handoff-loses-question-hang-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "handoff-loses-question-hang-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/handoff-loses-question-hang-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["7728", "basic_agent", "react()", "0.3.225", "15 s", "hang",
        "message_limit", "7725", "indexerror", "unattended", "run-plan",
        "caveat"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - inspect_ai #7728/#7725 recorded with the unattended-hang consequence")
sys.exit(0)
