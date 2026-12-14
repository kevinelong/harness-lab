# The drivability check reads a gate it cannot parse, or says it could not

Task: `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i`
Date: 2026-12-14
File changed: `tools/check-project-drivable.ps1`

## What was wrong (reproduced before the fix)

Two independent ways the exit code from the main checkout and the throwaway tree was lost:

1. `powershell.exe -NoProfile -Command "& { <command> }"` exits `0` even when the nested command exits non-zero.
   Measured in bash:

   ```
   $ powershell.exe -NoProfile -Command "& { powershell.exe -NoProfile -Command 'exit 3' }"; echo $?
   0
   $ powershell.exe -NoProfile -Command "& { powershell.exe -NoProfile -Command 'exit 3' }; exit \$LASTEXITCODE"; echo $?
   3
   ```

2. `Start-Process -PassThru -RedirectStandardOutput` under PowerShell 5.1 leaves `$proc.ExitCode` empty even
   after `WaitForExit()` (and `Refresh()`). Measured:

   ```
   exited=True code=
   ```

So every gate ran through a wrapper that discarded its exit code, and the Process object could not supply it.
Lumen's `scripts/gates.ps1` prints `gates: all passed` with no `ok=`/`fail=` counts, leaving `ok=0 fail=0 skip=0`,
and the verdict fell through to `yes` on `exit unread ok=0 fail=0 skip=0` for both columns.

## What changed

- The wrapper now records the gate's own exit code to a marker file next to the captured output and exits with it:
  `& { <command> }; $ok = $?; $ec = $LASTEXITCODE; ... Set-Content <codefile> $ec; exit $ec`.
  The marker is read after the process ends; `$proc.ExitCode` is only a fallback. Missing/unparseable marker is
  `unread`, never `0`. Timeout stays `timeout`.
- The verdict now names and rejects:
  - timeout in the task tree -> `NO`;
  - unread exit code in main or task tree -> `NO`;
  - tree exit code non-zero or failed count > 0 -> `NO` (regardless of whether the output was parseable);
  - existing skipped-without-passed rule unchanged.
- When a gate prints no pass/fail counts (lumen's shape), the row says the verdict rests on the read exit code:
  `gate printed no pass/fail counts; exit 0 read in the task tree and 0 in main`.

## Measurements after the fix

### Acceptance: lumen, main checkout and throwaway tree

```
$ powershell.exe -NoProfile -File tools/check-project-drivable.ps1 -Only lumen; echo checker_exit=$?

project drivable main                      tree                      why
------- -------- ----                      ----                      ---
lumen   yes      exit 0 ok=0 fail=0 skip=0 exit 0 ok=0 fail=0 skip=0 gate printed no pass/fail counts; exit 0 read in the task tree and 0 in main

drivable: 0 of 1 projects cannot run their gate in a task tree
checker_exit=0
real 1m49.879s
```

Both columns now print an exit code read from the gate (0/0), not `unread`.

### Non-zero gate in the tree is named NOT drivable

Throwaway fixture git repo with a bare origin, branch `main`. Its gate exits 0 when an untracked marker exists
(present only in the main checkout) and exits 2 with `gates: 1 failed` in the throwaway worktree:

```
$ powershell.exe -NoProfile -File tools/check-project-drivable.ps1 -Only fixture-fail -Registry $BASE/registry.json; echo checker_exit=$?

project      drivable main                      tree                      why
-------      -------- ----                      ----                      ---
fixture-fail NO       exit 0 ok=0 fail=0 skip=0 exit 2 ok=0 fail=1 skip=0 gate exit 2 in the task tree against 0 in main; 0 skipped

drivable: 1 of 1 projects cannot run their gate in a task tree
checker_exit=1
```

### Non-zero exit code with unparseable output is still NOT drivable

Same fixture shape, gate prints `everything looks great` (no pass/fail counts) and exits 3 in the tree:

```
$ powershell.exe -NoProfile -File tools/check-project-drivable.ps1 -Only fixture-exit-only -Registry $BASE/registry2.json; echo checker_exit=$?

project           drivable main                      tree                      why
-------           -------- ----                      ----                      ---
fixture-exit-only NO       exit 0 ok=0 fail=0 skip=0 exit 3 ok=0 fail=0 skip=0 gate exit 3 in the task tree against 0 in main; 0 skipped

drivable: 1 of 1 projects cannot run their gate in a task tree
checker_exit=1
```

Both throwaway worktrees were removed by the script; `git worktree list` in the fixture main checkout showed only
the main worktree afterwards.
