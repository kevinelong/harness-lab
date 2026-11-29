# Brief - preflight decides per row before a worker pays for it

**Goal:** `scripts/run-plan.ps1 -Preflight` scans the queue and decides, per row, one of four things - and the scan keeps
moving. `scripts/gate-preflight.ps1` passes.

## The gate is the acceptance, and it fails today 6 of 7

Run it first and read it: `powershell -NoProfile -File scripts/gate-preflight.ps1`. Its fixture queue holds four rows:

| row | expected decision |
|---|---|
| `needs-gpu` (`requires: ["gpu"]`, the probe says no) | **deferred** by name, scan continues |
| `broken-fixture` (acceptance names a gate that does not exist) | **unclassified**, reason recorded, back to its author |
| `reproduces` (its gate fails with the intended bug) | **released** - decided only, under `-DryRun` |
| `already-green` (its gate exits 0) | **refused**: nothing to fix, or the gate is wrong |

And one more check that exists because of a measured surprise: **`-Preflight` must be a real parameter.** Unknown switches
are swallowed by `[Parameter(ValueFromRemainingArguments)]$TestRest` and folded into `-Test`, which is why the gate could
not tell "not supported" from "wrong decision" on its first run.

## What to build

1. **A `-Preflight` switch** (works with `-DryRun`; without it the loop refuses to run preflight and dispatch in one go).
2. **Row fields**: `requires` (array of capability names) and nothing else new. Deferral is a *preflight outcome*, not a
   fifth ledger status.
3. **A capability probe** `Test-Capability($name)` that reads `IIMAGE_CAP_<NAME>` (`1`/`0`) first and only otherwise looks
   at the machine. The gate injects `IIMAGE_CAP_GPU=0`, so it must not depend on this machine's hardware.
4. **Acceptance execution**: a row's `acceptance` is prose that names a command (every row in this repository names
   `powershell -NoProfile -File scripts/gate-*.ps1` or a test). Extract the FIRST such command and run it in a throwaway
   worktree at the base commit. Record: command, exit code, the first `FAIL`/`CHECK FAILED` line, and the log path.
   - command not found -> **unclassified** ("the command could not be found")
   - exit 0 -> **refused** ("nothing to fix, or the gate is wrong")
   - exit non-zero -> **released**, and the first failing line is the evidence
   - a row whose `requires` is unmet -> **deferred**, before any worktree is cut.
5. **Announcements** (one line each, no silence): `preflight: <id> deferred - needs gpu`, `preflight: <id> unclassified -
   <reason>`, `preflight: <id> released - <first failing line>`, `preflight: <id> refused - <reason>`.
6. **Nothing claimed** for deferred, unclassified or refused rows. Under `-DryRun`, the released row is decided and not
   dispatched.

## Constraints

- `scripts/run-plan.ps1` only (it is free; the lifecycle-suite worker has not started).
- Do not edit `scripts/gate-*.ps1` - `gate-preflight.ps1` is the acceptance.
- `powershell -NoProfile -File scripts/gates.ps1` must stay green apart from the awaiting gate.
- PowerShell 5.1. Watch the two traps this file already has: `$ErrorActionPreference = 'Stop'` turns a child's stderr into
  a terminating error (see `Rebuild-ReleaseBinary`), and `Invoke-GitQuiet` folds stderr into its output unless told not to.

## Acceptance

```
powershell -NoProfile -File scripts/gate-preflight.ps1   # exit 0, 7 checks
powershell -NoProfile -File scripts/gates.ps1            # unchanged greens
```

**Branch:** `agent/preflight` **Tree:** `C:/Users/kevin/iimage-worktrees/wt-preflight`
