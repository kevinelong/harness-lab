#!/usr/bin/env python3
"""Reference fix: remove the document that cannot be decoded, and nothing else."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-NOT-UTF8.md')
if os.path.exists(PATH):
    os.remove(PATH)
    print('fix: removed docs/SEEDED-NOT-UTF8.md')
else:
    print('fix: docs/SEEDED-NOT-UTF8.md is already gone')
