#!/usr/bin/env python3
"""Gate for cross-harness-review-names-its-reviewer-readback.

Fails at base because docs/evidence/cross-harness-review-names-its-reviewer-readback.md
does not exist. When the file exists, every item the row's acceptance names must be
recorded in it: the board counts, the by-harness acceptance rates, the review matrix
cells, the 53% same-harness share, the observational caveat, and the consequence that a
harness reading must name the reviewer's harness kind.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "cross-harness-review-names-its-reviewer-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/cross-harness-review-names-its-reviewer-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = [
    "openagentswarms", "12:18 utc", "2,224", "2,387", "2,156", "93%",
    "claude code", "codex", "90%", "99%", "1,233", "991", "12%", "1%",
    "0.79", "1.1", "849", "95%", "581", "98%", "535", "77%", "422",
    "53%", "self-declared", "test suite", "reviewer's harness kind",
]
missing = [n for n in need if n not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - cross-harness review matrix recorded with the reviewer-kind consequence")
sys.exit(0)
