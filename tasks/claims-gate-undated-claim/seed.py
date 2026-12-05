#!/usr/bin/env python3
"""Seed: add a document carrying a CLAIM line with a gate and evidence but no date.

`tools/check-claims.py` judges CLAIM lines and refuses one that cannot be dated, so the acceptance is red until
the line is substantiated or removed.
"""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-UNDATED-CLAIM.md')

TEXT = """# Seeded defect: a claim with no date

A gate proven once and written down without its date reads exactly like one proven this morning, which is the
failure `tools/check-claims.py` exists to refuse.

CLAIM | gate: python tools/check-docs.py --root . exits 0 | evidence: docs/evidence/a-task-is-a-seeded-defect-not-a-validator.md
"""

if os.path.exists(PATH):
    print('seed: docs/SEEDED-UNDATED-CLAIM.md is already present')
    sys.exit(0)
with open(PATH, 'w', encoding='utf-8', newline='') as fh:
    fh.write(TEXT)
print('seed: added docs/SEEDED-UNDATED-CLAIM.md with an undated CLAIM line')
