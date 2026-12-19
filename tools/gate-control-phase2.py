#!/usr/bin/env python3
"""Gate for Fleet Control Phase 2: chat messages and question answers reach audited manager comments,
receipts reach acted with result links, and the room page has a per-project composer."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
required = (
    'a chat message becomes a committed manager comment',
    'an answer becomes a committed manager comment',
    'a message receipt becomes acted with a result link',
    'a merge blocker names the row, action and link',
    'a blocked row carries its label, action and blocker detail',
    'the snapshot carries actionable blocked row detail',
    'the room carries manager loop timing for queued acknowledgements',
)
ui = os.path.join(ROOT, 'tools', 'control_ui.html')
missing = []
proc = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'manager.py'), '--selftest'],
                      cwd=ROOT, capture_output=True, text=True, timeout=180)
combined = (proc.stdout or '') + '\n' + (proc.stderr or '')
if proc.returncode != 0:
    missing.append('manager.py --selftest exit %d' % proc.returncode)
for text in required:
    if ('PASS ' + text) not in combined:
        missing.append('selftest missing PASS: ' + text)
try:
    html = open(ui, encoding='utf-8').read()
except OSError as exc:
    html = ''
    missing.append('control_ui.html unreadable: %s' % exc)
if 'id="composer"' not in html:
    missing.append('control_ui.html has no id="composer"')
if '/messages' not in html or 'fetch(' not in html:
    missing.append('control_ui.html does not post messages')
if 'blocked_detail' not in html:
    missing.append('control_ui.html does not render blocked_detail')
if 'queued-ack' not in html:
    missing.append('control_ui.html does not acknowledge queued messages')
if missing:
    print('gate-control-phase2: FAIL')
    for item in missing:
        print('  - ' + item)
    sys.exit(1)
print('gate-control-phase2: PASS - chat and answers become committed comments with acted receipts; composer present')
