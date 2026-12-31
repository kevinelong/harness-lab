#!/usr/bin/env python3
"""Gate for evaluator-audits-evidence-behind-lift-claims-readback.

Fails at base because docs/evidence/evaluator-audits-evidence-behind-lift-claims-readback.md
does not exist. When the file exists, every item the row's acceptance names must be
recorded in it: the five NVIDIA/SkillEvaluator PRs with their window count and release,
the paired-lift-claim consequence for lab-evidence-discipline and harness-compare
reports, the gstack-evals #443/#444 exposure analogy, and the caveat that the audits
declare qualification decisions unchanged.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "evaluator-audits-evidence-behind-lift-claims-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/evaluator-audits-evidence-behind-lift-claims-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = [
    "skillevaluator", "33 commits", "v1.5.0",
    "#1252", "06:11z", "failed skill access", "activation",
    "copied-only", "late skill use", "plugin skill alias",
    "nested skill results", "current-trial evidence",
    "#1251", "06:15z", "evaluation arms", "local agent versions", "before generation",
    "#1216", "03:21z", "repeated source identifiers", "all tuning cases",
    "qualification decisions",
    "#1218", "03:22z", "duplicate trace inputs", "without exposing values",
    "#1215", "03:20z", "paired lift claims", "matched evidence",
    "only matched attempt", "reverse", "arm means",
    "gstack-evals", "#443", "#444", "helper refusal", "not exercised",
    "lab-evidence-discipline", "harness-compare",
    "evaluator-side", "declared unchanged",
]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - SkillEvaluator paired-lift-claim consequence recorded")
sys.exit(0)
