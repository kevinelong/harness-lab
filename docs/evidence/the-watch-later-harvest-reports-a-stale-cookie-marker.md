# Evidence: the-watch-later-harvest-reports-a-stale-cookie-marker

Date: 2026-12-17

## Change

`tools/watch-later-harvest/harvest.py` gains `--check-session` (and `--check-session --json`). It reads only
`%LOCALAPPDATA%\omp\watch-later\COOKIES-EXPIRED.txt` (or the directory given by `--state`): neither the network, nor
the browser, nor the credential store. Exit 0 means fresh; exit 3 means expired, printing the marker path and its
timestamp (the marker's first line). `--json` prints `{"session":"fresh"}` or
`{"session":"expired","marker":"...","timestamp":"..."}`. `tools/watch-later-harvest/README.md` documents the command
beside `--list-only`. `tools/gate-watch-later-session.py` (already committed with the row) was left as written.

## Measured

    $ python tools/gate-watch-later-session.py
    gate: watch-later session marker probe OK
    gate_exit=0

    $ python tools/watch-later-harvest/harvest.py --selftest >/dev/null && echo selftest_ok
    selftest_ok

With a temporary `LOCALAPPDATA` (no marker, then a marker holding `2026-12-17T09:00:00: refused`):

    fresh ['--check-session'] 0 watch-later session fresh: no COOKIES-EXPIRED.txt marker at ...\omp\watch-later\COOKIES-EXPIRED.txt
    fresh ['--check-session', '--json'] 0 {"session": "fresh"}
    stale ['--check-session'] 3 watch-later session expired: ...\omp\watch-later\COOKIES-EXPIRED.txt (timestamp: 2026-12-17T09:00:00: refused)
    stale ['--check-session', '--json'] 3 {"session": "expired", "marker": "...\\omp\\watch-later\\COOKIES-EXPIRED.txt", "timestamp": "2026-12-17T09:00:00: refused"}

The gate fixture uses `tempfile.TemporaryDirectory()` as `LOCALAPPDATA`, so no real credential state or marker is read.
