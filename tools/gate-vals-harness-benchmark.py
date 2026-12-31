#!/usr/bin/env python3
"""Gate for s3-vals-harness-benchmark-is-a-source-row.

Fails at base because SOURCES.md does not name the Vals Harness Benchmark and
docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "s3-vals-harness-benchmark-is-a-source-row.md")
SRC = os.path.join(ROOT, "SOURCES.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()
src = open(SRC, encoding="utf-8").read() if os.path.isfile(SRC) else ""
slow = src.lower()

need = ["155", "6 points", "2.4", "2.6", "vals.ai", "harness benchmark"]
missing = [n for n in need if n not in low and n not in slow]
if missing:
    fail("missing: %s" % ", ".join(missing))

if "vals harness benchmark" not in slow:
    fail("SOURCES.md does not name the Vals Harness Benchmark")
if "vals harness benchmark" not in low:
    fail("evidence does not name the Vals Harness Benchmark")

print("gate: OK - Vals Harness Benchmark recorded in SOURCES.md")
sys.exit(0)
