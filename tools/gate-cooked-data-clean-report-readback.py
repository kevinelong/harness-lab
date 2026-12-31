#!/usr/bin/env python3
"""Gate for cooked-data-clean-report-readback.

Fails at base because docs/evidence/cooked-data-clean-report-readback.md
does not exist. After the evidence lands it checks the claims the row's
acceptance names, not just the bare numbers: arXiv 2612.49090, submitted
2026-12-30T18:43Z and announced 12-31, 14 models on 240 fabricated and 120
genuine tables, 70.8% on contradicting numbers against 5.4% on merely
too-regular tables, the checklist raising that only to 25.4%, the caveats
(table-only audit, synthetic flaws) and the consequence for our evidence
notes and harness-compare reports, naming files none today.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "cooked-data-clean-report-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/cooked-data-clean-report-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()

need = ["2612.49090", "240", "120", "70.8%", "5.4%", "25.4%", "too regular",
        "checklist", "caveat", "evidence"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))

groups = [
    ("submitted 2026-12-30T18:43Z", ["2026-12-30t18:43z"]),
    ("announced 12-31", ["announced 12-31", "announced 2026-12-31"]),
    ("14 models", ["14 models", "14 current models"]),
    ("240 fabricated tables", ["240 fabricated"]),
    ("120 genuine tables", ["120 genuine"]),
    ("contradicting numbers 70.8%", ["70.8%"]),
    ("too-regular tables 5.4%", ["5.4%"]),
    ("checklist raises to 25.4%", ["25.4%"]),
    ("too-regular example: one column equals another plus a constant",
     ["column equals another plus a constant", "column equals another"]),
    ("caveat: table-only audit", ["table-only audit", "table-only"]),
    ("caveat: synthetic flaws", ["synthetic flaws", "planted flaws"]),
    ("consequence for evidence notes", ["evidence notes"]),
    ("consequence for harness-compare reports", ["harness-compare", "harness_compare"]),
    ("a too-regular report hides errors a contradiction does not",
     ["hides errors", "hides the errors", "hides errors that a contradiction"]),
    ("files none today", ["none today", "files changed: none", "files changed today: none"]),
]
for label, options in groups:
    if not any(o in low for o in options):
        fail("evidence missing %s (one of: %s)" % (label, " / ".join(options)))

print("gate: OK - 2612.49090 recorded with its plausibility consequence")
sys.exit(0)
