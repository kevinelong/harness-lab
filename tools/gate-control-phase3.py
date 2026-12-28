#!/usr/bin/env python3
"""Gate for control-panel-phase-3-mobile-pwa (Fleet Control Phase 3).

Fails at base: tools/control_ui.html has no 480px mobile layout, no project
switcher with an attention badge, no sticky compact summary, no bottom-anchored
composer, no manifest link and no service worker registration; tools/manager.py
serves no /app/manifest.webmanifest or /app/sw.js and its --selftest prints none
of the two PWA PASS lines; docs/evidence/control-panel-phase-3-mobile-pwa.md
does not exist.

The contract read here is Phase 3 of docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md
("Mobile + PWA: Mobile layout, hamburger switcher with badge, sticky compact
summary, bottom composer, offline shell/reconnect"):

  tools/control_ui.html
    - a `@media (max-width:480px)` block holding the phone layout
    - a project switcher: button id="switcher" with a badge id="switcherBadge"
      showing the attention count
    - a compact summary: id="compactSummary", styled sticky inside the 480px block
    - the composer anchored to the bottom of the phone viewport: the 480px block
      makes #composerCard position:fixed with bottom:0
    - <link rel="manifest" href="/app/manifest.webmanifest">
    - navigator.serviceWorker.register('/app/sw.js')
    - online/offline listeners that set the #conn chip to 'offline' when the
      network drops and re-request the snapshot when it returns
  tools/manager.py --selftest exits 0 and prints
    PASS the PWA manifest is served without a token and names standalone display
    PASS the service worker is served without a token and caches the app shell
    where GET /app/manifest.webmanifest returns 200 application/manifest+json with
    start_url /app, display standalone and at least one icon, and GET /app/sw.js
    returns 200 JavaScript text with an install handler caching the app shell and a
    fetch handler, both without an Authorization header.
  python tools/check-docs.py --root . exits 0.
  docs/evidence/control-panel-phase-3-mobile-pwa.md exists and states the mobile
  layout, switcher, compact summary, bottom composer, manifest, service worker,
  offline/reconnect behaviour, and cites the plan.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI = os.path.join(ROOT, 'tools', 'control_ui.html')
MANAGER = os.path.join(ROOT, 'tools', 'manager.py')
EVIDENCE = os.path.join(ROOT, 'docs', 'evidence',
                        'control-panel-phase-3-mobile-pwa.md')

SELFTEST_PASS = (
    'the PWA manifest is served without a token and names standalone display',
    'the service worker is served without a token and caches the app shell',
)

MOBILE_RE = re.compile(r'@media\s*\(\s*max-width\s*:\s*480px\s*\)')


def _mobile_block(html):
    """The text of the 480px media block (the next top-level rule joined)."""
    m = MOBILE_RE.search(html)
    if not m:
        return ''
    depth = 0
    start = m.end()
    i = html.find('{', start)
    if i == -1:
        return ''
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

    block = _mobile_block(html)
    if not block:
        missing.append('control_ui.html has no @media (max-width:480px) phone layout')
    else:
        if 'composerCard' not in block:
            missing.append('the 480px block does not anchor #composerCard')
        else:
            seg = block
            pos = seg.find('composerCard')
            seg = seg[pos:pos + 200]
            if 'position:fixed' not in seg.replace(' ', ''):
                missing.append('the 480px block does not set #composerCard position:fixed')
            if 'bottom:0' not in seg.replace(' ', ''):
                missing.append('the 480px block does not set #composerCard bottom:0')
        if 'compactSummary' not in block:
            missing.append('the 480px block does not style #compactSummary')
        else:
            pos = block.find('compactSummary')
            seg = block[pos:pos + 200].replace(' ', '')
            if 'position:sticky' not in seg and 'position:fixed' not in seg:
                missing.append('the 480px block does not make #compactSummary sticky')

    if 'id="switcher"' not in html:
        missing.append('control_ui.html has no project switcher button id="switcher"')
    if 'id="switcherBadge"' not in html:
        missing.append('control_ui.html has no switcher attention badge id="switcherBadge"')
    if 'id="compactSummary"' not in html:
        missing.append('control_ui.html has no compact summary id="compactSummary"')
    if not re.search(r'<link[^>]+rel="manifest"[^>]+href="/app/manifest\.webmanifest"', html):
        missing.append('control_ui.html has no <link rel="manifest" href="/app/manifest.webmanifest">')
    if 'navigator.serviceWorker.register(' not in html or "'/app/sw.js'" not in html:
        missing.append("control_ui.html does not register '/app/sw.js' via navigator.serviceWorker.register")
    if not re.search(r"addEventListener\(\s*'offline'", html):
        missing.append("control_ui.html has no offline event listener")
    if not re.search(r"addEventListener\(\s*'online'", html):
        missing.append("control_ui.html has no online (reconnect) event listener")

    if not os.path.isfile(MANAGER):
        missing.append('tools/manager.py is missing')
    else:
        p = subprocess.run([sys.executable, MANAGER, '--selftest'], cwd=ROOT,
                           capture_output=True, text=True, timeout=240)
        out = (p.stdout or '') + '\n' + (p.stderr or '')
        if p.returncode != 0:
            missing.append('manager.py --selftest exit %d' % p.returncode)
        for line in SELFTEST_PASS:
            if ('PASS ' + line) not in out:
                missing.append('selftest missing PASS: ' + line)

    if not os.path.isfile(EVIDENCE):
        missing.append('docs/evidence/control-panel-phase-3-mobile-pwa.md is missing')
    else:
        low = open(EVIDENCE, encoding='utf-8').read().lower()
        for token in ('mobile', 'switcher', 'compact summary', 'bottom', 'manifest',
                      'service worker', 'offline', 'reconnect',
                      'project-control-ux-plan-2026-12-19'):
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
    print('gate: OK - Fleet Control Phase 3 serves the phone layout, switcher, sticky summary, '
          'bottom composer, manifest and service worker')
    sys.exit(0)


if __name__ == '__main__':
    main()
