# A round is live only if its pid answers, and the fleet names the ones that do not (2026-12-14)

Row `the-fleet-probes-a-rounds-pid-not-its-written-alive`. Branch `plan/the-fleet-probes-a-rounds-pid-not-its-written-alive`.

Measured 2026-12-13, four times: iimage 23320 (12:14), first-circle 20100 (12:28), iimage 286068 (13:43) and
first-circle 42336 (13:59) all answered `Get-Process` with nothing while their `logs/plan-heartbeat.json` still read
`alive: true` with a frozen elapsed. The field is written by the round and probed by nothing, so a dead owner reads
as a live round and the fleet defers to it. This row adds the missing reader-side probe.

## What changed

- `tools/check-fleet-alive.ps1` reads `<Repo>\logs\plan-heartbeat.json`, ignores the written `alive` field, probes
  the recorded pid with `Get-Process`, and prints exactly one line:
  - `alive: <task> pid <n>` and exit 0 when the pid answers;
  - `stale: <task> pid <n>` and exit 1 when it does not (or the heartbeat cannot be parsed / names no pid);
  - `none: no round recorded` and exit 0 when the heartbeat file is absent.
- `tools/test-fleet-alive.ps1` builds a throwaway fixture in `%TEMP%` and runs the checker against three heartbeats:
  a dead pid with `alive: true`, the test's own living pid with `alive: false`, and no heartbeat file. The written
  field lies in both directions so a checker that trusted it would fail.

## The run

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-fleet-alive.ps1
ok: a dead pid exits 1
ok: a dead pid is named stale, ignoring alive:true
ok: a live pid exits 0
ok: a live pid is named alive, ignoring alive:false
ok: no heartbeat exits 0
ok: no heartbeat says none
checks: 6; failed: 0
exit=0
```

Run at 2026-12-14 09:22, Windows PowerShell 5.1, no model loaded, no session started. Wall time 2.67 s.

`python tools/check-docs.py --root .` exits 0 on this tree (183 markdown files, including this one).

## Limitation

The probe answers "is some process with this pid running", not "is it the round that wrote the heartbeat": a reused
pid would read as alive. The writer (`plan-loop`) still owns `logs/plan-heartbeat.json`; this repository only
supplies the reader-side check that the fleet's managers can call. Wiring the call into the manager cycle and
`tools/fleet-round.ps1` is outside this row's declared files.
