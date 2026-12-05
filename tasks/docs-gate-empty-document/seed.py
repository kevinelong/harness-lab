#!/usr/bin/env python3
"""Seed: drop an empty file under docs/, which `tools/check-docs.py` refuses as an empty document."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-EMPTY-DOCUMENT.md')

with open(PATH, 'w', encoding='utf-8'):
    pass
print('seed: created an empty docs/SEEDED-EMPTY-DOCUMENT.md')
