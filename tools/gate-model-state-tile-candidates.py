#!/usr/bin/env python3
"""Gate for model-state-tile-dashboard-candidates.

Fails at base: docs/evidence/model-state-tile-dashboard-candidates.md does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, 'docs', 'evidence', 'model-state-tile-dashboard-candidates.md')
if not os.path.isfile(path):
    print('gate: FAIL - docs/evidence/model-state-tile-dashboard-candidates.md is missing')
    sys.exit(1)
text = open(path, encoding='utf-8').read()
low = text.lower()
missing = []
cands = ['llama-server', 'lm studio', 'custom']
for c in cands:
    if c not in low:
        missing.append('evidence does not consider candidate %r' % c)
for field in ('prefill', 'decode', 'vram', 'context fill'):
    if field not in low:
        missing.append('evidence does not cover field %r' % field)
if 'recommend' not in low:
    missing.append('evidence states no recommendation')
if '052' not in text:
    missing.append('evidence must cite source 052 (photos-posts/052.md)')
if missing:
    for m in missing:
        print('gate: FAIL - ' + m)
    sys.exit(1)
print('gate: OK - model-state tile dashboard candidates compared with recommendation')
sys.exit(0)
