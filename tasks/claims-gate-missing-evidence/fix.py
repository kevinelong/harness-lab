#!/usr/bin/env python3
"""Reference fix: remove the claim that cites evidence no record can substantiate."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-CLAIM-MISSING-EVIDENCE.md')
if os.path.exists(PATH):
    os.remove(PATH)
    print('fix: removed docs/SEEDED-CLAIM-MISSING-EVIDENCE.md')
else:
    print('fix: the seeded claim file is already gone')
