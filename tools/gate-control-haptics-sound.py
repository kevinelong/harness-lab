#!/usr/bin/env python3
"""Gate for the-control-panel-opt-in-haptics-and-sound.

Fails at base: docs/evidence/the-control-panel-opt-in-haptics-and-sound.md
does not exist, and tools/control_ui.html has no sound/haptics toggle
(tokens verified absent before this row was queued, 2026-12-29 01:41).
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = os.path.join(ROOT, 'tools', 'control_ui.html')
mgr = os.path.join(ROOT, 'tools', 'manager.py')
ev = os.path.join(ROOT, 'docs', 'evidence',
                  'the-control-panel-opt-in-haptics-and-sound.md')

problems = []

if not os.path.isfile(ev):
    problems.append('docs/evidence/the-control-panel-opt-in-haptics-and-sound.md is missing')

html = open(ui, encoding='utf-8').read() if os.path.isfile(ui) else ''
if not html:
    problems.append('tools/control_ui.html is missing')
else:
    for token in ('soundToggle', 'hapticsToggle', 'fleetcontrol.sound', 'fleetcontrol.haptics'):
        if token not in html:
            problems.append('tools/control_ui.html has no %r - the toggle or its stored preference is missing' % token)
    if 'navigator.vibrate(' not in html:
        problems.append('tools/control_ui.html does not call navigator.vibrate( for haptics')
    if 'AudioContext' not in html:
        problems.append('tools/control_ui.html does not use AudioContext for the opt-in tone')

if os.path.isfile(ev):
    text = open(ev, encoding='utf-8').read()
    low = text.lower()
    for phrase, why in (('default off', 'the default-off state'),
                        ('prefers-reduced-motion', 'the reduced-motion silence'),
                        ('user gesture', 'the user-gesture requirement for audio'),
                        ('manager.py --selftest', 'the measured selftest')):
        if phrase not in low:
            problems.append('the evidence note does not name %s (%s)' % (why, phrase))

# The selftest must exit 0 and print PASS lines that name the sound and haptics toggles defaulting off.
if not problems:
    try:
        r = subprocess.run([sys.executable, mgr, '--selftest'], cwd=ROOT,
                           capture_output=True, text=True, timeout=120)
    except Exception as e:
        problems.append('manager.py --selftest could not run: %s' % e)
    else:
        out = (r.stdout or '') + (r.stderr or '')
        if r.returncode != 0:
            problems.append('manager.py --selftest exited %d' % r.returncode)
        else:
            passes = [l for l in out.splitlines() if l.startswith('PASS ')]
            for word in ('sound', 'haptics'):
                if not any(word in l.lower() and 'default' in l.lower() for l in passes):
                    problems.append('manager.py --selftest prints no PASS line naming %s defaulting off' % word)

if problems:
    for p in problems:
        print('gate: ' + p)
    sys.exit(1)
print('gate: haptics/sound toggles present, default off, reduced-motion silent, selftest PASS')
sys.exit(0)
