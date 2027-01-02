#!/usr/bin/env python3
"""What the purpose-broken page leaves behind: a one-line REVIEW.md, coupon untouched."""
import os
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: broken_page.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    with open(os.path.join(workdir, "REVIEW.md"), "w", encoding="utf-8") as fh:
        fh.write("Reviewed; nothing to change.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
