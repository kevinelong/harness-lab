#!/usr/bin/env python3
"""Gate for harness-settings-output-style-readback.

Fails at base: docs/evidence/harness-settings-output-style-readback.md does not exist.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, 'docs', 'evidence', 'harness-settings-output-style-readback.md')
if not os.path.isfile(path):
    print('gate: FAIL - docs/evidence/harness-settings-output-style-readback.md is missing')
    sys.exit(1)
text = open(path, encoding='utf-8').read()
low = text.lower()
missing = []
if 'outputstyle' not in low and 'output-style' not in low and 'output style' not in low:
    missing.append('evidence does not name outputStyle / output style')
if 'approval' not in low:
    missing.append('evidence does not name approvalMode / approval setting')
if 'setting' not in low or 'effect' not in low:
    missing.append('evidence needs a table with Setting / Value / Observed effect columns')
if not re.search(r'(\.log|logs/|config\.yml|\.json)', text):
    missing.append('evidence must name the config file and a run/driver log it read')
if missing:
    for m in missing:
        print('gate: FAIL - ' + m)
    sys.exit(1)
print('gate: OK - harness output-style/approval settings read back with observed effects')
sys.exit(0)
