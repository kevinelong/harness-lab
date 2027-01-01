#!/usr/bin/env python3
"""Gate for openai-agents-handoff-isolation-readback.

Fails at base because docs/evidence/openai-agents-handoff-isolation-readback.md
does not exist. When the file exists, every item the row's acceptance names must be
recorded in it: the commit counts, the release, the handoff/session-boundary fixes
with their JS counterparts, and the delegation-boundary consequence for run-plan.ps1.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "openai-agents-handoff-isolation-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/openai-agents-handoff-isolation-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = [
    "openai-agents-python", "13 commits", "openai-agents-js", "14 commits",
    "v0.30.0", "2026-12-24",
    "#7161", "13:46z", "workspace snapshots", "js #3269", "#3269",
    "#7154", "09:17z", "redirecting approvals", "workspaces",
    "#7153", "11:09z", "runstate", "default model", "#3272",
    "#7151", "05:13z", "inline compaction", "concurrent session turns",
    "#3230", "#3267",
    "#7145", "23:52z", "paused runs", "failed sandbox save", "#3260",
    "#7155", "input guardrail", "#3268",
    "#7150", "03:44z", "enablement", "copied function tools", "#3264",
    "#7144", "ephemeral sandbox", "#7149",
    "delegation-failure", "run-plan.ps1", "multi-agent", "handoff",
    "approvals", "concurrent turn", "openai sdk",
]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - openai-agents handoff isolation recorded with the delegation consequence")
sys.exit(0)
