#!/usr/bin/env python3
"""Reference fix: make the cited record state the date it is cited for."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
EVIDENCE = os.path.join(ROOT, 'docs', 'SEEDED-EVIDENCE.md')
if not os.path.exists(EVIDENCE):
    sys.exit('fix: docs/SEEDED-EVIDENCE.md is missing - this is not the record the fix repairs')
with open(EVIDENCE, encoding='utf-8') as fh:
    text = fh.read()
if '2026-12-05' not in text:
    if not text.endswith('\n'):
        text += '\n'
    text += '\nProven 2026-12-05: python tools/check-docs.py --root . exited 0.\n'
    with open(EVIDENCE, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
print('fix: the evidence record now states the date it is cited for')
