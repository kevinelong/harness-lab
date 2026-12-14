# A fleet tick does not spend a round on a row an open pull request already holds (2026-12-14)

Row `the-tick-does-not-take-a-row-a-pull-request-holds`. Branch `plan/the-tick-does-not-take-a-row-a-pull-request-holds`.

Measured 2026-12-13, four times: first-circle's `m2-aim-missiles` was claimed and refused at 11:28, 12:28, 13:59 and
15:58 (`logs/fleet-round.log` lines 38, 112, 427, 662), each round spending 8-9 of its 45 minutes to end at
`union refused: m2-aim-missiles - git failed the merge and no path conflicts` while first-circle PR #1 held the same
work green.

## What changed

- `tools/fleet-round.ps1` now reads the selected project's `next: <id>` line from `plan-status.ps1` and compares it
  against the open pull requests' `headRefName`s from `gh pr list --repo <slug> --state open --json number,headRefName`
  (the repository slug comes from `git remote get-url origin`).
  - A row named `plan/<id>`, where `<id>` is the `next:` row, makes the tick answer `skip=true` with the line
    `review: <id> awaits pull request #<n>`; in rotation it logs the skip and moves on to the next candidate project,
    and no round is launched. A directly selected project (`-Only` or a pin) is skipped the same way.
  - A different next row or an empty open-PR list answers `skip=false` and the tick runs as before.
  - An unread list (gh missing, gh exit non-zero, an unparseable answer, no GitHub origin) answers `skip=false`, logs
    `prs: unread - <project> open pull requests could not be read (<reason>); running the round as before`, and never
    skips: a network failure cannot silently freeze a queue.
  - The new `-DecisionOnly` switch prints the decision (`skip=true` or `skip=false`, the review line, or the unread
    line) without measuring the gates, writing state/lock/log files, or launching a round.
- `tools/test-fleet-round.ps1` builds a throwaway fixture (registry, git repository with a GitHub origin, stub
  `plan-status.ps1`, stand-in `gh.cmd` response, and a `rounds.ps1` stand-in that leaves a marker if called) and runs
  five cases through `tools/fleet-round.ps1 -DecisionOnly`.

## The run

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-fleet-round.ps1
fleet-round-test: ok held row answers skip=true
fleet-round-test: ok held row names the review line
fleet-round-test: ok held row launches no round
fleet-round-test: ok other next row answers skip=false
fleet-round-test: ok empty PR list answers skip=false
fleet-round-test: ok missing gh answers skip=false
fleet-round-test: ok missing gh says the list was unread
fleet-round-test: ok non-zero gh answers skip=false
fleet-round-test: ok non-zero gh says the list was unread
fleet-round-test: ok no round was launched in any case
checks: 10; failed: 0
test-fleet-round: PASS - an open PR holds its row with the review line and no round; another row or an empty list runs; unread lists run and say unread
EXIT=0
```

Run at 2026-12-14, Windows PowerShell 5.1, in 6.21 s.

The normal path was also exercised with `-CheckOnly` against the same fixture shape (open PR
`headRefName: plan/m2-aim-missiles`, `next: m2-aim-missiles`):

```
start: free=31.64 GiB commit_headroom=30.92 GiB models=[] round_pid=[none]
skip=true: review: m2-aim-missiles awaits pull request #1 - no round is launched
EXIT: 0
```

## Limitation

The check compares the single row `plan-status` names on its `next:` line. It does not predict which later row the
rotation would offer if the current next row's pull-request branch is also on the trunk or already merged; when the
PR is merged and the row is recorded done, `next:` moves on by itself.
