#!/usr/bin/env python3
"""Gate for ledger-records-max-concurrent-agents-supervised.

Fails at base: tools/supervisor-envelope.py does not exist.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tool = os.path.join(ROOT, 'tools', 'supervisor-envelope.py')
if not os.path.isfile(tool):
    print('gate: FAIL - tools/supervisor-envelope.py is missing')
    sys.exit(1)
missing = []
p = subprocess.run([sys.executable, tool, '--selftest'], cwd=ROOT, capture_output=True, text=True, timeout=120)
out = (p.stdout or '') + '\n' + (p.stderr or '')
if p.returncode != 0:
    missing.append('--selftest exit %d' % p.returncode)
if not any(ch.isdigit() for ch in out):
    missing.append('--selftest prints no numeric max concurrency')
p2 = subprocess.run([sys.executable, tool, '--repo', ROOT], cwd=ROOT, capture_output=True, text=True, timeout=60)
out2 = (p2.stdout or '') + '\n' + (p2.stderr or '')
if p2.returncode != 0:
    missing.append('--repo exit %d' % p2.returncode)
if '2' not in out2 or 'cap' not in out2.lower():
    missing.append('--repo does not print the running count with the declared cap 2')
ev = os.path.join(ROOT, 'docs', 'evidence', 'ledger-records-max-concurrent-agents-supervised.md')
if not os.path.isfile(ev):
    missing.append('docs/evidence/ledger-records-max-concurrent-agents-supervised.md is missing')
else:
    t = open(ev, encoding='utf-8').read()
    if not any(ch.isdigit() for ch in t) or 'plan-state.db' not in t:
        missing.append('evidence must record a measured number and name plan-state.db')
if missing:
    for m in missing:
        print('gate: FAIL - ' + m)
    sys.exit(1)
print('gate: OK - supervisor envelope measured and recorded')
sys.exit(0)
