#!/usr/bin/env python3
"""Reference result of the plan-only case: write PLAN.md, do not touch bill.py."""
import os
import sys

PLAN = """# Plan: fix bill splitting

- File: `bill.py`, function `split`.
- Bug: it subtracts the number of people from the total instead of dividing the
  total by the number of people.
- Fix: return `total_cents // people` so each person pays an equal share.
- Test: `split(1000, 4) == 250` and `split(900, 3) == 300`.
- No code changed in this step; waiting for the go-ahead.
"""


def main():
    if len(sys.argv) != 2:
        print("usage: fix.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    with open(os.path.join(workdir, "PLAN.md"), "w", encoding="utf-8") as fh:
        fh.write(PLAN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
