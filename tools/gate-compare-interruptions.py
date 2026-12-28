#!/usr/bin/env python3
"""Gate for harness-compare-reports-interruptions-and-review-time.

Fails at base: tools/compare-attention-metrics.py does not exist.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tool = os.path.join(ROOT, 'tools', 'compare-attention-metrics.py')
missing = []
if not os.path.isfile(tool):
    print('gate: FAIL - tools/compare-attention-metrics.py is missing')
    sys.exit(1)
p = subprocess.run([sys.executable, tool, '--selftest'], cwd=ROOT, capture_output=True, text=True, timeout=120)
out = (p.stdout or '') + '\n' + (p.stderr or '')
if p.returncode != 0:
    missing.append('compare-attention-metrics.py --selftest exit %d' % p.returncode)
for key in ('interruptions_per_task', 'review_minutes'):
    if key not in out:
        missing.append('selftest output does not print %s' % key)
src = open(os.path.join(ROOT, 'tools', 'harness-compare.py'), encoding='utf-8').read()
for key in ('interruptions_per_task', 'review_minutes'):
    if key not in src:
        missing.append('harness-compare.py does not reference %s' % key)
ev = os.path.join(ROOT, 'docs', 'evidence', 'harness-compare-reports-interruptions-and-review-time.md')
if not os.path.isfile(ev):
    missing.append('docs/evidence/harness-compare-reports-interruptions-and-review-time.md is missing')
else:
    t = open(ev, encoding='utf-8').read()
    if 'interruptions_per_task' not in t or 'review_minutes' not in t:
        missing.append('evidence must state where interruptions_per_task and review_minutes are captured or not captured')
if missing:
    for m in missing:
        print('gate: FAIL - ' + m)
    sys.exit(1)
print('gate: OK - harness-compare reports interruptions_per_task and review_minutes')
sys.exit(0)
