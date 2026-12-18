# Evidence: the-manager-memo-reconsiders-changed-pr-heads-and-blocked-rows

Date: 2026-12-18

## What changed

- `tools/manager.py`: added `memo_signature(held, review, blocked, nightly, empty=None)`. Each
  entry is keyed by identity, not count: `repo#number@head` for held/review PRs,
  `repo:row` for blocked rows, `repo:gate@revision` for nightly failures, plus the sorted
  empty-queue names. Added the `op: signature` bridge to `memo_cli`, which accepts the measured
  lists plus `nightly_logs` (paths read and triaged with `nightly_triage`) and returns the
  signature and nightly count. Extended `--selftest` with the identity cases.
- `tools/manager-loop.ps1`: `gh pr list` now requests `headRefOid`; `Get-Fleet` parses the
  ledger's `blocked: <row> - ...` lines into `blocked_rows`; the loop calls `manager.py` with
  `op: signature` and uses the returned string for the skip/record memo instead of the
  count-only `held=[numbers] review=[numbers] blocked=[name:count] empty=[names]` string.
  Nightly failures from each visible repository's `logs/nightly.log` are part of the signature
  and of the "nothing to manage" test.
- `docs/MANAGER-CYCLE.md`: documented `memo_signature`, the `op: signature` call, the nightly
  inputs, and the new nothing-to-manage condition.
- `tools/gate-manager-memo-identity.py` (pre-existing gate) passes unchanged.

## Checks run

```
python tools/gate-manager-memo-identity.py
manager memo identity gate: passed
exit 0
```

```
python tools/manager.py --selftest
PASS identical memo state keeps the same signature msig='held=[lumen#14@aaa111] review=[fc#9@bbb222] blocked=[iimage:row-a] nightly=[iimage:gate-bump-subject@abc123] empty=[]'
PASS the memo signature changes for a new PR number, a changed head, a reused number in another repo, a different blocked row and a new nightly failure ...
exit 0
```

Edge cases run after the last edit:

- `op: signature` bridge with `nightly_logs` pointing at `C:/Users/kevin/iimage/logs/nightly.log`
  returned 12 folded nightly entries and the signature string above; a missing log path is
  skipped without error.
- `manager-loop.ps1 -DryRun` with a two-repo registry (iimage, lumen): summary
  `held=0 review=1 blocked_repos=1 empty_queues=1 nightly_failures=12 unreadable=0`, and the
  blocked row id parsed from `plan-status.ps1` was
  `convert-finalization-pause-is-diagnosed-and-hidden-work-shows-progress`. `gh pr list` for
  iimage returned `headRefOid: 4fada60f5a7236969223b85c717801a1753ae12a` for PR 35.
- Seeding `logs/manager-last.json` with the exact signature produced by that state made the
  next `-DryRun` log `same state as 2026-12-18 07:20:00` and spend no session. Seeding the same
  memo with the PR head replaced by `deadbeef` made the next `-DryRun` report `session starting`
  (not skipped).

## Not done, and why

- `tools/nightly.ps1` still writes `revision: unknown` into nightly logs (not in this row's
  declared files); the signatures still change for a new nightly gate or failure, and will pick
  up revisions once the log carries them.
