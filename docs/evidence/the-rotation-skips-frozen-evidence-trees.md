# Evidence - the-rotation-skips-frozen-evidence-trees (2026-12-19)

## Change

`tools/fleet-round.ps1` reads `noRounds` from `devloop.json` and, before choosing a rotation candidate, skips any
project whose path starts with a prefix (trimmed, `OrdinalIgnoreCase`, the same rule as `rounds.ps1`'s `Test-Frozen`)
with the Note line `skip project <name>: frozen evidence tree under devloop noRounds - the rotation looks at the next
project`. When only frozen projects remain in the rotation it answers `skip=true` with no `rotation:` line. The `-Only`
branch applies the same rule.

`tools/overnight.ps1` reads the same `noRounds` prefixes and removes matching projects from its scope before ranking by
pending count, noting `skip project <name>: frozen evidence tree under devloop noRounds - not in the overnight
ranking`, so it never calls `fleet-round.ps1 -Only` for a frozen project.

`tools/test-fleet-round-frozen.ps1` now runs the overnight check in-process with the `Get-CimInstance` singleton probe
stubbed (same shape as check 7 in `tools/test-fleet-round.ps1`), so a live overnight loop on the machine does not refuse
the fixture. `docs/MANAGER-CYCLE.md` and `docs/LOOP-MANAGEMENT.md` document the selection rule.

## Acceptance, run 2026-12-19

```
> powershell -NoProfile -File tools/test-fleet-round-frozen.ps1
fleet-round-frozen-test: ok rotation skips the frozen project and picks the live one
fleet-round-frozen-test: ok decision names the frozen project as skipped
fleet-round-frozen-test: ok a registry whose only pending project is frozen takes no row
fleet-round-frozen-test: ok overnight skips the frozen project even when it has the longest queue
fleet-round-frozen-test: ok existing tools/test-fleet-round.ps1 still exits 0
fleet-round-frozen-test: 5 check(s), 0 failed
exit=0

> powershell -NoProfile -File tools/test-fleet-round.ps1
checks: 19; failed: 0
test-fleet-round: PASS
exit=0
```

At base (before the change) the frozen test exited 1 with 4 of 5 checks failing; the rotation picked the frozen
project and overnight called the stub fleet-round with `-Only frozen` (see
`docs/MANAGER-CYCLE-2026-12-19.md`, 06:59 and 07:29).

Related checks after the last edit:

```
python tools/check-docs.py --root .          -> check-docs: ok, exit 0
python tools/check-claims.py --root .        -> check-claims: 27 marked claim(s), ok, exit 0
powershell -NoProfile -File tools/test-overnight-stall.ps1 -> 12 checks, 0 failed, exit 0
powershell -NoProfile -File tools/test-overnight-task.ps1  -> all passed, exit 0
```
