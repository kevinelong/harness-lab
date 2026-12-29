# Evidence - the-selftest-survives-a-client-disconnect (2026-12-29)

Task: `the-selftest-survives-a-client-disconnect`
Source: `docs/evidence/control-panel-model-state-tile.md` (landed 2026-12-28 at
`fe98716`), section "Note on a transient selftest failure": the first
`python tools/manager.py --selftest` run ended with a
`ConnectionAbortedError: [WinError 10053]` from the in-process HTTP server and
the immediate re-run exited 0.

## What changed

- `tools/manager.py` (`make_handler`): `_send`, `_send_html` and `_send_raw`
  wrap their header-plus-body write in
  `try/except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError, OSError)`
  and return on the abort, instead of letting the socket error escape the
  serving thread. The SSE stream (`_stream_projects`) already caught
  `(BrokenPipeError, ConnectionResetError, OSError)`; the three response writers
  did not. Nothing else in the handler changed.
- `tools/gate-selftest-disconnect.py`: the row's gate (already on this branch).
  At base it fails with
  `gate: H._send raised ConnectionAbortedError([Errno 10053] An established connection was aborted by the software in your host machine) from a disconnecting client`
  (exit 1); after the fix it prints
  `gate: OK - the handler's response writers survive a disconnecting client`
  (exit 0).

## Measured traceback (WinError 10053)

Reproduced 2026-12-29 at base (before the fix) against a real
`ThreadingHTTPServer(('127.0.0.1', 0), make_handler(tokens))`, with a real TCP
client that sends `GET /api/v1/model-state` and closes immediately (half the
connections with `SO_LINGER` `(1, 0)` for an RST). 300 connections fired in a
loop produced repeated `ConnectionAbortedError: [WinError 10053]` escapes from
the serving thread (stderr tracebacks; the server's threads interleave on
stderr, and the block below is one complete traceback from the captured log):

```text
Exception occurred during processing of request from ('127.0.0.1', 52818)
Traceback (most recent call last):
  File "C:\Program Files\Python311\Lib\socketserver.py", line 691, in process_request_thread
    self.finish_request(request, client_address)
  File "C:\Program Files\Python311\Lib\socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "C:\Program Files\Python311\Lib\socketserver.py", line 755, in __init__
    self.handle()
  File "C:\Program Files\Python311\Lib\http\server.py", line 436, in handle
    self.handle_one_request()
  File "C:\Program Files\Python311\Lib\http\server.py", line 424, in handle_one_request
    method()
  File "C:\Users\kevin\harness-lab-work\the-selftest-survives-a-client-disconnect\tools/manager.py", line 2554, in do_GET
    self._send(200, model_state_tile())
  File "C:\Users\kevin\harness-lab-work\the-selftest-survives-a-client-disconnect\tools/manager.py", line 2429, in _send
    self.wfile.write(body)
  File "C:\Program Files\Python311\Lib\socketserver.py", line 834, in write
    self._sock.sendall(b)
ConnectionAbortedError: [WinError 10053] An established connection was aborted by the software in your host machine
```

`_send` at line 2429 (`self.wfile.write(body)`) is the writer the row names; the
same unguarded `self.wfile.write(body)` was at the end of `_send_html` and
`_send_raw`.

## Writers fixed and verified

After the fix, the same 300-connection rapid-close run against this worktree's
`tools/manager.py` produced **0** tracebacks naming any `manager.py` frame and
**0** `WinError 10053`; the 138 tracebacks still printed were all the read-side
`handle_one_request` -> `readline` `ConnectionResetError: [WinError 10054]`
raised before any handler method runs (the client closed before the request
line arrived), outside the response writers this row names.

Each of `_send`, `_send_html` and `_send_raw` now returns silently when
`self.wfile.write` (or the header flush inside the same block) raises
`ConnectionAbortedError`, `ConnectionResetError`, `BrokenPipeError` or `OSError`;
`tools/manager.py` names all three socket-abort exceptions.

- `python tools/gate-selftest-disconnect.py` -> exit 0,
  `gate: OK - the handler's response writers survive a disconnecting client`
  (the gate drives `H._send`, `H._send_html` and `H._send_raw` with a
  `wfile.write` that raises `ConnectionAbortedError(10053)` and requires each
  writer to return after at least one write attempt).
- `python tools/manager.py --selftest` -> exit 0, 123 `PASS` lines and 0 `FAIL`
  lines; last line:
  `PASS the pairing endpoint is rate-limited per source address codes=[403, 403, 403, 403, 403, 403, 429, 429, 429, 429, 429, 429]`,
  followed by `capability: repos, rows, last, report, unblock, add, comment` and
  `auth: 5 device token(s): selftest-phone, burst, selftest-auditor, selftest-rotate, selftest-pair`.
- `python tools/check-docs.py --root .` -> `check-docs: ok`, exit 0.
