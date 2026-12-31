#!/usr/bin/env python3
"""Gate for evaluator-audits-evidence-behind-lift-claims-readback.

Fails at base because docs/evidence/evaluator-audits-evidence-behind-lift-claims-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "evaluator-audits-evidence-behind-lift-claims-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/evaluator-audits-evidence-behind-lift-claims-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["1252", "failed skill access", "1251", "1216", "tuning case", "1218",
        "duplicate trace", "1215", "matched attempt", "pair", "caveat", "lab-evidence"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - SkillEvaluator #1252/#1251/#1216/#1218/#1215 recorded with the paired-lift-claim consequence")
sys.exit(0)
