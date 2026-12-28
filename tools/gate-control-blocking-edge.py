#!/usr/bin/env python3
"""Gate for fleet-control-shows-the-blocking-edge.

Fails at base: manager.py has no blocking-edge computation and no selftest PASS line for it.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
missing = []
proc = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'manager.py'), '--selftest'],
                      cwd=ROOT, capture_output=True, text=True, timeout=300)
combined = (proc.stdout or '') + '\n' + (proc.stderr or '')
if proc.returncode != 0:
    missing.append('manager.py --selftest exit %d' % proc.returncode)
if 'PASS ' not in combined or 'blocking edge' not in combined.lower():
    missing.append('selftest has no PASS line containing "blocking edge"')
try:
    src = open(os.path.join(ROOT, 'tools', 'manager.py'), encoding='utf-8').read()
except OSError as exc:
    src = ''
    missing.append('manager.py unreadable: %s' % exc)
if 'blocking_edges' not in src:
    missing.append('manager.py has no blocking_edges computation/snapshot field')
try:
    html = open(os.path.join(ROOT, 'tools', 'control_ui.html'), encoding='utf-8').read()
except OSError as exc:
    html = ''
    missing.append('control_ui.html unreadable: %s' % exc)
if 'blocking' not in html.lower():
    missing.append('control_ui.html does not render the blocking edge')
if missing:
    for m in missing:
        print('gate: FAIL - ' + m)
    sys.exit(1)
print('gate: OK - blocking edges computed, exposed and rendered')
sys.exit(0)
