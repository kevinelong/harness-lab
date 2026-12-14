# Questions for Kevin, raised by manager cycles 2026-12-14

Each line is a decision the loop may not make. The cycle continued with the conservative choice in every case.

## Q1 - first-circle PR #1 (`plan/m2-aim-missiles`): merge, or split the version out first?

Body says `Gate result: exit 0` and `Acceptance result: exit 0`, which is normally a reviewer's merge. It was left held
because it carries three disqualifiers at once:

- **release version**: the branch bumps `0.4.0 -> 0.5.0` on four surfaces (`Cargo.toml`, `Cargo.lock`, `version.py`,
  `README.md` `Version 0.5.0 — …`); the driver's rule is that the version is written on the trunk at integration;
- **red CI**: `gh api …/commits/4d78793/check-runs` answers `gates` = `failure` (twice) on the head commit, contradicting
  the body's `exit 0`;
- **`mergeable: CONFLICTING`** against `main`.

Three ways to answer: merge by hand with the version dropped from the branch; re-take the row so the driver lands it
without a version commit; or accept the four-surface bump as the release itself. Only the first is a reviewer's action;
the other two are Kevin's.

## Q2 - `plan-dispatch.ps1` reports an EDITED assertion as a DELETED one - engine, or a repo that has a ledger?

Measured on lumen `plan/0008-replaygain` (63e4221): verdict `3 test assertions were deleted` while the diff edits them for
the 14 -> 15 column cache format and adds four. `plan-dispatch.ps1` matches a removed line's trimmed text against added
lines exactly, so `old.split('\t').count()` -> `fields.len()` and `14 -> 16` read as removal. It is the same detector as
`422072a` (promoted-assert), one variant out.

The fix that is *not* acceptable is a fuzzy matcher: an edited assertion can hide a weakened one. The fix that is:
quote both forms and word the reason `edited`, with a case beside `weak-assert` in `test-plan-dispatch.ps1`
(~350 s suite). It needs either a dispatch from Kevin or a ledger in plan-loop so the row shape applies - plan-loop
carries none by design (`gates.ps1:131` `SKIP plan-state check - no ledger`, and registering the engine in
`devloop.json` puts the fleet's own tooling behind the fleet's rotation).

Meanwhile the branch at 63e4221 is green by the round's own recap (`gates.ps1` exit 0, 11.6 s) and is left in place. A
hand merge is the other valid recovery.

## Q3 - lumen `0008-replaygain` is recorded `running` with a dead driver

`logs/run-plan.pid` names pid 28252, which is not a live driver for lumen; the row is still `running` in
`logs/plan-state.db`. The brief's step 1 and 2 allow no manager write to a row's status, so it was left. Either a person
returns it to `pending` (after Q2, so the same block is not reproduced), or the next round's claim logic reclaims it -
worth knowing which you intend, because a stale `running` is invisible to `next:` and blocks nothing visibly.

## Q4 - lumen PRs #1 and #2 are awaiting a person but carry no `needs-human` label

Both are `blocked` in the ledger with `review: pull request awaits a merge`, both bump `0.63.0 -> 0.64.0`, and neither body
runs an acceptance (`not run (this row names no executable acceptance)`). The launcher's held sweep answered `held=1`
from labels, so two of the three awaiting pull requests in the fleet were invisible to this brief. Either the sweep reads
the ledger's `review:` lines as well as the label, or `run-plan.ps1` adds the label when it blocks on a PR. The first
costs a session per PR it finds; the second costs nothing. Not changed by a manager cycle: it decides how much the loop
pays to read.
