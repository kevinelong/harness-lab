#!/usr/bin/env python3
"""Gate for a-delivery-gate-for-a-changed-acceptance.

Fails at base: docs/evidence/a-delivery-gate-for-a-changed-acceptance.md and
tools/fixtures/changed-acceptance/ do not exist.

Checks the evidence records Midcourse Sentinel (arXiv 2612.50768) and the
observed delivery behaviour of the runner, and that the fixture directory exists
with at least one file.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "a-delivery-gate-for-a-changed-acceptance.md")
FIX = os.path.join(ROOT, "tools", "fixtures", "changed-acceptance")

if not os.path.isfile(EV):
    print("gate: FAIL - docs/evidence/a-delivery-gate-for-a-changed-acceptance.md is missing")
    sys.exit(1)
if not os.path.isdir(FIX) or not any(
        os.path.isfile(os.path.join(b, f)) for b, _, fs in os.walk(FIX) for f in fs):
    print("gate: FAIL - tools/fixtures/changed-acceptance/ is missing or empty")
    sys.exit(1)

text = open(EV, encoding="utf-8").read().lower()
need = ["2612.50768", "midcourse", "25", "46", "18", "120", "74",
        "acceptance", "run-plan", "refused", "re-check"]
missing = [n for n in need if n not in text]
if missing:
    print("gate: FAIL - evidence missing: %s" % ", ".join(missing))
    sys.exit(1)
print("gate: OK - changed-acceptance delivery-gate fixture and readback recorded")
sys.exit(0)
