#!/usr/bin/env python3
"""Gate for the-control-ux-plan-records-phase-4-as-built.

Red at base (2026-12-29 02:35): docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md Phase 4
still says "The tailnet serving instructions and opt-in haptics/sound stay
unbuilt", though both landed on 2026-12-29 (7e6daa6 and 19b2d20).
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
plan = os.path.join(ROOT, 'docs', 'PROJECT-CONTROL-UX-PLAN-2026-12-19.md')
problems = []

if not os.path.isfile(plan):
    problems.append('docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md is missing')
    text = ''
else:
    text = open(plan, encoding='utf-8').read()

low = text.lower()
if 'stay unbuilt' in low:
    problems.append('the plan still says the tailnet serving instructions and haptics/sound "stay unbuilt"')

start = text.find('### Phase 4')
end = text.find('## 8.', start) if start >= 0 else -1
if start < 0 or end < 0:
    problems.append('the Phase 4 section or the section 8 heading is missing from the plan')
    section = ''
else:
    section = text[start:end]

for token in ('docs/CONTROL-PANEL-TAILNET.md',
              'docs/evidence/the-control-panel-opt-in-haptics-and-sound.md',
              'the-control-panel-documents-tailnet-serving',
              'the-control-panel-opt-in-haptics-and-sound'):
    if token not in section:
        problems.append('the Phase 4 section does not name %s' % token)

for rel in ('docs/CONTROL-PANEL-TAILNET.md',
            'docs/evidence/the-control-panel-opt-in-haptics-and-sound.md'):
    if not os.path.isfile(os.path.join(ROOT, rel)):
        problems.append('%s is missing - the citations would name nothing' % rel)

for gate in ('gate-control-tailnet-doc.py', 'gate-control-haptics-sound.py'):
    path = os.path.join(ROOT, 'tools', gate)
    if not os.path.isfile(path):
        problems.append('tools/%s is missing' % gate)
    else:
        r = subprocess.run([sys.executable, path], cwd=ROOT,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if r.returncode != 0:
            problems.append('tools/%s exits %d (the landed work must stay green)'
                            % (gate, r.returncode))

docs = os.path.join(ROOT, 'tools', 'check-docs.py')
r = subprocess.run([sys.executable, docs, '--root', ROOT], cwd=ROOT,
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
if r.returncode != 0:
    problems.append('check-docs.py exits %d: %s' % (
        r.returncode, r.stdout.decode('utf-8', 'replace').strip().splitlines()[-1] if r.stdout else ''))

if problems:
    print('gate: FAIL')
    for p in problems:
        print('  - ' + p)
    sys.exit(1)
print('gate: OK - the Phase 4 plan section records the tailnet doc and haptics/sound rows as built')
sys.exit(0)
