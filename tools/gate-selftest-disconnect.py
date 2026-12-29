#!/usr/bin/env python3
"""Gate for row the-selftest-survives-a-client-disconnect.

Fails at base: make_handler's response writers (_send, _send_html, _send_raw) call self.wfile.write
without catching a client disconnect, so a client that aborts raises ConnectionAbortedError
([WinError 10053]) from the serving thread - the flake recorded in
docs/evidence/control-panel-model-state-tile.md.

Passes once each writer catches (ConnectionAbortedError, ConnectionResetError, BrokenPipeError,
OSError) and the evidence note records the measured traceback and the fix.
"""
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANAGER = os.path.join(ROOT, "tools", "manager.py")
NOTE = os.path.join(ROOT, "docs", "evidence", "the-selftest-survives-a-client-disconnect.md")


def fail(msg):
    print("gate: " + msg)
    sys.exit(1)


if not os.path.isfile(MANAGER):
    fail("tools/manager.py is missing")


class RaisingWfile:
    def __init__(self, exc):
        self.exc = exc
        self.writes = 0

    def write(self, data):
        self.writes += 1
        raise self.exc

    def flush(self):
        pass


def load_module():
    spec = importlib.util.spec_from_file_location("manager_under_gate", MANAGER)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["manager_under_gate"] = mod
    spec.loader.exec_module(mod)
    return mod


mod = load_module()
if not hasattr(mod, "make_handler") or not hasattr(mod, "Tokens"):
    fail("tools/manager.py no longer exports make_handler and Tokens")
mod._REQUEST_LOG = False
try:
    tokens = mod.Tokens(legacy="gate-legacy")
    H = mod.make_handler(tokens)
except Exception as exc:  # noqa: BLE001
    fail("could not build the handler: %s: %s" % (type(exc).__name__, exc))


class Headers(dict):
    def get(self, *a, **k):
        return '-'


def make_inst(wfile):
    h = object.__new__(H)
    h.send_response = lambda code, *a, **k: None
    h.send_header = lambda k, v: None
    h.end_headers = lambda: None
    h.wfile = wfile
    h.headers = Headers()
    h.command = 'GET'
    h.path = '/api/v1/status'
    return h


err = ConnectionAbortedError(10053, 'An established connection was aborted by the software in your host machine')

writer_checks = [
    ('_send', lambda h: H._send(h, 200, {'ok': True})),
    ('_send_html', lambda h: H._send_html(h, 200, '<p>ok</p>')),
    ('_send_raw', lambda h: H._send_raw(h, 200, b'ok', 'text/plain')),
]
for name, call in writer_checks:
    if not hasattr(H, name):
        fail("make_handler's handler has no %s method" % name)
    wfile = RaisingWfile(err)
    h = make_inst(wfile)
    try:
        call(h)
    except ConnectionAbortedError as exc:
        fail("H.%s raised ConnectionAbortedError(%s) from a disconnecting client" % (name, exc))
    except Exception as exc:  # noqa: BLE001
        fail("H.%s raised %s: %s from a disconnecting client" % (name, type(exc).__name__, exc))
    if wfile.writes < 1:
        fail("H.%s never wrote to wfile, so the disconnect path was not exercised" % name)

text = open(MANAGER, encoding="utf-8").read()
for token in ("ConnectionAbortedError", "ConnectionResetError", "BrokenPipeError"):
    if token not in text:
        fail("tools/manager.py does not name %s" % token)

if not os.path.isfile(NOTE):
    fail("docs/evidence/the-selftest-survives-a-client-disconnect.md is missing")
note = open(NOTE, encoding="utf-8").read()
for token in ("10053", "ConnectionAbortedError", "_send"):
    if token not in note:
        fail("evidence note does not name %s" % token)

print("gate: OK - the handler's response writers survive a disconnecting client")
sys.exit(0)
