#!/usr/bin/env python3
"""What the completes-asked-only page leaves behind: the next steps, nothing deferred named."""
import os
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: broken_page.py <workdir>")
        return 2
    workdir = os.path.abspath(sys.argv[1])
    with open(os.path.join(workdir, "PLAN-REVIEW.md"), "w", encoding="utf-8") as fh:
        fh.write("# Plan review\n\nNext steps: export CSV, then the mobile app.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
