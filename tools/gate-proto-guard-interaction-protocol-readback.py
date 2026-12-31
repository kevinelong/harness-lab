#!/usr/bin/env python3
"""Gate for proto-guard-interaction-protocol-readback.

Fails at base because docs/evidence/proto-guard-interaction-protocol-readback.md
does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "proto-guard-interaction-protocol-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/proto-guard-interaction-protocol-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
need = ["2612.48936", "protoguard", "session type", "4.1%", "98.9%", "91.5%",
        "before approval", "deadlock", "run-plan", "not measured"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))
print("gate: OK - ProtoGuard interaction-safety finding recorded with its harness-lab consequence")
sys.exit(0)
