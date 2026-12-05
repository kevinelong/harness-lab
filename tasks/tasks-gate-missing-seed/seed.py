#!/usr/bin/env python3
"""Seed: a task manifest naming a seed script that does not exist."""
import json
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
DIR = os.path.join(ROOT, 'tasks', 'seed-fixture-no-seed')
os.makedirs(DIR, exist_ok=True)
manifest = {'id': 'seed-fixture-no-seed', 'title': 'Seeded task whose seed script is absent',
            'statement': 'The task-set gate is red.', 'acceptance': ['python', 'tools/check-docs.py', '--root', '.'],
            'seed': 'seed.py', 'fix': 'fix.py', 'targets': ['docs/SUBSTRATES.md']}
with open(os.path.join(DIR, 'task.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(manifest, fh, indent=2)
    fh.write('\n')
with open(os.path.join(DIR, 'fix.py'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('#!/usr/bin/env python3\nprint("seeded stand-in")\n')
print('seed: wrote tasks/seed-fixture-no-seed declaring an absent seed.py')
