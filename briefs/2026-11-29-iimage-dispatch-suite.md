# Brief - the repository's own lifecycle suite is red; make it green without weakening it

**Goal:** `scripts/test-plan-dispatch.ps1` exits 0, and `scripts/gate-dispatch-suite.ps1` (which runs it) exits 0 too.

## What is known (measured, do not re-derive)

The suite is 291 checks over the loop's whole lifecycle: claim, the dirty-tree refusal, merge, done-recording, the
version refusal, the release hook, process reaping. It is **not** a gate itself, which is how it stayed red while every
sweep was green.

- **2026-11-28, HEAD:** 13 of 291 fail. At `9fcd795` (11-26): 13 of 278. Bisected on scratch worktrees, identical
  before and after the worktree-policy merge - so it predates that work and is not a regression it caused.
- **The gate's own run (23 s instead of ~70 s):** **10** fail, and the names are different:
  `the small task finished`, `the release hook reaped the leftover under the work root before building`,
  `the process the driver reaped is gone`, `the release build then succeeded, and names the version the merge shipped`,
  `and it reported the processes it held outside the work root, and reaped exactly one`.
- **A suite whose red set moves with the environment is telling you its fixtures leak state between checks.** That is
  the real defect to find: a fixture writing into the real work root, a real lock, a real process, or a real log the
  next check reads.

## Order of work

1. **Make the red set stable first.** Run the suite three times in a row on an untouched tree and record the failing
   check names each time. If they differ, find what leaks between runs (processes, locks under the work root, a temp
   directory shared across checks, git identity or line endings) and fix that before touching an expectation.
2. **Then make it green.** A check that encodes behaviour which changed on purpose may be updated - cite the commit that
   changed it and say what replaced it. **Never delete or weaken a check to make it pass**; if you believe a check is
   wrong, say so in your report with the measurement, and leave it failing rather than silent.

## Constraints

- Files: `scripts/run-plan.ps1` and `scripts/test-plan-dispatch.ps1` (both yours; nobody else is editing them).
- Do not edit `scripts/gate-*.ps1`. `gate-dispatch-suite.ps1` is the acceptance and stays as it is.
- `powershell -NoProfile -File scripts/gates.ps1` must stay green (14 gates; app-driven ones skip themselves).
- Windows PowerShell 5.1. Note the lesson this suite's own sibling taught an hour ago: **git writes warnings to stderr**,
  and code that folds stderr into its output parses those warnings as data. Check every git call you touch for that.

## Acceptance

```
powershell -NoProfile -File scripts/test-plan-dispatch.ps1   # exit 0
powershell -NoProfile -File scripts/gate-dispatch-suite.ps1  # exit 0
powershell -NoProfile -File scripts/gates.ps1                # 14 of 14 (gate-dispatch-suite leaves the awaiting list)
```

Report the three runs' failing sets (before), and what leaked between them.

**Branch:** `agent/dispatch-suite` **Tree:** `C:/Users/kevin/iimage-worktrees/wt-dispatch`
