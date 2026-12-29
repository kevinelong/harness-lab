#!/usr/bin/env python3
"""Gate for the-control-panel-documents-tailnet-serving.

Fails at base: docs/CONTROL-PANEL-TAILNET.md and
docs/evidence/the-control-panel-documents-tailnet-serving.md do not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
doc = os.path.join(ROOT, 'docs', 'CONTROL-PANEL-TAILNET.md')
ev = os.path.join(ROOT, 'docs', 'evidence', 'the-control-panel-documents-tailnet-serving.md')
mgr_path = os.path.join(ROOT, 'tools', 'manager.py')

missing = []
for p in (doc, ev):
    if not os.path.isfile(p):
        missing.append('%s is missing' % os.path.relpath(p, ROOT).replace(os.sep, '/'))

mgr = open(mgr_path, encoding='utf-8').read() if os.path.isfile(mgr_path) else ''
for token in ('MANAGER_ALLOW_NONLOOPBACK', 'MANAGER_PUBLIC_BASE', 'fleetcontrol://pair',
              "'--serve'", "'--issue'", "'--pair-code'", "'--list'", "'--revoke'", 'SAFE_VERBS',
              "'ip', '-4'"):
    if token not in mgr:
        missing.append('tools/manager.py no longer contains %r - the doc cites a mechanic that moved' % token)

if os.path.isfile(doc):
    text = open(doc, encoding='utf-8').read()
    low = text.lower()
    required = [
        ('127.0.0.1', 'the default loopback bind'),
        ('--serve', 'the serve invocation'),
        ('--port 8765', 'the default port'),
        ('MANAGER_ALLOW_NONLOOPBACK=1', 'the non-loopback bind guard'),
        ('tailscale ip -4', 'how to find the tailnet address'),
        ('--issue', 'minting a device token'),
        ('--pair-code', 'the one-time pairing code'),
        ('--list', 'listing device tokens'),
        ('--revoke', 'revoking a device token'),
        ('--rotate', 'rotating a device token'),
        ('fleetcontrol://pair', 'the pairing payload scheme'),
        ('MANAGER_PUBLIC_BASE', 'the advertised base override'),
        ('MANAGER_TOKEN', 'the legacy shared token'),
        ('Authorization: Bearer', 'the bearer auth header'),
        ('tailscale serve', 'how TLS/fronting is left to tailnet'),
        ('repos', 'the verb list'),
        ('unblock', 'the verb list'),
    ]
    for needle, what in required:
        if needle not in text:
            missing.append('docs/CONTROL-PANEL-TAILNET.md does not name %s (%r)' % (what, needle))
    for word in ('no shell', 'verb'):
        if word not in low:
            missing.append('docs/CONTROL-PANEL-TAILNET.md does not state the %r boundary' % word)
    if 'tls' not in low and 'https' not in low:
        missing.append('docs/CONTROL-PANEL-TAILNET.md does not state who provides TLS')

if os.path.isfile(ev):
    et = open(ev, encoding='utf-8').read()
    for needle in ('MANAGER_ALLOW_NONLOOPBACK', 'exit 0', '--serve --host'):
        if needle not in et:
            missing.append('evidence does not record %r' % needle)

if missing:
    for m in missing:
        print('gate: FAIL - ' + m)
    sys.exit(1)
print('gate: OK - Fleet Control tailnet serving instructions name the real bind guard, token flow and TLS boundary')
sys.exit(0)
