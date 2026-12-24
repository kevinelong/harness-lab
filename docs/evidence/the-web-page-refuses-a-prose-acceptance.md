# Evidence: the web-page row filing refuses an acceptance that names no runnable command

Row: `the-web-page-refuses-a-prose-acceptance`. Measured 2026-12-23.

## Change

`tools/manager.py` `add_row` (the filing door behind `POST /repos/<repo>/add`, the web page and the MCP tool) now
runs the same `_acceptance_command()` extractor that `unblock` already uses. An acceptance that names no runnable
command is refused `400` with an error naming `runnable command`, before anything is written; a python or powershell
acceptance still files. The selftest gained a PASS check for the refused prose acceptance and its other add fixtures
now carry runnable acceptances so they test what they claim to test.

## Gate, at base (red)

```
$ python tools/gate-row-acceptance.py
FAIL  a prose acceptance is refused 400 naming runnable command  code=200 ans={'ok': True, ..., 'path': 'docs/rows/prose-row.json', ...}
FAIL  a refused prose row leaves no spec file  spec exists
PASS  a powershell acceptance still files
PASS  a python acceptance still files
FAIL  manager selftest exits 0 and proves the prose refusal  exit=0 matches=0
gate: 5 check(s), 3 failed
```

## Gate, after the change (green)

```
$ python tools/gate-row-acceptance.py
PASS  a prose acceptance is refused 400 naming runnable command
PASS  a refused prose row leaves no spec file
PASS  a powershell acceptance still files
PASS  a python acceptance still files
PASS  manager selftest exits 0 and proves the prose refusal
gate: 5 check(s), 0 failed
```

Exit code 0.

## Selftest

```
$ python tools/manager.py --selftest
SELFTEST_EXIT=0
109 PASS lines, 0 FAIL
PASS a prose acceptance naming no runnable command is refused by name code=400 {'ok': False, 'error': "refused: a row acceptance names no runnable command - give a command a machine can run and check, like a python or powershell gate: 'New apk publicly visible on github'"}
```

## Documentation

`docs/REMOTE-ACCESS.md` already carried the refusal sentence ("an acceptance that names no runnable command (refused
400 naming `runnable command`; measured 2026-12-23 ...)") at the base commit, so no edit was needed there.
