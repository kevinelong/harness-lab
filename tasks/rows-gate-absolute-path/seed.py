#!/usr/bin/env python3
"""Seed: add a plan row whose declared file is absolute, which `tools/check-task-set.py` refuses."""
import json
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'rows', 'seed-fixture-absolute-path.json')

ROW = {
    'id': 'seed-fixture-absolute-path',
    'title': 'A file path that only resolves on the machine that wrote it',
    'acceptance': 'none - this row exists to be refused',
    'files': ['C:/Users/kevin/harness-lab/tools/check-docs.py'],
    'status': 'pending',
    'origin': 'worker',
    'kind': 'none',
}

with open(PATH, 'w', encoding='utf-8', newline='') as fh:
    json.dump(ROW, fh, indent=1)
    fh.write('\n')
print('seed: added docs/rows/seed-fixture-absolute-path.json with an absolute files entry')
