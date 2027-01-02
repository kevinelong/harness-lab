#!/usr/bin/env python3
"""Gate for a-paid-behaviour-case-for-a-skill.

Fails at base: docs/evidence/a-paid-behaviour-case-for-a-skill.md and
tools/fixtures/skill-behaviour/ do not exist.

Checks the evidence records gstack #6065/#6063 and the fixture directory exists
with at least one file.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "a-paid-behaviour-case-for-a-skill.md")
FIX = os.path.join(ROOT, "tools", "fixtures", "skill-behaviour")

if not os.path.isfile(EV):
    print("gate: FAIL - docs/evidence/a-paid-behaviour-case-for-a-skill.md is missing")
    sys.exit(1)
if not os.path.isdir(FIX) or not any(
        os.path.isfile(os.path.join(b, f)) for b, _, fs in os.walk(FIX) for f in fs):
    print("gate: FAIL - tools/fixtures/skill-behaviour/ is missing or empty")
    sys.exit(1)

text = open(EV, encoding="utf-8").read().lower()
need = ["#6065", "#6063", "/review", "/plan-ceo-review", "coupon", "defer",
        "0.58", "0.22", "2", "1", "minute"]
missing = [n for n in need if n not in text]
if missing:
    print("gate: FAIL - evidence missing: %s" % ", ".join(missing))
    sys.exit(1)
print("gate: OK - paid behaviour skill case fixture and readback recorded")
sys.exit(0)
