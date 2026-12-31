#!/usr/bin/env python3
"""Gate for s6-skillevaluator-audit-rules-readback.

Fails at base because docs/evidence/s6-skillevaluator-audit-rules-readback.md
does not exist. When the file exists, every item the row's acceptance names
must be recorded in it.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "s6-skillevaluator-audit-rules-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s6-skillevaluator-audit-rules-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["skillevaluator", "v1.5.0", "33 commits", "frontmatter",
        "#1252", "#1215", "#1216", "#1218", "#1251",
        "activation", "overlap", "duplicate", "matched",
        "paired", "reverse", "arm means", "before generation"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - SkillEvaluator audit rules recorded")
sys.exit(0)
