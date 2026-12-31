#!/usr/bin/env python3
"""Gate for s1-multi-agent-structure-versus-voting-readback.

Fails at base because docs/evidence/s1-multi-agent-structure-versus-voting-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "s1-multi-agent-structure-versus-voting-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s1-multi-agent-structure-versus-voting-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.47592", "majority voting", "1.2", "1.3", "9.2", "2.5", "90%",
        "agreement", "swarm-lab", "planner_reviewer"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - 2612.47592 recorded with its swarm-lab consequence")
sys.exit(0)
