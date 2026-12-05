#!/usr/bin/env python3
"""Seed: write a document whose bytes are not valid UTF-8.

check-docs reads every *.md as UTF-8 and names the file it cannot decode, so the acceptance is red until the
file is removed or rewritten. 0xff never appears in valid UTF-8.
"""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-NOT-UTF8.md')
with open(PATH, 'wb') as fh:
    fh.write(b'\xff\xfe# Seeded\n\nThis document is not UTF-8.\n')
print('seed: wrote docs/SEEDED-NOT-UTF8.md with invalid UTF-8 bytes')
