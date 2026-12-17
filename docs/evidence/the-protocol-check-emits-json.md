# Evidence: the-protocol-check-emits-json

Date: 2026-12-17

## Change

`tools/protocol-check.ps1` now takes a `-Json` switch. Each `Pass`/`Fail` call increments a check count that `Pass` and
`Fail` share; with `-Json` their human lines (and the `note` / detail lines) are suppressed and stdout is one JSON object:

    {"ok":<bool>,"checks":<int>,"failures":["..."]}

The exit code still says 0 only when `failures` is empty. Without `-Json` the prose output and exit code are unchanged.
`README.md` documents the switch. `tools/gate-protocol-json.ps1` was already committed with the row (6e467a7) and was
left as written.

## Measured

    $ powershell -NoProfile -File tools/gate-protocol-json.ps1
    gate: OK - protocol-check -Json emits ok/checks/failures for pass and fail fixtures
    gate-json exit=0

    $ powershell -NoProfile -File tools/gate-protocol-python.ps1
    gate: OK - protocol-check used the supplied python path and passed the fixture
    gate-python exit=0

Human output unchanged on an empty fixture:

    ok    no notes/ directory in this repo
    ok    no spec checker in this repo
    ok    no dashboard in this repo
    protocol: all checks passed
    human exit=0

A fixture with a hand-edited `dashboard.html` under `-Json`:

    {"ok":false,"checks":3,"failures":["dashboard.html has no generation stamp - regenerate it"]}
    json-fail exit=1

The passing fixture under `-Json` (exercised by the gate) exits 0 with `ok=true`, `checks=3`, `failures=[]`.
