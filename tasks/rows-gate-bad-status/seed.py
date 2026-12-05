#!/usr/bin/env python3
"""Seed: write a row the row gate must refuse."""
import json
import os
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
PATH = os.path.join(ROOT, 'docs', 'rows', 'seed-fixture-bad-status.json')
ROW = {
    "id": "seed-fixture-bad-status",
    "title": "Seeded row with an unknown status",
    "acceptance": "python tools/check-docs.py --root .",
    "files": [
        "docs/SUBSTRATES.md"
    ],
    "status": "wip"
}
with open(PATH, 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(ROW, fh, indent=2)
    fh.write('\n')
print('seed: wrote docs/rows/' + 'seed-fixture-bad-status.json')
