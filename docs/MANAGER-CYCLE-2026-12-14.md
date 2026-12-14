# Manager cycle, 2026-12-14 00:14 (1 of 1, budget 10 min)

Brief: `harness-lab/logs/manager-brief-20261214-001439.md`. Contract: `docs/MANAGER-CYCLE.md`.
The brief's fleet table was taken as given for the counts; both repositories that carry blocked rows were
read through the driver's own `plan-status.ps1` (which takes a **path**, not a project name).

## What was measured

| read | result |
|---|---|
| `gh pr list --repo kevinelong/first-circle --state open` | **#1 only**, `needs-human`, head `4d78793`, base `main` |
| PR #1 body | `Gate result: exit 0 - powershell -NoProfile -File scripts/gates.ps1`; `Acceptance result: exit 0 - powershell -NoProfile -File scripts/gate-m2.ps1`; `version: 0.4.0 -> 0.5.0 (feature)` |
| PR #1 `files` | `Cargo.lock`, `Cargo.toml`, `README.md`, `docs/evidence/m2-aim-missiles.md`, `notes/…-worker.txt`, `scripts/gate-m2.ps1`, `src/main.rs`, `version.py` - **eight files, four of them version surfaces** |
| PR #1 `gh api …/commits/4d78793/check-runs` | **`gates` conclusion `failure` (twice)** - GitHub's own gate run on the head commit is red while the body says exit 0 |
| PR #1 `mergeable` | **`CONFLICTING`** |
| first-circle `git log -1 origin/main` + `Cargo.toml` | **`4685ad4` "0.6.0: themed air and ground enemy patterns in waves"**, `version = "0.6.0"` - the trunk is two minors **ahead** of the PR's `0.5.0` |
| `plan-status.ps1 -Repo C:/Users/kevin/lumen` | `pending 14 \| running 1 \| done 4 \| blocked 2 of 21`; blocked `0006-lattice` and `0007-retro`, both `review: pull request awaits a merge`, **set by manager cycles 19:29 and 20:14 and marked reversible** |
| `gh pr list --repo kevinelong/lumen --state open` | **#1 and #2 open**, both `Acceptance result: not run (this row names no executable acceptance)`, both `Gate result: exit 0`, **neither labelled `needs-human`** |
| lumen `logs/plan-heartbeat.json` / processes | **driver dead** (`run-plan.pid` names pid 28252, not a live driver for lumen); row `0008-replaygain` is still recorded **running** |
| lumen newest run, `plan-20261213-221346-0008-replaygain.log` | `exit=1 minutes=13`, `measured: 763 s`; verdict line `tests: the branch weakened its tests - 3 test assertions were deleted: crates/lumen-cli/src/main.rs …` |
| `git diff $(git merge-base main plan/0008-replaygain) plan/0008-replaygain -- crates/lumen-cli/src/main.rs` | the three "deleted" assertions are **edited**, and the hunk **adds four** (below) |

## Decision 1 - first-circle PR #1 stays held, on three independent grounds, and it is superseded

The brief's step 1 permits merging only a held PR that shows both `Gate result: exit 0` and `Acceptance result: exit 0`
**and** changes no visibility, licence, release version or `AGENTS.md`. This one meets the first clause and fails the
second, and the 23:59 cycle's finding (Q30) makes it dead work rather than a delayed merge:

1. **It changes the release version - backwards.** `version: 0.4.0 -> 0.5.0 (feature)` on four surfaces (`Cargo.toml`
   `version = "0.5.0"`, `Cargo.lock`, `README.md` `Version 0.5.0 — Forward cannon, aim-biased lock, homing missile salvo`,
   `version.py`), while the trunk is **0.6.0 at `4685ad4`** and already carries the feature. Merging walks the trunk back
   two minors; the store records `m2-aim-missiles done 7e1ae6b`. **Close it, do not merge it.**
2. **The head commit's `gates` check is red.** `gh api …/commits/4d78793/check-runs` answers `failure` for check `gates`
   (twice), against a body that claims `exit 0`. "Never merge with a red Gate result because the failure looks
   unrelated" forbids a merge here whatever the body says; the contradiction is itself the finding.
3. **`mergeable: CONFLICTING`.** It does not merge cleanly into `main` in any case.

Nothing was read further into the branch beyond its file list, diff and check state. It is a person's change - a new
feature, a minor bump, 57 seed PNGs' worth of viewport gate - and closing it is the only act left. Question 31.

## Decision 2 - lumen's two blocked rows are a person's, not a checker defect

`0006-lattice` and `0007-retro` are blocked **by a previous manager cycle's own reversible decision**, and the evidence
still holds: both branches open as PRs #1 and #2, both bump `0.63.0 -> 0.64.0`, and both bodies say
`Acceptance result: not run (this row names no executable acceptance)`. A prose acceptance cannot be judged by a
machine, and a 0.63.0 -> 0.64.0 bump is a release version. Step 2 does not apply: no reproduction fails where a worktree
passes; the block reason is true.

**A label gap, measured:** neither lumen PR carries `needs-human`, which is why the launcher's held sweep answered
`held=1` while lumen actually has two pull requests awaiting a person. The sweep reads a label, not the ledger's
`review:` status, so two held changes were invisible to the brief. Not fixed this cycle: it is the launcher's selection
rule, and changing which PRs the loop *pays to read* is a decision about cost, not a defect with a reproduction. Q34.

## Decision 3 - lumen `0008-replaygain`: the block stands, but its reason is misworded, and the detector was not loosened

The round ended `exit=1` after 763 s with `tests: the branch weakened its tests - 3 test assertions were deleted`, then the
driver died and left the row recorded `running`. The 23:59 cycle measured the same block numerically (`203` assertions on
`main` vs **`206`** on the branch); this cycle read the diff pair. Against the merge base:

```
-        assert_eq!(old.split('\t').count(), 14);
-        assert!(parse_cached_line(&old).is_none(), "14 columns must be rejected");
-        assert_eq!(line.split('\t').count(), 15, "an escaped tab must not add a column");
+        assert_eq!(fields.len(), 14);
+        assert!(parse_cached_line(&fields.join("\t")).is_none(), "14 columns must be rejected");
+        assert_eq!(line.split('\t').count(), 16, "an escaped tab must not add a column");
+        assert!(parse_cached_line(&fields.join("\t")).is_none(), "15 columns must be rejected");
+        assert_eq!(fields.len(), 16);
+        assert_eq!(back.rg.peak, Some(0.9), "the peak guard must survive the cache");
```

Every removed line asserts a property that an added line still asserts (14 columns rejected, 15 columns rejected, an
escaped tab adds no column), plus a new one for the peak guard the row exists to add. `plan-loop/scripts/plan-dispatch.ps1`
compares a removed line's trimmed text against the added lines **exactly**, so a one-token edit (`old.split('\t')` ->
`fields.len()`, 14 -> 16) reads as a deletion. This is the same detector as the 12:00 fix `422072a`
(promoted-assert), one variant further out: **an edited assertion is reported as a deleted one.**

**The verdict was deliberately not lowered.** An edited assertion can absolutely hide a weakened one - `14 -> 15` here
would be a test bent to fit a bug - so a fuzzier matcher would trade a false block for a false pass, and the contract
forbids the second. What is wrong is only the **word** and the absence of the old/new pair in the reason, and the fix
(quote both forms; say `edited` when the line is absent but a same-property assertion is added) needs a case beside
`weak-assert` in `test-plan-dispatch.ps1`, whose suite is ~350 s measured. That is more wall than this cycle had, and it
is an engine change with no ledger (Q29). The measurement is durable in the branch's own review comment. Q32.

## Steering left behind

`python tools/manager.py --say lumen --row 0008-replaygain` wrote and **pushed** `lumen/docs/reviews/0008-replaygain-dc27bcd1.md`
(commit `3ff6b1f`; answer `{"committed": true, "pushed": true}`), carrying the diff pair, the reason the block stands, and
the pointer to the reporting fix. The guard that refused steering at 11:20 for a live round accepted it here because the
lumen driver is dead - the same verb reading the pid correctly in both directions, second measurement.

## What this cycle did not do

- **Nothing merged.** The one PR with both green lines in its body changes a release version, fails its own CI `gates`
  check, and conflicts.
- **No checker fixed, no gate lowered, no status written.** `0008-replaygain` is left `running` with its branch in place:
  the row's status is the driver's to write, and a dead driver's stale claim is not a verdict.
- **No row queued.** The one candidate - the edited-assertion reason - is an engine change in `plan-loop`, which has no
  ledger (Q29). Queueing it in harness-lab would put an engine fix in a product's queue.
- **fc not re-read.** Its six blocks are the 12-13 readings: `aa-1..aa-5` await a person's acceptance run, `aa-6` depends
  on `aa-5`, `c2-4` is a declaration decision. Nothing a manager may do.
- No worker round started, `rounds.ps1` not invoked, nothing published, released, tagged, or deleted.

## Commits

- lumen `3ff6b1f` - the review comment above (pushed; `origin/main` read back).
- harness-lab - this note and `docs/QUESTIONS-2026-12-14.md`.

## Limits

- Budget: the 10 minutes were spent on the PR's three disqualifiers and the 0008 diff; the dispatch-suite fix was
  diagnosed and not attempted - the right order, since half-landing an engine change is worse than naming it.
- Two of this cycle's reads already existed: the 23:59 cycle in `docs/MANAGER-CYCLE-2026-12-13.md` had measured the
  superseded PR (Q30) and the 203 -> 206 assertion count. They were re-derived before the state note was read, and the
  numbers agreed; the questions file continues its numbering (Q31-Q34) rather than restarting.
- `nvidia-smi` was not read: no inference was resident or started, and no worker round was launched, so no gate needed
  to be armed. The cycle's stop conditions for memory were therefore not exercised.
- PR #1's `gates` failures were read from check-run conclusions, not from their logs; the conclusion is what forbids the
  merge, so the logs were not opened.

---

# Manager cycle, 2026-12-14 00:31 (1 of 1, budget 10 min)

Brief: `harness-lab/logs/manager-brief-20261214-001439.md` (the same brief the 00:14 cycle spent; this one took a later
slot). The 00:14 section above is read first and its findings are **not re-derived** - PR #1's three disqualifiers, lumen's
two label-less PRs and lumen `0008`'s edited-assertion block stand as measured. What follows is what that cycle left
unread: **fc**, whose six blocks it dismissed in one line.

## Measured this cycle

| read | result |
|---|---|
| `gh pr view 1` (first-circle) | `mergeable: CONFLICTING`, `mergeStateStatus: DIRTY`, head `ae55e82`/`4d78793`, base `main`; `origin/main` = **`4685ad4` "0.6.0: themed air and ground enemy patterns in waves"** |
| `gh pr view 1,2` (lumen) | both `Gate result: exit 0`, both `Acceptance result: not run (this row names no executable acceptance)` - unchanged, so the 00:14 decision to leave them holds |
| `plan-status.ps1 -Repo C:/Users/kevin/fc` | `pending 1 \| running 0 \| done 20 \| blocked 6 of 27`; the pending row is held by `depends_on` |
| fc blocked rows | `aa-1..aa-5` = "committed on master 2026-12-10 but never recorded in the store" (a person's acceptance run, by design); `c2-4-register-the-export-guard` = "the merge broke the build" |
| `git log --oneline -6 main` (fc) | no `c2-4` merge commit; `0deb69e` is bookkeeping, `c653806` is a manager comment - **the trunk is not carrying a broken merge** |
| `git merge-base main plan/c2-4-register-the-export-guard` | `0b22637`, one branch commit `60f8637`, `git diff base..branch -- spec/sdk` **empty**: the branch adds only the `tools/checks.mjs` entry |
| `sed -n '30,53p' logs/gate-c2-4-...-merged-20261213-223855-135.txt` | `sdk-export FAIL exit 1`; the other 38 checks ok; `38 passed / 1 failed of 39` |
| `node spec/sdk/export-test.mjs` (main c653806) | **4.3 s**, `FAIL pin/both pinned examples still export to their pinned bytes: examples/pong.fc: html hash moved (10391 bytes, pinned 10292)`, `export: 25/26 checks pass` |
| `git log --oneline -3 -- examples/pong.fc` | `95d36a6 Demos: half speed + make Pong gamepad-playable` is the change that moved the file after the pin |

## Decision 1 - nothing merged

- **first-circle #1**: now `CONFLICTING` as well as version-stale, red-CI and superseded. The 00:14 finding is confirmed a
  third way; closing it stays Kevin's act (Q31). Not touched.
- **lumen #1/#2**: still `Acceptance result: not run`, so the contract's merge clause is still unmet. Left, as the two
  earlier cycles decided and marked reversible.

## Decision 2 - fc `c2-4` is not a checker defect, and the 00:14 reading of it was wrong

The 00:14 note called it "a declaration decision. Nothing a manager may do". The tree says otherwise: the branch is an
entry-only change on a base three commits behind head, so the red its post-merge gate found is **main's own defect** -
`sdk-export` never ran before this row registered it, and the first time it ran it found a stale golden pin
(`pong.fc` 10292 bytes pinned, 10391 emitted, moved by the demo commit). That is a product defect with a reproduction, not
a policy question.

**Queued** `fc/docs/rows/the-pong-pin-names-what-moved.json`, position 28, size small, origin `manager`, acceptance three
commands a machine runs (`spec/sdk/export-test.mjs` → `export: 26/26 checks pass`; `tools/checks.mjs --only sdk-export`
ok; the goldens carry the new `htmlSha256` **and** the evidence file names `95d36a6` as what moved it). Re-pinning without
naming what moved it is the failure the row exists to prevent, so that is in the acceptance, not the note.

**One ordering fact that was wrong in my first draft**: I first set `depends_on: [c2-4-register-the-export-guard]`. That
deadlocks the queue - `c2-4`'s gate runs `tools/checks.mjs --strict`, which includes the guard it registers, so `c2-4`
cannot pass until the pin is refreshed. Reversed to `depends_on: []`, and the reason is in the row's note. Recorded as
Q35 because the engine cannot express it: after 28 lands, `c2-4` must be set back to `pending` by hand.

## What was fixed, merged, published

- **fc `a5e147f`** (pushed; `git ls-remote origin main` read back `a5e147f748…`): the row above. `docs/PLAN.json`
  regenerated in place with `plan-status.ps1 -Regenerate` (`index: regenerated … 27 → 28 tasks`); it is git-ignored, so
  nothing stale is committed.
- **fc `docs/reviews/c2-4-register-the-export-guard-015bd2c9.md`** via `python tools/manager.py --say fc --row
  c2-4-register-the-export-guard` → `{"committed": true, "commit": "65e651e", "pushed": true}`, carrying the 25/26
  measurement, the entry-only diff, and "leave the branch and tree in place - its verdict was right about the tree it
  read".
- Nothing merged, published, released, tagged or deleted; no gate lowered; no worker round started; `AGENTS.md` untouched.

## Left for Kevin

| item | why it is his |
|---|---|
| first-circle #1 | superseded, conflicting, red CI, version `0.5.0` against a `0.6.0` trunk - **close it** (Q31) |
| lumen #1, #2 | prose acceptance, cannot be judged by a machine; both bump `0.63.0 -> 0.64.0` (Q34 for the missing label) |
| lumen `0008-replaygain` | recorded `running` with a dead driver; the edited-assertion reason is an engine fix with no ledger (Q32/Q33) |
| fc `aa-1..aa-5` | commits landed by hand on 2026-12-10 and never recorded; a person runs each row's own acceptance |
| fc `c2-4` | after position 28 lands, set it back to `pending` by hand (Q35) |

## Limits

- Budget: spent on the fc reading and the row; `nvidia-smi` not read (no inference resident and none started), memory
  gates unexercised, no stop condition hit.
- fc's five `aa-*` rows were read as status text, not re-verified: their block names a person's step, and the store's
  claim that the commits are on the trunk was not re-checked beyond `main`'s log carrying the listed subjects.
- The 38 remaining fc checks were not re-run: the failing one was named by the driver's own log and reproduced alone in
  4.3 s, which is the narrower measurement.
