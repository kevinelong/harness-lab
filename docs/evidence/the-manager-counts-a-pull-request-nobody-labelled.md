# The manager's own measurement counts an open plan pull request

Measured 2026-12-14 in worktree `the-manager-counts-a-pull-request-nobody-labelled`.

## Change

`tools/manager-loop.ps1`:

- `Get-HeldPrs` now asks `gh pr list` for `headRefName` alongside `number,title,labels`.
- An open PR is **held** only when it carries the `needs-human` label (unchanged).
- An open PR whose head branch matches `plan/*` and which is not held is counted as **review**. It is reported in the
  cycle summary as `review=N`, included in the cycle brief and in the memo signature, and it clears the `nothing to
  manage` skip so a cycle runs to read it. It grants no merge authority; the brief says to report it and not merge.
- A cycle with no held PR, no review PR, no blocked row and no dry queue still skips exactly as before.

`tools/test-manager-loop.ps1` builds a throwaway registry, stub `plan-status.ps1`, git repository with a GitHub origin
and a stand-in `gh.cmd` on PATH, then runs `tools/manager-loop.ps1 -DryRun`.

## Run

Command:

```powershell
powershell -NoProfile -File tools/test-manager-loop.ps1
```

Result (2026-12-14, exit 0):

```text
manager-loop-test: PASS - review PR counts as review=1
manager-loop-test: PASS - review PR does not skip the cycle
manager-loop-test: PASS - review case exits 0
manager-loop-test: PASS - no PR prints review=0
manager-loop-test: PASS - no PR with non-empty queue skips
manager-loop-test: PASS - empty PR case exits 0
manager-loop-test: PASS - held counts only needs-human PRs
manager-loop-test: PASS - held PR runs the cycle
manager-loop-test: PASS - held case exits 0
manager-loop-test: all passed
```

Cases covered:

| stand-in `gh` answer | expected measurement | expected decision |
|---|---|---|
| `[{"number":41,"labels":[],"headRefName":"plan/some-row"}]` | `held=0 review=1` | session starts, not "nothing to manage" |
| `[]` | `held=0 review=0` | "nothing to manage", no session |
| one `needs-human` plan PR (#42) and one unlabelled `feature/` PR (#43) | `held=1 review=0` | session starts |
