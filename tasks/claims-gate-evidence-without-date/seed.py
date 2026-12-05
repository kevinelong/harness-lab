#!/usr/bin/env python3
"""Seed: a dated claim whose evidence file exists, is non-empty, and never carries the date."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
CLAIM = os.path.join(ROOT, 'docs', 'SEEDED-CLAIM-UNDATED-EVIDENCE.md')
EVIDENCE = os.path.join(ROOT, 'docs', 'SEEDED-EVIDENCE.md')
with open(CLAIM, 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('# Seeded claim\n\n'
             'CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-05 | '
             'evidence: docs/SEEDED-EVIDENCE.md\n')
with open(EVIDENCE, 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('# Evidence record\n\nThe docs gate was run and exited 0.\n')
print('seed: wrote a dated claim and an evidence record that never mentions the date')
