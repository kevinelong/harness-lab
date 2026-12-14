# A second copy of the engine in a registered tree is named, not trusted

Task: `the-fleet-names-a-second-engine-copy-it-does-not-run`
Measured: 2026-12-14

## What changed

- `tools/check-engine-copies.ps1` scans each registered project tree for `run-plan.ps1`, `plan-status.ps1` and
  `plan-dispatch.ps1`. It prints `runner: <registered runner>`, one `copy: <project> <file>` line for every engine file
  outside the registered runner's own directory, and `none: no extra engine copy` when there are none. Exit 0 when
  clean, 1 when a copy exists. It deletes nothing.
- `tools/test-engine-copies.ps1` builds throwaway fixture registries and asserts the three states plus the live
  registry, and checks the fixture files are still present after the check.

## Measurement

`powershell -NoProfile -File tools/test-engine-copies.ps1` -> exit 0:

```
checks: 21; failed: 0
```

It passed in 2.97 s. The fixtures proved: a project carrying copies in `scripts/` is named per file with its project
and exits 1; a project carrying only the registered runner's directory (all three engine files beside the runner)
reports `none: no extra engine copy` and exits 0; the fixture files remained on disk after both runs.

Live registry (`powershell -NoProfile -File tools/check-engine-copies.ps1`) -> exit 1 in 1.27 s:

```
runner: C:\Users\kevin\plan-loop\scripts\run-plan.ps1
copy: iimage C:\Users\kevin\iimage\scripts\plan-dispatch.ps1
copy: iimage C:\Users\kevin\iimage\scripts\plan-status.ps1
copy: iimage C:\Users\kevin\iimage\scripts\run-plan.ps1
```

## Limits

Removing iimage's copies is a person's decision (iimage's README documents the scripts as part of iimage), so this
change only names them. The scan is bounded to four directory levels and skips dependency/build directories and
reparse points, which covers `scripts/` in every registered tree here.
