# harness-lab preflight, 2026-12-14 01:08

`run-plan.ps1 -Preflight -DryRun` decided every pending row without claiming one. **15 released, 10 refused, 14 unclassified** (39 of 37 pending lines counted twice in two cases).

The overnight loop ran two harness-lab rounds, each claimed `the-resident-size-is-read-from-the-loader`, ran a session, then released the claim: the row's acceptance is a sentence and the driver measured nothing. The stall rule then took harness-lab out of the night's scope - but the queue is not empty of runnable work, it is full of rows whose *acceptance* is the defect.

## released - acceptance fails at the base commit (a worker has something to fix)

| row | what happened |
|---|---|
| `a-failed-round-does-not-delete-declared-files` | |
| `a-resumed-comparison-skips-a-cell-it-measured` | |
| `a-task-is-a-seeded-defect-not-a-validator` | |
| `every-score-in-the-comparison-carries-an-interval` | |
| `market-sweep-2026-12-06` | |
| `our-endpoint-cannot-drive-claude-code` | |
| `the-claims-gate-runs-in-the-repo-judge` | |
| `the-claude-arm-proves-it-reaches-the-model-before-it-is-scored` | |
| `the-comments-feed-the-sweep` | |
| `the-comparison-records-each-attempt-and-refuses-an-oversized-prompt` | |
| `the-control-can-pass-a-task-with-a-second-response` | |
| `the-harnesses-are-compared-on-our-tasks` | |
| `the-harvest-readme-names-the-comments-page` | |
| `the-resident-size-is-read-from-the-loader` | |
| `the-unblock-is-reachable-from-the-desk-cli` | |

## refused - acceptance already exits 0 at base (nothing to fix, or the gate is wrong)

| row | what happened |
|---|---|
| `a-cut-session-records-the-state-it-reasoned-about` | |
| `a-pack-declares-the-engine-it-needs` | |
| `an-unblock-is-refused-while-its-block-holds` | |
| `the-06c-and-06d-reports-carry-their-correction` | |
| `the-comment-record-contains-an-outlier` | |
| `the-determinism-gate-runs-first` | |
| `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` | |
| `the-loop-transformer-costs-latency` | |
| `the-manager-steers-in-typed-verbs` | |
| `token-saving-fine-tunes-report-two-numbers` | |

## unclassified - no runnable command, or the named script is not at base

| row | what happened |
|---|---|
| `a-published-comparison-carries-its-corrections` | |
| `a-ranking-compares-the-tasks-both-arms-scored` | |
| `a-round-that-landed-nothing-is-not-reported-as-a-success` | |
| `a-stopped-round-names-the-work-it-left` | |
| `an-arm-runs-at-the-context-the-run-serves` | |
| `the-comparison-carries-a-plain-arm` | |
| `the-comparison-reports-time-and-tokens-per-solved-task` | |
| `the-fleet-forwards-its-per-round-minute-budget` | |
| `the-fleet-names-a-second-engine-copy-it-does-not-run` | |
| `the-fleet-probes-a-rounds-pid-not-its-written-alive` | |
| `the-fleet-sees-a-row-its-view-hides` | |
| `the-manager-counts-a-pull-request-nobody-labelled` | |
| `the-overnight-loop-uses-the-hand-pinned-project` | |
| `the-tick-does-not-take-a-row-a-pull-request-holds` | |

## What each class needs from a person

- **released**: run the row as it stands; its acceptance really does fail at base. Several are released for the wrong reason though - the extractor pulled a partial command (`--harnesses` with no value, `manager.py --row` with a placeholder), so the failure is a usage error, not the defect. Those need the acceptance written as a complete command line.
- **unclassified**: the acceptance names `tools/test-rounds-views.ps1`, `tools/test-manager-loop.ps1`, `tools/test-fleet-alive.ps1`, `tools/test-rounds.ps1` and others that are not at base. Either the row creates its script (and the acceptance should say so) or the script was never written and the row is aspirational.
- **refused**: the check passes today, so the row cannot distinguish fixed from unfixed. `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` is the clearest: its acceptance runs `check-project-drivable.ps1`, which exits 0 even while printing the vacuous verdict the row exists to fix. That row's acceptance must assert the verdict, not the exit code.

Logs: each row's preflight output is in `logs/preflight-20261214-<stamp>-<row>.log`.
