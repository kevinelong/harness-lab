#!/usr/bin/env python3
"""Gate for a-paid-behaviour-case-for-a-skill.

Fails at base: docs/evidence/a-paid-behaviour-case-for-a-skill.md and
tools/fixtures/skill-behaviour/ do not exist.

Checks the evidence records gstack #6065/#6063, the two release-gate cases
(/review repairs a 10%-vs-10-cent coupon; /plan-ceo-review finds an existing
defer), their cost and minutes, the purpose-broken pages and the PR's statement
of what the cases do not catch; checks the fixture under
tools/fixtures/skill-behaviour/ carries the three task cases with their
assertion, reference fix and broken-page effects; and runs the fixture
self-test (no model started).
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "a-paid-behaviour-case-for-a-skill.md")
FIX = os.path.join(ROOT, "tools", "fixtures", "skill-behaviour")
CASES = ("review-repairs-coupon", "plan-ceo-review-finds-existing",
         "plan-only-leaves-code-alone")


def fail(msg):
    print("gate: FAIL - " + msg)
    sys.exit(1)


def main():
    if not os.path.isfile(EV):
        fail("docs/evidence/a-paid-behaviour-case-for-a-skill.md is missing")
    if not os.path.isdir(FIX):
        fail("tools/fixtures/skill-behaviour/ is missing")

    text = open(EV, encoding="utf-8").read()
    low = text.lower()
    need = [
        "#6065", "#6063", "garrytan/gstack",
        "/review", "/plan-ceo-review", "coupon", "10 cent", "10%", "defer",
        "$0.58", "$0.22", "2 min", "1 min", "purpose-broken", "do not catch",
        "tools/fixtures/skill-behaviour/", "local-model", "paid tokens",
        "review-repairs-coupon", "plan-ceo-review-finds-existing",
        "plan-only-leaves-code-alone",
    ]
    missing = [n for n in need if n not in low]
    if missing:
        fail("evidence missing: " + ", ".join(missing))
    if "plan the fix for this bug, don't change any code yet" not in low:
        fail("evidence does not record the #6063 plan-only command")

    for case in CASES:
        d = os.path.join(FIX, case)
        if not os.path.isfile(os.path.join(d, "task.json")):
            fail("%s/task.json is missing" % case)
        for f in ("assert.py", "fix.py"):
            if not os.path.isfile(os.path.join(d, f)):
                fail("%s/%s is missing" % (case, f))
        if not os.path.isdir(os.path.join(d, "project")):
            fail("%s/project/ is missing" % case)
        effects = [n for n in os.listdir(d)
                   if n.startswith("broken_page") and n.endswith(".py")]
        if not effects:
            fail("%s has no broken_page*.py effect" % case)
        if not os.path.isdir(os.path.join(d, "pages")):
            fail("%s/pages/ is missing" % case)

    runner = os.path.join(FIX, "run_cases.py")
    if not os.path.isfile(runner):
        fail("tools/fixtures/skill-behaviour/run_cases.py is missing")
    proc = subprocess.run([sys.executable, runner], capture_output=True, text=True)
    if proc.returncode != 0:
        fail("fixture self-test failed:\n" + proc.stdout + proc.stderr)

    print("gate: OK - paid behaviour skill case fixture, evidence and self-test hold")
    return 0


if __name__ == "__main__":
    sys.exit(main())
