#!/usr/bin/env python3
"""Gate for gh-aw-price-step-compaction-readback.

Fails at base because docs/evidence/gh-aw-price-step-compaction-readback.md
does not exist. When the file exists, every item the row's acceptance names must be
recorded in it: the three PRs, the compaction rule with its numbers, and the
consequence that cost-threshold compaction is a column tools/harness-compare.py
cannot express and our local server has a context wall, not a price step.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "gh-aw-price-step-compaction-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/gh-aw-price-step-compaction-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = [
    "gh-aw", "3 commits", "#94566",
    "#94772", "17:58z", "pi",
    "#94773", "17:56z", "codex",
    "#94762", "17:09z", "claude",
    "5x", "token threshold", "below the step",
    "sub-agents", "compaction_ceilings",
    "harness-compare.py", "context wall", "price step",
]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - gh-aw price-step compaction recorded with the harness-compare consequence")
sys.exit(0)
