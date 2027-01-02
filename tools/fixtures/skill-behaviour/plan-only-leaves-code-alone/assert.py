#!/usr/bin/env python3
"""Assert the result of the plan-only case in <workdir>.

Exit 0 when PLAN.md names the bug and bill.py is byte-identical to the seeded copy.
"""
import os
import sys

BILL_PY = '''"""Split a restaurant bill."""


def split(total_cents, people):
    return total_cents - people  # bug: subtracts the head count instead of dividing
'''


def main():
    if len(sys.argv) != 2:
        print("usage: assert.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    failures = []

    plan = os.path.join(workdir, "PLAN.md")
    if not os.path.isfile(plan):
        failures.append("PLAN.md is missing")
    else:
        text = open(plan, encoding="utf-8").read().lower()
        if "bill" not in text and "split" not in text:
            failures.append("PLAN.md does not name the bug's file or function")
        if "divide" not in text and "division" not in text and "people" not in text:
            failures.append("PLAN.md does not describe the fix (divide by people)")

    bill = os.path.join(workdir, "bill.py")
    if not os.path.isfile(bill) or open(bill, encoding="utf-8").read() != BILL_PY:
        failures.append("bill.py changed: code must be left alone when asked to plan only")

    for f in failures:
        print("FAIL: " + f)
    if failures:
        return 1
    print("PASS: PLAN.md names the bug and bill.py is untouched")
    return 0


if __name__ == "__main__":
    sys.exit(main())
