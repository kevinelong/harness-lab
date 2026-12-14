# the-fleet-forwards-its-per-round-minute-budget

Task: A round's minute budget reaches the driver instead of being dropped.
Date: 2026-12-14.

## Change

- `tools/fleet-round.ps1` declares `[int]$Minutes = 60` and appends `-Minutes $Minutes` to the
  `rounds.ps1` invocation (line 306). Before this, `overnight.ps1 -Minutes 45` passed `-Minutes 45`
  to `fleet-round.ps1`, which had no such parameter and built the rounds command without it, so
  `rounds.ps1` fell back to its own 60-minute default (lumen row `0009-library` logged
  "the loop's -Minutes is 60").
- `tools/test-fleet-round.ps1` adds cases 6 and 7: a real launch of `fleet-round.ps1` against a
  stand-in `rounds.ps1` (recording its bound parameters) and a launch of `overnight.ps1` against a
  stand-in `fleet-round.ps1`.

## Proof

Command run after the last edit:

```
powershell -NoProfile -File tools/test-fleet-round.ps1
```

Result: exit 0, 16 checks, 0 failed. The new checks:

```
fleet-round-test: ok fleet-round -Minutes 45 launches rounds
fleet-round-test: ok fleet-round forwards -Minutes 45 to rounds
fleet-round-test: ok fleet-round without -Minutes launches rounds
fleet-round-test: ok fleet-round defaults -Minutes to 60 for rounds
fleet-round-test: ok overnight -Minutes 45 reaches fleet-round
fleet-round-test: ok overnight forwards -Minutes 45
```

Notes on the fixture:

- The launch cases run `fleet-round.ps1 -Only harness-lab` with `-MinFreeGiB 0 -MinCommitGiB 0`,
  `-Here` under `%TEMP%`, a stand-in `plan-status.ps1` (`pending 1` / `next: m2-aim-missiles`), a
  stand-in `gh.cmd` returning `[]`, and a stand-in `rounds.ps1` that writes its bound
  `Minutes`/`Only`/`Max`/`MaxPending` to JSON. The stand-in `rounds.ps1` proves the argument crosses
  the process boundary in both directions: `-Minutes 45` arrives as 45, and no `-Minutes` arrives
  as 60.
- The overnight case runs `tools/overnight.ps1` in-process with `Get-CimInstance` stubbed to throw,
  because a live overnight loop (pid 39236 at the time of the run) otherwise makes the script's
  singleton guard refuse the launch. The test checks the `-Minutes` forwarding, which is unchanged
  by the guard.
- The memory/model gates are not stubbed; the run relied on the machine's measured state
  (free 32.7 GiB, commit headroom 29.86 GiB, `ollama ps` empty, no resident loader).
