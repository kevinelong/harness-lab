#!/usr/bin/env python3
"""Gate for control-panel-phase-4-attention-and-hardening (Fleet Control Phase 4).

Fails at base: tools/control_ui.html has no deep-link handling (location.hash /
hashchange), no token rotation control (id="rotateToken" calling
/api/v1/token/rotate), no audit view calling /api/v1/audit, and its
prefers-reduced-motion block disables only one glyph animation (no
transition:none); tools/manager.py serves no /api/v1/token/rotate and no
/api/v1/audit, and answers no request with 429 + Retry-After; its --selftest
prints none of the three Phase 4 PASS lines; docs/evidence/
control-panel-phase-4-attention-and-hardening.md does not exist.

The contract read here is Phase 4 of docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md
("Attention polish + operational hardening: Transition motion, reduced-motion,
optional haptics/sound, deep links, tailnet serving instructions, token rotation
UI, rate limiting, audit view. Gate: accessibility checklist (contrast, focus
order, no colour-only encoding, screen-reader labels) and security selftest
(loopback bind, bearer required, no shell path, CSRF/origin check)"):

  tools/control_ui.html
    - deep link: reads location.hash (or location.search) to open the room named
      by the link and listens for hashchange
    - a token rotation control: an element with id="rotateToken" that posts to
      /api/v1/token/rotate
    - an audit view that fetches /api/v1/audit
    - the @media (prefers-reduced-motion:reduce) block also sets transition:none
  tools/manager.py
    - serves POST /api/v1/token/rotate (issues a new token; the old one is refused)
    - serves GET /api/v1/audit (the committed manager writes; bearer required)
    - refuses an excessive request rate with HTTP 429 and a Retry-After header
    - python tools/manager.py --selftest exits 0 and prints:
        PASS the audit view lists the committed manager writes and refuses a bad token
        PASS the token rotation endpoint issues a new token and refuses the old one
        PASS an excessive request rate is answered 429 with Retry-After
  python tools/check-docs.py --root . exits 0.
  docs/evidence/control-panel-phase-4-attention-and-hardening.md exists and
  states the deep link, token rotation, rate limit, audit view, reduced motion
  and the plan it follows.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI = os.path.join(ROOT, 'tools', 'control_ui.html')
MANAGER = os.path.join(ROOT, 'tools', 'manager.py')
EVIDENCE = os.path.join(ROOT, 'docs', 'evidence',
                        'control-panel-phase-4-attention-and-hardening.md')

SELFTEST_PASS = (
    'the audit view lists the committed manager writes and refuses a bad token',
    'the token rotation endpoint issues a new token and refuses the old one',
    'an excessive request rate is answered 429 with Retry-After',
)

REDUCED_RE = re.compile(r'@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)')


def _reduced_block(html):
    """The text of the prefers-reduced-motion media block."""
    m = REDUCED_RE.search(html)
    if not m:
        return ''
    start = m.end()
    i = html.find('{', start)
    if i == -1:
        return ''
    depth = 0
    for j in range(i, len(html)):
        if html[j] == '{':
            depth += 1
        elif html[j] == '}':
            depth -= 1
            if depth == 0:
                return html[i:j + 1]
    return html[i:]


def main():
    missing = []
    if not os.path.isfile(UI):
        print('gate: FAIL - tools/control_ui.html is missing')
        sys.exit(1)
    html = open(UI, encoding='utf-8').read()

    if 'location.hash' not in html and 'location.search' not in html:
        missing.append('control_ui.html has no deep link (never reads location.hash or location.search)')
    if 'hashchange' not in html:
        missing.append('control_ui.html has no hashchange listener for deep links')
    if 'id="rotateToken"' not in html:
        missing.append('control_ui.html has no token rotation control id="rotateToken"')
    if '/api/v1/token/rotate' not in html:
        missing.append('control_ui.html does not call /api/v1/token/rotate')
    if '/api/v1/audit' not in html:
        missing.append('control_ui.html has no audit view calling /api/v1/audit')

    block = _reduced_block(html)
    if not block:
        missing.append('control_ui.html has no @media (prefers-reduced-motion:reduce) block')
    elif 'transition:none' not in block.replace(' ', ''):
        missing.append('the prefers-reduced-motion block does not set transition:none')

    if not os.path.isfile(MANAGER):
        missing.append('tools/manager.py is missing')
    else:
        src = open(MANAGER, encoding='utf-8').read()
        if '/api/v1/token/rotate' not in src:
            missing.append('manager.py serves no /api/v1/token/rotate endpoint')
        if '/api/v1/audit' not in src:
            missing.append('manager.py serves no /api/v1/audit endpoint')
        if 'Retry-After' not in src:
            missing.append('manager.py answers no request with a Retry-After header')
        p = subprocess.run([sys.executable, MANAGER, '--selftest'], cwd=ROOT,
                           capture_output=True, text=True, timeout=300)
        out = (p.stdout or '') + '\n' + (p.stderr or '')
        if p.returncode != 0:
            missing.append('manager.py --selftest exit %d' % p.returncode)
        for line in SELFTEST_PASS:
            if ('PASS ' + line) not in out:
                missing.append('selftest missing PASS: ' + line)

    if not os.path.isfile(EVIDENCE):
        missing.append('docs/evidence/control-panel-phase-4-attention-and-hardening.md is missing')
    else:
        low = open(EVIDENCE, encoding='utf-8').read().lower()
        for token in ('deep link', 'token rotation', 'rate limit', 'audit',
                      'reduced motion', 'project-control-ux-plan-2026-12-19'):
            if token not in low:
                missing.append('evidence does not state %r' % token)

    d = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'check-docs.py'),
                        '--root', ROOT], cwd=ROOT, capture_output=True, text=True, timeout=120)
    if d.returncode != 0:
        missing.append('python tools/check-docs.py --root . exited %d' % d.returncode)

    if missing:
        for m in missing:
            print('gate: FAIL - ' + m)
        sys.exit(1)
    print('gate: OK - Fleet Control Phase 4 links to a room, rotates the token, rate limits, '
          'serves the audit view, and honours reduced motion')
    sys.exit(0)


if __name__ == '__main__':
    main()
