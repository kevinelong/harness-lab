# A second fleet-round tick names the live holder instead of dying with a sharing violation (2026-12-14)

Row `the-second-tick-refuses-by-name-while-a-round-is-live`. Branch
`plan/the-second-tick-refuses-by-name-while-a-round-is-live`.

## What changed

- `tools/fleet-round.ps1`: the lock holder now opens `logs/fleet-round.lock` with `FileShare.Read`, so a second
  tick can read the pid while the holder lives. On a failed `CreateNew`, `Get-LockHolderPid` first reads the pid
  from the lock file; when the file cannot be opened at all (a holder using `FileShare.None`, the pre-fix
  protocol), it asks the Windows Restart Manager (`rstrtmgr.dll` `RmRegisterResources`/`RmGetList`) which process
  has the file open, parsing the `RM_PROCESS_INFO` pid at offset 0 (record size 668 bytes) and probing it with
  `Get-Process`. A live holder is printed as
  `fleet-round: another runner holds fleet-round.lock (pid N) - this launch does nothing` and the launch exits 0
  before any `Note`, so nothing is appended to `logs/fleet-round.log`. A dead or unparseable pid is removed and
  the next loop attempt takes the lock over with `CreateNew` and writes its own pid. If no lock handle can be
  acquired after two attempts the launch still refuses with exit 0 instead of falling through to the log.
- `tools/test-fleet-round-lock.ps1`: temp fixture under `%TEMP%` passed as `-Here`, with
  `logs/fleet-round.log` holding a sentinel line. Case 1 starts a helper process that opens
  `logs/fleet-round.lock` with `FileShare.None` and writes its own pid inside, then runs
  `tools/fleet-round.ps1 -Here <fixture> -CheckOnly`: asserts exit 0, the "another runner holds
  fleet-round.lock" line, the holder pid, and an unchanged log. Case 2 kills the helper, writes a dead pid into
  the lock, runs the same command capturing the child process pid: asserts exit 0, no refusal, the lock rewritten
  with the child's pid, and a log append showing the launch proceeded. Registers no scheduled task.

## The run

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-fleet-round-lock.ps1
fleet-round-lock-test: ok live holder: second launch exits 0
fleet-round-lock-test: ok live holder: output says another runner holds fleet-round.lock
fleet-round-lock-test: ok live holder: output names the holder pid
fleet-round-lock-test: ok live holder: nothing appended to fleet-round.log
fleet-round-lock-test: ok stale lock: second launch exits 0
fleet-round-lock-test: ok stale lock: second launch does not refuse
fleet-round-lock-test: ok stale lock: lock rewritten with the second launch pid
fleet-round-lock-test: ok stale lock: launch proceeds and appends to fleet-round.log
checks: 8; failed: 0
exit=0
```

The existing caller test also passes unchanged:

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-fleet-round.ps1
checks: 16; failed: 0
exit=0
```

Run at 2026-12-14 on Windows PowerShell 5.1; no round launched and no scheduled task touched.

## Limitation

The pid inside the lock is trusted only as far as "a process with this pid is running": a reused pid reads as a
live holder. The Restart Manager fallback is used only when the lock file cannot be opened for reading; direct
reading handles the `FileShare.Read` protocol used by fixed runners.
