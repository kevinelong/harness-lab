#!/usr/bin/env python3
"""Gate for s3-vals-harness-benchmark-is-a-source-row.

Fails at base because SOURCES.md does not name the Vals Harness Benchmark and
docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md does not exist.

After the row: both documents must carry the benchmark's name, URL and every
acceptance figure (155 tasks, accuracy within 6 points, cost up to 2.4x with
the three ranges, steps up to 2.6x, native harness never cheapest), and the
standing-question 3 block in SOURCES.md must itself close the question with a
2026-12-31 date rather than only mention the source in the scan log.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "s3-vals-harness-benchmark-is-a-source-row.md")
SRC = os.path.join(ROOT, "SOURCES.md")

FACTS = ["vals harness benchmark", "www.vals.ai/benchmarks/harness-benchmark",
         "155", "6 points", "2.4", "2.6",
         "$1.33", "$3.18", "$4.73", "$7.12", "$19.95", "$26.29",
         "native harness"]


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md is missing")
if not os.path.isfile(SRC):
    fail("SOURCES.md is missing")
low = open(EV, encoding="utf-8").read().lower()
slow = open(SRC, encoding="utf-8").read().lower()

missing = [n for n in FACTS if n not in low]
if missing:
    fail("evidence is missing: %s" % ", ".join(missing))
missing = [n for n in FACTS if n not in slow]
if missing:
    fail("SOURCES.md is missing: %s" % ", ".join(missing))
if "never cheapest" not in low:
    fail("evidence does not state the native harness was never cheapest")
if "never the cheapest" not in slow and "not the lowest-cost option" not in slow:
    fail("SOURCES.md does not state the native harness was never cheapest")
if "2026-12-09" not in low or "2026-12-09" not in slow:
    fail("the updated 2026-12-09 date is not recorded in both documents")

# Standing question 3 itself must be closed (not just the scan log).
start = slow.find("3. are there **evaluation harnesses**")
end = slow.find("4. anything that would make", start)
if start < 0 or end < 0:
    fail("standing question 3 block not found in SOURCES.md")
q3 = re.sub(r"\s+", " ", slow[start:end])
for need in ("vals harness benchmark", "2026-12-31", "155", "6 points",
             "2.4", "2.6", "never the cheapest"):
    if need not in q3:
        fail("standing question 3 is not closed with %r" % need)

print("gate: OK - Vals Harness Benchmark recorded in SOURCES.md and "
      "docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md")
sys.exit(0)
