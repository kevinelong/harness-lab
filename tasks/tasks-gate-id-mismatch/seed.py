#!/usr/bin/env python3
"""Seed: a task directory whose manifest names a different id."""
import json
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
DIR = os.path.join(ROOT, 'tasks', 'seed-fixture-mismatch')
os.makedirs(DIR, exist_ok=True)
manifest = {'id': 'other-id', 'title': 'Seeded task with a mismatched id',
            'statement': 'The task-set gate is red.', 'acceptance': ['python', 'tools/check-docs.py', '--root', '.'],
            'seed': 'seed.py', 'fix': 'fix.py', 'targets': ['docs/SUBSTRATES.md']}
with open(os.path.join(DIR, 'task.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(manifest, fh, indent=2)
    fh.write('\n')
for name in ('seed.py', 'fix.py'):
    with open(os.path.join(DIR, name), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('#!/usr/bin/env python3\nprint("seeded stand-in")\n')
print('seed: wrote tasks/seed-fixture-mismatch with id "other-id"')
