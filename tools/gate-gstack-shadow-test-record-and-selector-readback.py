#!/usr/bin/env python3
"""Gate for gstack-shadow-test-record-and-selector-readback.

Fails at base because docs/evidence/gstack-shadow-test-record-and-selector-readback.md
does not exist. When the file exists, every item the row's acceptance names must be
recorded in it: the six PRs of the gstack v1.116.2.0 window with their measurements,
the shadow test-record replay numbers, and the consequence for our suite-gate
experiments, plan pages and selector-style checks.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "gstack-shadow-test-record-and-selector-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/gstack-shadow-test-record-and-selector-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = [
    "v1.116.2.0", "6 commits",
    "#6033", "09:19z", "/office-hours", "four things", "/spec",
    "not run",
    "#6030", "07:56z", "free-test-shadow", "miss", "not checked",
    "136 past runs", "56 failed", "80 passed", "79%", "not recorded",
    "#6028", "05:44z", "auq-format-gate", "6 of 6", "5 of 5",
    "health-reporting", "fails",
    "#6023", "21:07z", "/plan-ceo-review", "/autoplan", "harm",
    "why that stays", "not a step",
    "#6025", "16:43z", "minitest",
    "#6024", "16:24z", "browse text", "whole page", "exit 0", "selector not found",
    "shadow", "suite-gate", "plan pages",
]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - gstack v1.116.2.0 window recorded with the suite-gate consequence")
sys.exit(0)
