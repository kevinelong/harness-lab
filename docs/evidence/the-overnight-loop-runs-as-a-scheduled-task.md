# The overnight loop runs as a scheduled task

Row: `the-overnight-loop-runs-as-a-scheduled-task` — 2026-12-14.

## Change

- `tools/schedule.ps1`:
  - `-PrintXml <name>` prints one task's registration XML without calling `schtasks` or registering anything.
  - Added task `omp-overnight-loop`: daily CalendarTrigger at 23:00, `tools\overnight.ps1 -Until 07:00`,
    `InteractiveToken` principal, `MultipleInstancesPolicy IgnoreNew`, `ExecutionTimeLimit PT10H` (covers a night,
    >= 8 hours).
  - `-Status` iterates all four tasks including `omp-overnight-loop` and prints `omp-overnight-loop: not installed`
    when absent.
- `tools/test-overnight-task.ps1`: asserts the XML, the shared principal/policy, the >= 8h limit, and the
  `-Status` missing-task line, using `-PrintXml` and a stand-in `schtasks.cmd` (never registers a real task).

## Measured

Command:

    powershell -NoProfile -File tools/test-overnight-task.ps1

Result: exit 0, 25 PASS lines, no FAIL:

    overnight-task-test: PASS - PrintXml exits 0
    overnight-task-test: PASS - PrintXml emits parseable XML
    overnight-task-test: PASS - PrintXml calls no scheduled task
    overnight-task-test: PASS - overnight task command is powershell
    overnight-task-test: PASS - overnight task runs tools\overnight.ps1
    overnight-task-test: PASS - overnight task passes -Until 07:00
    overnight-task-test: PASS - omp-overnight-loop is InteractiveToken
    overnight-task-test: PASS - omp-overnight-loop ignores a new instance
    overnight-task-test: PASS - PrintXml for omp-manager-cycle exits 0
    overnight-task-test: PASS - omp-manager-cycle XML parses
    overnight-task-test: PASS - LogonType matches omp-manager-cycle
    overnight-task-test: PASS - MultipleInstancesPolicy matches omp-manager-cycle
    overnight-task-test: PASS - PrintXml for omp-fleet-round exits 0
    overnight-task-test: PASS - omp-fleet-round XML parses
    overnight-task-test: PASS - LogonType matches omp-fleet-round
    overnight-task-test: PASS - MultipleInstancesPolicy matches omp-fleet-round
    overnight-task-test: PASS - ExecutionTimeLimit is an ISO 8601 duration
    overnight-task-test: PASS - ExecutionTimeLimit covers at least 8 hours
    overnight-task-test: PASS - -Status exits 0 against an absent task set
    overnight-task-test: PASS - -Status reports omp-overnight-loop missing
    overnight-task-test: PASS - -Status expects omp-manager-cycle
    overnight-task-test: PASS - -Status expects omp-fleet-round
    overnight-task-test: PASS - -Status expects omp-overnight-loop
    overnight-task-test: PASS - -Status queried omp-overnight-loop
    overnight-task-test: PASS - no scheduled task was created or deleted
    overnight-task-test: all passed

Emitted XML (`powershell -NoProfile -File tools/schedule.ps1 -PrintXml omp-overnight-loop`):
`ExecutionTimeLimit` is `PT10H`, `LogonType` is `InteractiveToken`, `MultipleInstancesPolicy` is `IgnoreNew`,
`StartBoundary` is `2026-12-14T23:00:00` daily, and the action arguments are
`-NoProfile -ExecutionPolicy Bypass -File "...\tools\overnight.ps1" -Until 07:00`.

The test's stand-in `schtasks.cmd` recorded only `/Query` calls and never `/Create` or `/Delete`; no real
scheduled task was registered or removed.
