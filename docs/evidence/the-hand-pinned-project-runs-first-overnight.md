# Evidence: the-hand-pinned-project-runs-first-overnight

## Change

`tools/overnight.ps1` now reads `logs/fleet-round-next.txt` (the pin file `tools/fleet-round.ps1` already
honours) at the top of each loop iteration. When the named project is in scope and has pending rows, it is
picked ahead of the longest queue, the log records `pinned: <name>`, and the pin file is deleted once the
round launches without a `skip:` (gated) line. A gated skip leaves the pin in place so the next launch retries
the same project.

## Verification (2026-12-14)

`powershell -NoProfile -File tools/gate-overnight-pin.ps1` (exit 0, 6/6 checks):

```
overnight-gate: ok pinned project A runs ahead of longer queue B
overnight-gate: ok pin is deleted once the round starts
overnight-gate: ok the log names the pinned project
overnight-gate: ok with no pin the longer queue B is picked
overnight-gate: ok gated skip tries the pinned project
overnight-gate: ok gated skip leaves the pin in place
checks: 6; failed: 0
```

Related unchanged behaviour:

- `tools/test-overnight-stall.ps1`: checks: 12; failed: 0
- `tools/test-overnight-task.ps1`: all passed
