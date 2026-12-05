#!/usr/bin/env python3
"""Reference fix: remove the seeded row. Its only declared file is one no worktree can resolve."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'rows', 'seed-fixture-absolute-path.json')

if not os.path.exists(PATH):
    print('fix: docs/rows/seed-fixture-absolute-path.json is already absent')
    sys.exit(0)
os.remove(PATH)
print('fix: removed docs/rows/seed-fixture-absolute-path.json')
