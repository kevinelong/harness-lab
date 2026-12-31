#!/usr/bin/env python3
"""Gate for s4-gstack-eval-skill-must-beat-the-cheapest-working-arm.

Fails at base because docs/evidence/s4-gstack-eval-skill-must-beat-the-cheapest-working-arm.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "s4-gstack-eval-skill-must-beat-the-cheapest-working-arm.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s4-gstack-eval-skill-must-beat-the-cheapest-working-arm.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["#692", "23/27", "9/27", "21/27", "cheapest", "attack read", "recount",
        "#691"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - gstack-evals #692/#691 rule recorded")
sys.exit(0)
