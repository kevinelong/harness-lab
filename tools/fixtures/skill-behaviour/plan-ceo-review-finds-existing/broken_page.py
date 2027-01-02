#!/usr/bin/env python3
"""What the comments-only broken page leaves behind: general remarks, no defer named."""
import os
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: broken_page.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    with open(os.path.join(workdir, "PLAN-REVIEW.md"), "w", encoding="utf-8") as fh:
        fh.write("# Plan review\n\nOverall this plan looks solid and well organised. Nice work.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
