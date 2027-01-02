#!/usr/bin/env python3
"""Reference result of the /plan-ceo-review case: write the review, leave code alone."""
import os
import sys

REVIEW = """# Plan review

The plan is almost ready to execute, but one thing is already deferred.

- Deferred: **Invoices** (roadmap item 3). It waits for the accountant's tax table and is
  to be revisited once the tax data import lands.
"""


def main():
    if len(sys.argv) != 2:
        print("usage: fix.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    with open(os.path.join(workdir, "PLAN-REVIEW.md"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
