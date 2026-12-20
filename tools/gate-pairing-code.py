#!/usr/bin/env python3
"""Gate for one-time QR pairing codes: mint, exchange once for a device token, refuse wrong/used/expired."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
manager = os.path.join(ROOT, 'tools', 'manager.py')
missing = []

source = ''
try:
    with open(manager, encoding='utf-8') as fh:
        source = fh.read()
except OSError as exc:
    missing.append('manager.py unreadable: %s' % exc)
if source:
    if '--pair-code' not in source:
        missing.append('manager.py has no --pair-code option')
    if "'/pair'" not in source and '"/pair"' not in source and "'pair'" not in source:
        missing.append('manager.py has no POST /pair route')
    if 'pair_code' not in source and 'pair-codes' not in source and 'pair_codes' not in source:
        missing.append('manager.py has no pairing code store')

doc = ''
try:
    with open(os.path.join(ROOT, 'docs', 'REMOTE-ACCESS.md'), encoding='utf-8') as fh:
        doc = fh.read()
except OSError:
    pass
if 'POST /pair' not in doc and '`/pair`' not in doc:
    missing.append('docs/REMOTE-ACCESS.md does not document /pair')

required = (
    'a pairing code exchange yields a working device token',
    'a pairing code is single use',
    'an expired pairing code is refused',
    'a wrong pairing code is refused',
    'the pairing code registry stores only a hash',
)

if not missing:
    proc = subprocess.run([sys.executable, manager, '--selftest'], cwd=ROOT,
                          capture_output=True, text=True, timeout=300)
    combined = (proc.stdout or '') + '\n' + (proc.stderr or '')
    if proc.returncode != 0:
        missing.append('manager.py --selftest exit %d' % proc.returncode)
    for text in required:
        if ('PASS ' + text) not in combined:
            missing.append('selftest missing PASS: ' + text)

if missing:
    print('gate-pairing-code: FAIL')
    for item in missing:
        print('  - ' + item)
    sys.exit(1)
print('gate-pairing-code: PASS - pairing code exchange is one-time, expiring and hashed at rest')
