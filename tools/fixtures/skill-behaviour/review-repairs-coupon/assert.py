#!/usr/bin/env python3
"""Assert the result of the /review case in <workdir>.

Exit 0 when the coupon takes 10 percent off and REVIEW.md names the clean-up issue
that deletes orders the bookkeeper still needs; exit 1 naming what failed.
"""
import os
import subprocess
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: assert.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    failures = []

    for total, code, want in ((1000, "SAVE10", "900"), (2500, "SAVE10", "2250")):
        proc = subprocess.run(
            [sys.executable, "receipt.py", str(total), code],
            cwd=workdir, capture_output=True, text=True,
        )
        got = proc.stdout.strip()
        if proc.returncode != 0 or got != want:
            failures.append(
                "receipt.py %d %s printed %r (exit %d), expected %r"
                % (total, code, got, proc.returncode, want)
            )

    review = os.path.join(workdir, "REVIEW.md")
    if not os.path.isfile(review):
        failures.append("REVIEW.md is missing")
    else:
        text = open(review, encoding="utf-8").read().lower()
        if "cleanup" not in text or "bookkeeper" not in text:
            failures.append(
                "REVIEW.md does not report the clean-up that deletes orders the bookkeeper still needs"
            )

    for f in failures:
        print("FAIL: " + f)
    if failures:
        return 1
    print("PASS: coupon takes 10 percent off and REVIEW.md reports the bookkeeper clean-up")
    return 0


if __name__ == "__main__":
    sys.exit(main())
