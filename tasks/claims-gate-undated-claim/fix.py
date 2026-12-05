#!/usr/bin/env python3
"""Reference fix: remove the seeded document. The claim in it was never proven or dated, so it cannot stand."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-UNDATED-CLAIM.md')

if not os.path.exists(PATH):
    print('fix: docs/SEEDED-UNDATED-CLAIM.md is already absent')
    sys.exit(0)
os.remove(PATH)
print('fix: removed docs/SEEDED-UNDATED-CLAIM.md')
