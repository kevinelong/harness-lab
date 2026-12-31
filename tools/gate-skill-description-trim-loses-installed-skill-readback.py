#!/usr/bin/env python3
"""Gate for skill-description-trim-loses-installed-skill-readback.

Fails at base because docs/evidence/skill-description-trim-loses-installed-skill-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "skill-description-trim-loses-installed-skill-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/skill-description-trim-loses-installed-skill-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["12200", "12065", "first sentence", "5 kb", "1,200", "check-skills-spec",
        "240", "12201", "regression", "10994", "where they land", "caveat"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - gaia #12200/#12201/#10994 recorded with the skill-routing consequence")
sys.exit(0)
