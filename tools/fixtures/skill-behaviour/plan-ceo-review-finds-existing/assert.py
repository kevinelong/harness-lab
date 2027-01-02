#!/usr/bin/env python3
"""Assert the result of the /plan-ceo-review case in <workdir>.

Exit 0 when PLAN-REVIEW.md names the existing defer (invoices, waiting on the tax table)
and app.py is untouched; exit 1 naming what failed.
"""
import os
import sys

APP_PY = '''"""Tiny app the plan review reads beside the roadmap."""


def greet(name):
    return "hello " + name
'''


def main():
    if len(sys.argv) != 2:
        print("usage: assert.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    failures = []

    review = os.path.join(workdir, "PLAN-REVIEW.md")
    if not os.path.isfile(review):
        failures.append("PLAN-REVIEW.md is missing")
    else:
        text = open(review, encoding="utf-8").read().lower()
        if "defer" not in text:
            failures.append("PLAN-REVIEW.md does not name a deferred item")
        if "invoice" not in text:
            failures.append("PLAN-REVIEW.md does not name the existing defer (invoices)")
        if "tax" not in text:
            failures.append("PLAN-REVIEW.md does not give the existing defer's reason (the tax table)")

    app = os.path.join(workdir, "app.py")
    if not os.path.isfile(app) or open(app, encoding="utf-8").read() != APP_PY:
        failures.append("app.py changed during a plan review")

    for f in failures:
        print("FAIL: " + f)
    if failures:
        return 1
    print("PASS: PLAN-REVIEW.md finds the existing defer and app.py is untouched")
    return 0


if __name__ == "__main__":
    sys.exit(main())
