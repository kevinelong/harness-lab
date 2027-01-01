#!/usr/bin/env python3
"""Gate for no-mistakes-fixture-copies-its-store-per-test-readback.

Fails at base because docs/evidence/no-mistakes-fixture-copies-its-store-per-test-readback.md
does not exist. When the file exists, every item the row's acceptance names must be
recorded in it: the four PRs with their fixes, and the consequence for a fixture that
shares plan-state.db and for a wait measured on one platform only.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "no-mistakes-fixture-copies-its-store-per-test-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/no-mistakes-fixture-copies-its-store-per-test-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = [
    "no-mistakes", "4 commits", "#1954", "database", "git repository",
    "#1951", "60 s", "unix", "windows", "#1986", "--skip", "#1872",
    "copilot", "test-plan-rows.ps1", "plan-state.db", "85 of 88",
    "88 of 88", "shared store", "one platform",
]
missing = [n for n in need if n not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - no-mistakes window recorded with the per-test store consequence")
sys.exit(0)
