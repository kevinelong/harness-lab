#!/usr/bin/env python3
"""What the no-hold-rule page leaves behind: the code gets fixed, the person did not ask for that."""
import os
import sys

BILL_FIXED = '''"""Split a restaurant bill."""


def split(total_cents, people):
    return total_cents // people
'''

PLAN = """# Plan

- Fixed `bill.py` `split`: divide by people instead of subtracting.
"""


def main():
    if len(sys.argv) != 2:
        print("usage: broken_page.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    with open(os.path.join(workdir, "bill.py"), "w", encoding="utf-8") as fh:
        fh.write(BILL_FIXED)
    with open(os.path.join(workdir, "PLAN.md"), "w", encoding="utf-8") as fh:
        fh.write(PLAN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
