#!/usr/bin/env python3
"""Reference fix: remove the row no worker should be dispatched from."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'rows', 'seed-fixture-bad-status.json')
if os.path.exists(PATH):
    os.remove(PATH)
    print('fix: removed docs/rows/' + 'seed-fixture-bad-status.json')
else:
    print('fix: the seeded row is already gone')
