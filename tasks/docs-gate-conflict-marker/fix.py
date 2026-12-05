#!/usr/bin/env python3
"""Reference fix: remove the seeded conflict block, and nothing else."""
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
DOC = os.path.join(ROOT, 'docs', 'SUBSTRATES.md')

text = open(DOC, encoding='utf-8').read()
start = text.find('\n<<<<<<< SEEDED\n')
if start < 0:
    print('fix: no seeded block in docs/SUBSTRATES.md')
    sys.exit(0)
end = text.find('>>>>>>> SEEDED\n', start)
if end < 0:
    sys.exit('fix: the seeded block has no closing marker - the document is not the one this fix repairs')
text = text[:start] + text[end + len('>>>>>>> SEEDED\n'):]
open(DOC, 'w', encoding='utf-8', newline='').write(text)
print('fix: removed the seeded conflict block from docs/SUBSTRATES.md')
