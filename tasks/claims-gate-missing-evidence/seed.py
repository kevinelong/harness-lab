#!/usr/bin/env python3
"""Seed: a CLAIM line dated correctly, citing an evidence path nobody ever wrote."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-CLAIM-MISSING-EVIDENCE.md')
TEXT = ("# Seeded claim\n\n"
        "CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-05 | "
        "evidence: docs/evidence/seeded-never-written.md\n")
with open(PATH, 'w', encoding='utf-8', newline='\n') as fh:
    fh.write(TEXT)
print('seed: wrote docs/SEEDED-CLAIM-MISSING-EVIDENCE.md citing a missing record')
