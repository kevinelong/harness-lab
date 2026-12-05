#!/usr/bin/env python3
"""Reference fix: remove the empty file. A document with no content is a stray, not a document."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'SEEDED-EMPTY-DOCUMENT.md')

if not os.path.exists(PATH):
    print('fix: docs/SEEDED-EMPTY-DOCUMENT.md is already absent')
    sys.exit(0)
if open(PATH, encoding='utf-8').read().strip():
    sys.exit('fix: docs/SEEDED-EMPTY-DOCUMENT.md has content - the file is not the empty one this fix removes')
os.remove(PATH)
print('fix: removed the empty docs/SEEDED-EMPTY-DOCUMENT.md')
