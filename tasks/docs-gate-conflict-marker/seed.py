#!/usr/bin/env python3
"""Seed: append an unresolved merge-conflict block to a tracked document.

`tools/check-docs.py` refuses `<<<<<<<` and `>>>>>>>`, so the acceptance is red until the block is removed.
The block is tagged SEEDED so the reference fix can find exactly the lines this script wrote.
"""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
DOC = os.path.join(ROOT, 'docs', 'SUBSTRATES.md')
BLOCK = ('\n<<<<<<< SEEDED\n'
         'a comparison task must be red before a harness is handed it\n'
         '=======\n'
         'the other side, never read\n'
         '>>>>>>> SEEDED\n')

text = open(DOC, encoding='utf-8').read()
if '<<<<<<< SEEDED' in text:
    print('seed: already applied to docs/SUBSTRATES.md')
    sys.exit(0)
if not text.endswith('\n'):
    text += '\n'
open(DOC, 'w', encoding='utf-8', newline='').write(text + BLOCK)
print('seed: appended a conflict block to docs/SUBSTRATES.md')
