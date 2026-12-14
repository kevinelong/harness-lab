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

---

# Manager cycle, 2026-12-14 00:44 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-004440.md`. The two sections above are read first and not re-derived: PR #1's three
disqualifiers, lumen's two prose-acceptance PRs, lumen `0008`'s edited-assertion block and fc's `aa-1..aa-6`/`c2-4` stand
as measured. This cycle spent its budget on what appeared **after** 00:31: the overnight loop's own log.

## Measured

| read | result |
|---|---|
| `logs/overnight-20261214.log` | `00:30:16 round: harness-lab exit 0 in 476 s, pending 37 -> 37`; `00:39:10 round: harness-lab exit 0 in 481 s, pending 37 -> 37`; then `stalled: harness-lab twice with no row closed or claimed away - out of scope until a person looks` |
| the two rounds' plan logs | both are `the-resident-size-is-read-from-the-loader`; `exit=1 minutes=8` in each, while the fleet read **exit 0** |
| their tails | identical: `union refused: … git failed the merge and no path conflicts: git merge --no-ff plan/the-resident-size-is-read-from-the-loader -m merge plan/the-resident-size-is-read-from-the-loader: A model's "runs in N GB" claim is replaced by the loader's own buffer size for our quant failed in C:\Users\kevin\harness-lab: merge: in - not something we can merge` |
| the row | `docs/rows/the-resident-size-is-read-from-the-loader.json` title is, literally, `A model's "runs in N GB" claim is replaced by the loader's own buffer size for our quant` |
| the branch | `plan/the-resident-size-is-read-from-the-loader` = **`84012b7`**, parent `857ab43` (the trunk); the 00:22 round's `789ccbc` was replaced, not appended. The trunk carries none of it |
| the call site | `scripts/run-plan.ps1:4026` builds the message as **one array element** `("merge {0}: {1}" -f $branch, $task.title)` and `Invoke-GitIn` runs `& git -C $Where @Arguments` (`:563`) - no shell string is built, so the split is PowerShell's native-argument re-quoting, not the driver's |
| `$PSVersionTable.PSVersion` | **5.1.26100.10248** |
| both rounds' measurement line | `kept, because it already records 10.31 minute(s) measured; this round's 453.7 s is not recorded` - so the row keeps its old clock and stays claimable |

## Decision 1 - the block is the engine's, and it is proven, and it was not fixed in this cycle

`git merge -m` received the title as **several arguments**: `-m` consumed only the word `merge`, and the remaining words
became revisions - git stopped at `in`, from `"runs in N GB"`, and refused with `not something we can merge`. The branch
is sound (one commit, parent = trunk, three files inside the declaration, `check-docs` exit 0 per the worker's own note);
the command that would have landed it is what failed. Every element needed for the fix is now named:

- the trigger is a **double quote in a row's title**, passed as a native argv element under Windows PowerShell 5.1, which
  re-quotes an element containing `"` without escaping it;
- the portable fix is `-F <file>` (write the message to a temp file) rather than repairing escaping;
- the test belongs beside the other fixture rounds in `test-plan-dispatch.ps1`, whose suite measured ~350 s on
  2026-12-01 - more wall than this cycle had, and an engine change in `plan-loop`, which has no rows (Q29, Q32).

So it is **not fixed here**. Half-landing a command-construction change in a 4,699-line driver at the end of a ten-minute
budget is the failure this contract exists to prevent. Q36.

## Decision 2 - two defects, not one, and the second is why the night is now idle

1. **The merge message is not safely passed** (above).
2. **The driver logs `exit=1` and the fleet reads `exit 0`.** The overnight loop's `pending … -> pending` comparison is
   what caught it; `plan-run-done.json` from the 00:38 round says `tasks: 0, refused: [], tests_ok: true`, and
   `fleet-round.ps1` takes the process code. A refused landing therefore looks like a successful round, so the same row is
   claimed again 8 minutes later, and again. Two rounds and ~16 minutes tonight, and the loop then took harness-lab out of
   scope - which leaves **the whole night with nothing to do**: harness-lab excluded, and lumen/iimage/first-circle/etc.
   carry 0 pending rows a machine may claim.

Both are recorded; neither is repaired by a manager cycle.

## Decision 3 - nothing merged, nothing deleted, one steering comment

- **first-circle #1**: `CONFLICTING` this cycle too. Still Kevin's to close (Q31). Untouched.
- **lumen #1/#2**: still `Acceptance result: not run` - the contract's merge clause is unmet. Untouched.
- **The harness-lab branch and its record are left in place**: `84012b7` is the round's work and the engine fix needs a
  branch to land it against. Deleting or resetting it would be the manager destroying work it did not create.
- **Steering**: `python tools/manager.py --say harness-lab --row the-resident-size-is-read-from-the-loader` records that
  the branch is sound, that the block is the merge command's, and that a re-run costs another 8 minutes per attempt until
  the engine fix lands.

## What is left for Kevin

| item | why it is his |
|---|---|
| `plan-loop` merge message (`-F`, plus a quoted-title case in the dispatch suite) | engine change, no ledger; ~350 s of suite to verify (Q36) |
| the fleet reading `exit 0` for a refused landing | same engine, and it decides whether a night is spent or wasted (Q36) |
| harness-lab `the-resident-size-is-read-from-the-loader` | branch `84012b7` is finished work; it needs the fix above, or a hand landing (the 00:14 rule: land through the driver's own merge code, not by widening anything) |
| first-circle #1 / lumen #1,#2 / lumen `0008` / fc `aa-1..aa-5` / fc `c2-4` | as the two sections above recorded (Q31-Q35) |

## Commits

- harness-lab: this section, `docs/QUESTIONS-2026-12-14.md` Q36, and the steering comment under `docs/reviews/`.

## Limits

- Budget spent on the two round logs and the call site; `test-plan-dispatch.ps1` was not run, and the fix was not drafted.
- The exact argv PowerShell produced was **not** captured with a probe; it is inferred from git's own refusal (`-m` took one
  word, the rest became revisions) plus the one call site that builds that message. A probe is the first step of the fix.
- `nvidia-smi` not read: no inference resident, none started, no round launched.

---

# Manager cycle, 2026-12-14 00:59 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-005940.md`. The three sections above are read first and not re-derived: PR #1's
four disqualifiers (Q31), lumen #1/#2's prose acceptance (Q34), lumen 0008's edited-assertion block (Q32) and the
plan-loop merge-message defect (Q36) stand as measured. This cycle spent its budget on what changed after 00:44.

## Measured this cycle

| read | result |
|---|---|
| `gh pr list --state open` (iimage, fc, harness-lab, local-llm-lab, plan-loop) | **none** |
| `gh pr list --state open` (first-circle) | **#1 only**, `needs-human`, `CONFLICTING` - unchanged |
| `gh pr list --state open` (lumen) | **#1 and #2**, unlabelled, unchanged - the contract's merge clause is still unmet (`Acceptance result: not run`) |
| lumen `plan-20261214-004026-0008-replaygain.log` | landed: `version: 0.63.0 -> 0.64.0`, `row: 0008-replaygain is done at 556285409`; worker filed `0022-scan-cache-peak` pending; the 00:40 round ended `exit=1 minutes=13` (the earlier 23:44 block, rewritten assertions this time) |
| lumen `plan-status.ps1 -Repo C:/Users/kevin/lumen` | `pending 14 \| running 1 \| done 5 \| blocked 2 of 22`; `running: 0009-library (owner w1)` |
| lumen heartbeat + processes | `0009-library` started **00:55:35**, heartbeat pid 230012, driver pid 287040 alive - a **live round** |
| `logs/overnight-20261214.log` | `00:54:29 round: lumen exit 0 in 861 s, pending 14 -> 15`; overnight loop pid 19816 alive (started 00:17:35) |
| `plan-status.ps1 -Repo C:/Users/kevin/fc` | `pending 2 \| done 20 \| blocked 6 of 28`; next: `the-pong-pin-names-what-moved` (claimable) |
| `plan-status.ps1 -Repo C:/Users/kevin/harness-lab` | `pending 37 \| done 7 \| blocked 0 of 44`; next: `the-resident-size-is-read-from-the-loader` |
| `tools/fleet-round.ps1` params + `:150` | **no `-Minutes` parameter**, and the rounds.ps1 command omits it |
| lumen `plan-20261214-005533-0009-library.log` | `budget: 120 minute(s) for 0009-library (size medium; the loop's -Minutes is 60)` |
| `wsl.exe -l --running` | none - WSL idle, nothing to shut down |

## Decision 1 - nothing merged (step 1)

- **first-circle #1**: still `CONFLICTING`, `needs-human`, version `0.5.0` against trunk `0.6.0` - the 00:14 and
  00:31 disqualifiers hold. Kevin's to close (Q31). Untouched.
- **lumen #1/#2**: still `Acceptance result: not run`, both bumping `0.63.0 -> 0.64.0` - the contract's merge clause
  is unmet. Untouched (Q34).
- No PR exists in iimage, fc, harness-lab, local-llm-lab or plan-loop.

## Decision 2 - the blocked rows are not checker defects (step 2)

- lumen `0006-lattice`, `0007-retro`: PR-awaiting-merge, real (version bump + prose acceptance).
- fc `aa-1..aa-5`: a person's acceptance runs; fc `c2-4`: main's stale pong pin, its fix row 28 is queued and now
  claimable (`pending 2`).
- harness-lab has no blocked rows (0 of 46 after this cycle's additions).

## Decision 3 - two harness-lab rows queued from the fleet's own record (step 3)

1. **`the-fleet-forwards-its-per-round-minute-budget`** (position 51, files `tools/fleet-round.ps1`,
   `tools/test-fleet-round.ps1`). `overnight.ps1:79` passes `-Minutes 45` to `fleet-round.ps1`, which declares no
   `-Minutes` parameter and builds the rounds.ps1 command without one (`fleet-round.ps1:150`); the driver's own log
   for lumen 0009 reads `the loop's -Minutes is 60` (rounds.ps1's default) and a medium row gets its 120-minute size
   band. Acceptance: a stand-in rounds script sees `-Minutes 45` when given and `-Minutes 60` when not, and
   overnight's `-Minutes 45` still reaches fleet-round.
2. **`the-overnight-loop-uses-the-hand-pinned-project`** (position 52, files `tools/overnight.ps1`,
   `tools/test-overnight.ps1`). `overnight.ps1` picks the queue with the most pending rows and ignores
   `logs/fleet-round-next.txt` (it passes `-Only`, so fleet-round's own pin handling is skipped too). fc's
   `the-pong-pin-names-what-moved` (position 28, unblocks `c2-4`'s red main) has 1 claimable row behind lumen's 15.
   Acceptance: with a pin naming the smaller queue, `-Once` runs it and deletes the pin after the round starts; no
   pin picks the larger queue; a gated skip leaves the pin in place.

Store synced: `{"added":2,"pruned":[]}`; `plan-status.ps1 -Regenerate` rewrote the view; ledger now
`pending 39 | running 0 | done 7 | blocked 0 of 46`.

## What this cycle did not do

- **No worker round started** (lumen's 0009-library holds the one worker right now; the overnight loop owns rounds).
- **No engine change**: Q36 (merge message `-m` -> `-F`, plus the refusal exit code) remains plan-loop work with no
  ledger; it was not half-landed.
- **No steering to lumen** - its driver pid 287040 is live, so `manager.py --say` would refuse (measured on 12-13).
- **Nothing deleted, published, released or tagged**; `AGENTS.md` untouched. WSL was already stopped.

## Left for Kevin

| item | why it is his |
|---|---|
| plan-loop merge message (`-F` tempfile) + refusal exit code | Q36; engine has no ledger |
| first-circle #1 | close it: superseded, conflicting, 0.5.0 vs 0.6.0 trunk, red `gates` check (Q31) |
| lumen #1/#2 + missing `needs-human` label | prose acceptance, version bump; Q34 (label row already pending, position 36) |
| plan-loop edited-assertion detector wording | Q29/Q32; now also waits on lumen `0022-scan-cache-peak` |
| fc `c2-4` retry, `aa-1..aa-5` acceptance runs | Q35: set `c2-4` back to `pending` once position 28 lands |

## Commits

- harness-lab `docs/rows/the-fleet-forwards-its-per-round-minute-budget.json`,
  `docs/rows/the-overnight-loop-uses-the-hand-pinned-project.json` (this commit)
- `docs/reviews/fleet-81678a01.md` at `391e136` (pushed by `manager.py --say`),
  `docs/MANAGER-CYCLE-2026-12-14.md` and `docs/STATE-2026-12-14.md` (this commit)

## Limits

- `nvidia-smi` was not read: no inference resident or started, no round launched by this cycle. Memory free was
  31.6 GiB at session start (from `Win32_OperatingSystem`), above the 6 GiB stop.
- The two new rows' acceptances name test files (`tools/test-fleet-round.ps1`, `tools/test-overnight.ps1`) that do
  not exist yet; the worker writes the test, as with the pending `test-rounds.ps1` / `test-manager-loop.ps1` rows.
- The row positions were read from `docs/rows/*.json` (max was 50; 51 and 52 assigned), not from the store.
- Lumen's 0009-library round is live and was not probed beyond the heartbeat pid and `run-plan` process check.

---

# Manager cycle, 2026-12-14 01:14 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-011440.md`. The 00:59 note's measurements are read first and not re-derived.

## Measured this cycle

| read | result |
|---|---|
| `gh pr view 1 --repo kevinelong/first-circle` | OPEN, `needs-human`, `mergeStateStatus: DIRTY` (conflicting), bumps `0.4.0 -> 0.5.0` in Cargo.toml/Cargo.lock/version.py/README.md, edits `scripts/gate-m2.ps1` |
| `gh pr list --state open` (first-circle) | #1 only; **#4 (`m5-themed-enemy-patterns`) is already MERGED**, trunk 0.6.0 - #1 is superseded and conflicting |
| `gh pr list --state open` (lumen) | #1 and #2, unlabelled, body says `Acceptance result: not run`, both bump `0.63.0 -> 0.64.0` (Q34) |
| `gh pr list --state open` (iimage, fc, harness-lab, local-llm-lab) | none |
| `plan-status.ps1 -Repo C:/Users/kevin/lumen` | `pending 13 \| running 1 \| done 6 \| blocked 2 of 22`; running `0010-background-scan` (started 01:10:22, live round); blocked `0006-lattice` / `0007-retro` = PR #1/#2 awaiting merge |
| `plan-status.ps1 -Repo C:/Users/kevin/fc` | `pending 2 \| running 0 \| done 20 \| blocked 6 of 28`; next `the-pong-pin-names-what-moved` (claimable); blocked `aa-1..aa-5` = person acceptance runs, `c2-4` = main's stale pong pin |
| `plan-status.ps1 -Repo C:/Users/kevin/harness-lab` | `pending 39 \| running 0 \| done 7 \| blocked 0 of 46`; next `the-resident-size-is-read-from-the-loader` |
| `logs/overnight-20261214.log` | 00:30 and 00:39 harness-lab rounds exit 0 pending 37 -> 37 (the Q36 refused-merge-as-exit-0 pair), `stalled: harness-lab ... out of scope`; lumen rounds 00:54 (pending 14 -> 15) and 01:09 (15 -> 14), 0010 now running; overnight still live |
| `git log -1` in harness-lab | `3ee0b17` (01:15, preflight): `docs/PREFLIGHT-HARNESS-2026-12-14.md` - 39 pending rows classified **15 released, 10 refused, 14 unclassified** |
| free physical | 34.95 GiB (36,648,540 KiB) - above the 6 GiB stop; no model resident |

## Decision 1 - nothing merged

- **first-circle #1**: body does show `Gate result: exit 0` and `Acceptance result: exit 0`, but it **changes a release version** (`0.4.0 -> 0.5.0`) and is `DIRTY` against a trunk already at 0.6.0 (PR #4 merged) - the contract's merge clause is unmet on two counts. Left for Kevin (Q31).
- **lumen #1/#2**: `Acceptance result: not run` and a `0.63.0 -> 0.64.0` bump - clause unmet (Q34). Left.
- No PR exists in iimage, fc, harness-lab or local-llm-lab.

## Decision 2 - blocked rows are not checker defects

- lumen `0006-lattice` / `0007-retro`: real PR-awaiting-merge blocks, both with release-version bumps.
- fc `aa-1..aa-5`: real person acceptance runs; `c2-4`: main's stale pong pin, its fix row 28 is queued and claimable (`pending 2`, next `the-pong-pin-names-what-moved`).
- Nothing proven false; no checker touched.

## Decision 3 - no new row queued; the preflight finding recorded as a question

The preflight commit `3ee0b17` (01:15) is the newest fleet record. 10 pending rows pass their acceptance at base (nothing to distinguish fixed from unfixed), 14 name no runnable command or a script that is not at base, and some "released" rows fail on a usage error from a partial extracted command (`--harnesses` with no value). The clearest instance is the existing row 28 `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i`: its acceptance is prose beginning with the checker command, the extractor runs only that command, and `check-project-drivable.ps1` exits 0 while printing the vacuous verdict the row exists to remove. That needs row 28's acceptance rewritten to assert the verdict (a new row would duplicate it); left to Kevin/next cycle as **Q37** rather than half-edited inside the last minutes of this budget. No new row was queued (positions 51-52 from 00:59 remain pending).

## What this cycle did not do

- No worker round started (lumen's `0010-background-scan` holds the one live worker; overnight loop is running).
- No merge, no release, no publication, nothing deleted; `AGENTS.md` untouched; WSL was not touched.
- Row 28's acceptance was not edited (budget spent on measurement; the fix needs an acceptance that fails at base and passes after the checker fix).

## Left for Kevin

| item | why it is his |
|---|---|
| first-circle #1 | close: superseded at 0.5.0 against 0.6.0 trunk, DIRTY, red gates (Q31) |
| lumen #1/#2 | prose acceptance, version bump (Q34) |
| plan-loop merge message `-F` + refused-landing exit code | Q36; engine has no ledger |
| harness-lab pending-row acceptances (preflight `3ee0b17`) | Q37: 10 refused at base, 14 unclassified, row 28's acceptance must assert the verdict |
| fc `c2-4` reset to pending once row 28 lands; `aa-1..aa-5` acceptance runs | Q35 |

## Commits

- harness-lab: this cycle note, `docs/QUESTIONS-2026-12-14.md` Q37, and the state note update (this commit).

## Manager cycle 01:29 (10-min budget) - nothing mergeable, blocked rows real, no new row

**Measurements read**

- Free physical 34.95 GiB, commit headroom 32.54 GiB; overnight loop pid 19816 alive (log `logs/overnight-20261214.log`,
  last line 01:21:18 `round: lumen exit 0 in 663 s, pending 14 -> 13`).
- Ledger through `plan-status.ps1 -Repo`:
  - lumen `pending 12 | running 1 | done 7 | blocked 2 of 22`: `0011-scan-cache` live (owner w1); blocked
    `0006-lattice` (#1) and `0007-retro` (#2) - pull requests awaiting a merge, both bump 0.63.0 -> 0.64.0.
    Since 01:14 `0010-background-scan` landed: merge `8295b19`, `0.66.0`.
  - fc `pending 2 | running 0 | done 20 | blocked 6 of 28`: next `the-pong-pin-names-what-moved` (position 28).
    `aa-1..aa-5` are person acceptance runs; `c2-4` is main's stale pong pin (well, the pin moved by `95d36a6`).
  - harness-lab `pending 39 | running 0 | done 7 | blocked 0 of 46`; still out of overnight scope as `stalled`.
  - iimage `pending 4 | running 0 | done 221 | blocked 0 of 225`; the 13:29 blocked row is no longer blocked.
  - first-circle `pending 1 | running 0 | done 6 | blocked 0 of 7`.

**Held pull requests - none merged.** `gh pr list --state open` for iimage, fc, harness-lab, plan-loop: `[]`.
first-circle #1 is OPEN, `needs-human`, `DIRTY`, body shows `Gate result: exit 0` and `Acceptance result: exit 0` but
it bumps `0.4.0 -> 0.5.0` and is superseded on 0.6.0 (Q31: release version change, left to Kevin).
lumen #1 and #2 are unlabelled, bump `0.63.0 -> 0.64.0`, #2's body says `Acceptance result: not run` (Q34); neither
qualifies for the manager merge rule.

**Blocked rows are not checker defects.** lumen 0006/0007 are PR-awaiting-merge; fc `aa-1..aa-5` are person acceptance
runs and `c2-4` waits on the queued row 28. Nothing proven false; no checker touched.

**No new row queued.** Positions 51 (`the-fleet-forwards-its-per-round-minute-budget`) and 52
(`the-overnight-loop-uses-the-hand-pinned-project`) are still pending and cover the fleet-tool gaps recorded at 00:59.
Q36's second half (fleet reads driver refusal as exit 0) overlaps pending position 48's files (`tools/rounds.ps1`,
`tools/test-rounds.ps1`); a second row on the same files would conflict, so it stays in Q36 for Kevin's call.

**Left for Kevin**: first-circle #1 (Q31), lumen #1/#2 (Q34), plan-loop merge message `-F` and refused-landing exit code
(Q36), preflight row acceptances (Q37), fc `c2-4` reset and `aa-1..aa-5` acceptance runs (Q35).

---

# Manager cycle, 2026-12-14 01:44 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-014441.md`. The six sections above are read first; their findings stand. This cycle
found the fleet mid-round on harness-lab and stopped at the contract's stop condition.

## Measured this cycle

| read | result |
|---|---|
| `gh pr list --state open` (first-circle, lumen, iimage, fc, harness-lab, plan-loop, local-llm-lab) | first-circle #1 only (`needs-human`, **`CONFLICTING`**, head `4d78793`); lumen #1 and #2 (`mergeable: UNKNOWN` at read, both **`DIRTY`** on `gh pr view`, both `Version 0.63.0 -> 0.64.0`, both `Acceptance result: not run`); **none** elsewhere |
| `plan-status.ps1 -Repo C:/Users/kevin/harness-lab` | `pending 36 \| running 1 \| done 8 \| blocked 1 of 46`; `next: the-harvest-readme-names-the-comments-page` (3 passed over); `running: the-determinism-gate-runs-first (owner w1)`; `blocked: the-resident-size-is-read-from-the-loader` - "its acceptance is a sentence ... preflight classifies it unclassified" |
| `logs/plan-heartbeat.json` | `the-determinism-gate-runs-first`, started **01:43:55**, pid 31852, `alive: true`, tree `C:\Users\kevin\harness-lab-work\the-determinism-gate-runs-first`; `run-plan.pid` 205736, driver alive |
| `logs/overnight-20261214.log` | 01:42:55 `round: harness-lab exit 0 in 453 s, pending 38 -> 37` (after the 01:34:30 restart that put harness-lab back in scope); lumen rounds 01:21 and 01:34 (`pending 14 -> 13 -> 12`); loop still live to 07:00 |
| `docs/rows/the-determinism-gate-runs-first.json` | declared file `tools/check-determinism.py` only - the live round does not touch this note's files |
| lumen PR #1/#2 bodies | `Gate result: exit 0`; `Acceptance result: not run`; version `0.63.0 -> 0.64.0` - unchanged since 00:14 |

## Decision 1 - nothing merged (step 1)

- **first-circle #1** stays held: `CONFLICTING`, release version `0.4.0 -> 0.5.0` against a `0.6.0` trunk, superseded by
  PR #4 - two independent disqualifiers from the contract's merge clause (Q31). Kevin to close.
- **lumen #1, #2** stay held: `Acceptance result: not run` (prose acceptance) and a `0.63.0 -> 0.64.0` release-version
  bump (Q34). Kevin's call.
- No open PR in iimage, fc, harness-lab, plan-loop or local-llm-lab.

## Decision 2 - no checker defect; the new blocked row is real (step 2)

Across the fleet's only blocked repositories (lumen 2, fc 6, harness-lab 1):

- **harness-lab `the-resident-size-is-read-from-the-loader`** was set `blocked` before this cycle (the 01:36-01:43
  record: it sat at the head of the claim order with a prose acceptance, was released unclaimed twice, and idling the
  queue). Its block reason is true (preflight `unclassified`; acceptance names `llama-server` loading, which a manager
  must not start). Not a checker defect; its unblocking already produced `the-comments-feed-the-sweep` (landed,
  `c95a317`) and the live `the-determinism-gate-runs-first` round.
- **lumen `0006-lattice` / `0007-retro`**: `review: pull request awaits a merge` - PRs #1/#2 (Q34).
- **fc `aa-1..aa-5`**: person acceptance runs; **`c2-4`**: main's stale pong pin, fix row 28 queued and claimable,
  `depends_on: []` (Q35).
- Nothing proven false; no checker touched.

## Decision 3 - no new row queued (step 3)

Positions 51 and 52 (queued at 00:59 for the fleet's `-Minutes` forwarding and the hand-pinned project) are still
pending, and row 28 on fc is claimable. No gap in the fleet's record warrants a third row this cycle.

## Stop condition hit: a worker round is writing the same tree

`docs/MANAGER-CYCLE.md` lists among the stop conditions "another manager holds the lock, or a worker round is writing
the same tree". At this cycle's inspection **the-determinism-gate-runs-first was live on harness-lab** (driver pid
205736, session 31852, started 01:43:55). The manager holds `logs/manager.pid` (248444, this session) and no other
manager holds the lock. Per the contract the cycle did not proceed with any mutation beyond this record: no row
queued, no row blocked or unblocked, no status written, no steering (the ledger is a round's live tree), no round
started. The cycle note and the state-note update are the only writes, to docs files the live row does not declare.

## What this cycle did not do

- Nothing merged, published, released, tagged or deleted; `AGENTS.md` untouched.
- No row queued, no acceptance edited, no checker fixed, no worker round started.
- No steering: `the-determinism-gate-runs-first` is a live round on harness-lab and the ledger is being written by its
  driver.
- Did not re-run the fleet counts through `plan-status.ps1` for every repository; the brief's table was taken as given
  and only lumen, fc and harness-lab were re-read.

## Left for Kevin

| item | why it is his |
|---|---|
| first-circle #1 | close: superseded, conflicting, 0.5.0 vs 0.6.0 trunk (Q31) |
| lumen #1/#2 (+ missing `needs-human` label) | prose acceptance, version bump (Q34) |
| plan-loop merge message `-F` + refused-landing exit code | Q36; engine, no ledger |
| harness-lab pending-row acceptances | Q37; row 10's acceptance needs restating as a command |
| fc `c2-4` reset and `aa-1..aa-5` acceptance runs | Q35 (after row 28 lands) |

## Commits

- harness-lab: this section and `docs/STATE-2026-12-14.md` (this commit, pushed).

## Cycle 01:59 - live round on harness-lab, nothing mergeable, no row added

Budget 10 min (brief `logs/manager-brief-20261214-015935.md`). Measurements read, not re-derived:

| what | value | source |
|---|---|---|
| free physical | 34.50 GiB | `Get-CimInstance Win32_OperatingSystem` |
| harness-lab | `pending 34 \| running 1 \| done 10 \| blocked 1 of 46` | `plan-loop/scripts/plan-status.ps1 -Repo` |
| fc | `pending 2 \| done 20 \| blocked 6 of 28`, next `the-pong-pin-names-what-moved` | same |
| live round | `the-comment-record-contains-an-outlier` (size small, owner w1), driver pid **196636**, started 01:59:30 | `logs/run-plan.pid`, `logs/plan-20261214-015932-the-comment-record-contains-an-outlier.log` |
| first-circle #1 | `CONFLICTING`, `needs-human` | `gh pr list --json mergeable,labels` |
| lumen #1, #2 | `CONFLICTING`, **no labels** | same |
| iimage, fc, plan-loop open PRs | none | same |

**Held PRs: none merged.** Each fails a rule in `MANAGER-CYCLE.md`:

- **first-circle #1** - `CONFLICTING`, and it bumps `0.4.0 -> 0.5.0` (a release version change) against a trunk that
  moved to 0.6.0. Both disqualifiers stand; unchanged from the 01:14 cycle (Q31).
- **lumen #1/#2** - both are now **`CONFLICTING`**, where at 01:14 they were `DIRTY`: the loop landed 0.65.0, 0.66.0 and
  0.67.0 as direct merges while the two PRs sat on 0.63.0/0.64.0. They carry no `needs-human` label at all, #2's body
  still says `Acceptance result: not run`, and both bump the version. Not the manager's to merge (Q34, now with the drift
  measured).

**No checker fix.** The three blocked sets are real: harness-lab's one row is a driver verification failure (the session
commits, the driver reports a 5-quiet-minute release - Q36's root cause in `plan-loop`), fc's six are person acceptance
runs plus main's stale pong pin, lumen's two are PR-awaiting-merge.

**No row queued, deliberately.** `plan-loop` is not a registered fleet project (`devloop.json` names 21, none of them
`plan-loop`), so Q36's merge-message fix has no queue it could land through - it is engine work for Kevin. harness-lab's
queue is not dry (34 pending, plus positions 51-52 queued at 00:59 and still unreviewed); adding a third row file while
a round writes that tree buys nothing and costs a writer conflict.

**Stop condition taken as binding:** a worker round is writing the harness-lab tree for the whole cycle, so this cycle
edited only the two records it owns and merged nothing.

Left for Kevin: Q31 (close first-circle #1), Q34 (the two lumen PRs are now conflicting and unlabelled), Q36 (the
`run-plan.ps1` merge-message quoting and the fleet reading a refusal as exit 0).

## Cycle 02:14 - nothing mergeable, no checker defect proven, one new lead on Q36

Brief: `logs/manager-brief-20261214-021439.md`, 1 cycle, 10-minute budget. Measured before deciding:

| measurement | value |
|---|---|
| free physical / commit headroom | **35.25 GiB / 33.37 GiB** (gates are 6 / 4 GiB - not a stop) |
| live round at the cycle's start | **none**: `logs/fleet-round.lock` held pid 33088, and that process was **dead**; no `logs/run-plan.pid` |
| overnight loop | live to 07:00; last four rounds all landed, `exit 0` |
| first-circle #1 | `CONFLICTING`, `needs-human`, bumps `0.4.0 -> 0.5.0` |
| lumen #1/#2 | `UNKNOWN`/`DIRTY`, `Acceptance result: not run`, `0.63.0 -> 0.64.0` |
| harness-lab / fc / iimage / plan-loop open PRs | `[]` |

### Step 1 - nothing merged

first-circle #1 fails two of the four conditions in `MANAGER-CYCLE.md` §1.2 on its own: it **changes a release version**
(`Cargo.toml` `0.4.0 -> 0.5.0`, plus `version.py` and the README's version line among its 9 files) and it is
`CONFLICTING` against a trunk that has since reached 0.6.0, so it is superseded rather than mergeable. lumen #1/#2 show
no `Gate result: exit 0` / `Acceptance result: exit 0` pair at all (`#2` reads `Acceptance result: not run`) and now
conflict under three landings. Nothing was merged; #1 stays Kevin's to close (Q31), the lumen pair is Q34.

### Step 2 - no blocked row is a proven checker defect

- **lumen 0006/0007**: awaiting a person's merge. Real.
- **fc `aa-1..aa-5`**: a person's acceptance run. **fc `c2-4`**: main's stale pong pin, with `the-pong-pin-names-what-moved`
  already queued (position 28) and claimable. Real.
- **harness-lab 1**: `the-resident-size-is-read-from-the-loader`, set blocked at 01:36 on its own evidence (prose
  acceptance, preflight says unclassified) - and blocking it was what let the queue resume.

None of the three shapes the contract admits (same command passing where the worktree fails, a transient network answer,
an extractor that lost its flags) is present in any of them this cycle, so no fix was made.

### Step 3 - no row queued, and the reason is Q37's own defect class

The night's newest record is not a defect a row can pin yet. `tools/rounds.ps1` **already** carries a green self-test
fixture for exactly the property Q36 measured false in production: fixture 1 (`tools/rounds.ps1:571-578`) runs a
stand-in driver that `exit 1`s while holding a claim and asserts the pass exits 1 and prints `round stopped, exit 1`.
`-StopSelfTest` passes today, yet the 00:31 round was a real driver that recorded `exit=1 minutes=8` and was reported by
`fleet-round.ps1` as `exit 0` (`pending 37 -> 37`). **A green fixture asserting a property that failed in production says
the fixture is not reproducing the real driver's exit path**, not that the property holds - the same "a checker must catch
one known-bad case" rule the harness README states. Where the stand-in and the real path diverge (`-File` stand-in at
`rounds.ps1:528` against the nested `powershell -Command "& '$runner' ..."` at `rounds.ps1:757`) is the lead to follow,
and it is not established here.

That is deliberately **not** queued: the only acceptance command it would name (`rounds.ps1 -StopSelfTest`) **passes at
base**, so a round could not tell a fixed tree from an unfixed one - the exact refused-row class `docs/PREFLIGHT-HARNESS-
2026-12-14.md` counted 10 of and Q37 records. A row whose acceptance is green before the work is a row that lands nothing.
Positions 51-52 also remain pending and unreviewed.

Recorded as **Q38**.

Nothing was merged, fixed, published, deleted or started. The fleet is landing (four harness-lab rounds in the last hour,
`the-a-pack-declares-the-engine-it-needs` -> `47a7509` at 02:14).

### Cycle 02:14 continued - the night had stalled, the loop was restarted, row 53 queued

**A correction to the section above, measured 40 s after it was written.** The fleet was *not* landing unhindered.
`logs/overnight-20261214.log` ends:

```
2026-12-14 02:14:50  round: harness-lab exit 0 in 428 s, pending 34 -> 34
2026-12-14 02:15:59  round: harness-lab exit 0 in 18 s, pending 34 -> 34
2026-12-14 02:15:59  stalled: harness-lab twice with no row closed or claimed away - out of scope until a person looks
```

The 18-second round's own record (`logs/fleet-round.log`) says why, and the answer is this cycle:

```
claimed the-resident-size-is-read-from-the-loader for worker w1 (size small, ...)
stopped before starting: the working tree is not clean: commit or stash before running the plan
released the-resident-size-is-read-from-the-loader unclaimed by w1 ...
summary: rounds=0 done=0 review=0 blocked=0 refused=0 minutes=0.1 ... nothing runnable (done=12, pending=34)
ran - harness-lab: round finished, exit 0
```

At 02:15:48 the tree held **this cycle's three uncommitted note edits**; the round refused to start on it, the refusal was
reported as `round finished, exit 0`, and it was counted as the second stall - so the overnight loop dropped the one project
that had landed four rows in the previous hour. Nothing about that is a checker defect in the sense §2 admits (the tree
really was dirty), and the reporting half is already owned by row 48.

**Three actions, each verified:**

1. **Restarted the overnight loop** once no round was live (`run-plan.pid` absent in all eight landing projects,
   `fleet-round.log`'s last line an `end:`). pid 292824 stopped; the new pass wrote
   `02:16:41 begin: until 2026-12-14 07:00, 20 project(s) in scope, 45 min per round, max pending 60` - harness-lab back in
   scope. This is the same lever the 01:34:30 restart used and the reason the stall memory is lost with it.
2. **Queued `the-stall-rule-counts-landed-rows` (position 53)**, commit `385c62a`, store `{"added":1,"pruned":[]}`, check
   `47 row(s) (12 done, 35 pending); 0 of 47 spec(s) have no record yet`. The rule at `tools/overnight.ps1:100-110` reads the
   **pending count**, and the count cannot tell a landing from a halt: the 02:14 round landed `the-a-pack-declares-the-engine-
   it-needs` (`47a7509`, `done=1`) and stayed level only because the worker filed a row as it landed one. Its acceptance
   (`tools/test-overnight-stall.ps1`, absent at base, so the row is claimable and the test must go red first) drives a
   `done=1`/unchanged stand-in, a `done=0`/unchanged stand-in twice, and a `done=0 review=1` pull-request stand-in.
3. **Recorded the lesson as Q39** - a cycle's own note edits are a dirty tree for the next round, so the note must be
   committed before the cycle's last measured action, not merely before it ends.

Nothing merged; the queue now reads 35 pending. The self-test claim in the section above was verified in the same cycle:
`tools/rounds.ps1 -StopSelfTest` PASS in 3.3 s, exit 0.

---

# Cycle 02:29 - the overnight loop was dead; restarted. A refused repository whose cause is the driver's own write

Brief: `logs/manager-brief-20261214-022935.md`, 1 cycle, 10-minute budget. Earlier sections are read, not re-derived:
first-circle #1's disqualifiers (Q31), lumen #1/#2's prose acceptance (Q34), the merge-message fix (Q36, landed
`plan-loop` `2b02209`) and the 02:16 stall/restart (Q39) stand as measured.

## Measured

| what | value | source |
|---|---|---|
| free physical / commit headroom | **35.28 GiB / 34.23 GiB** (gates 6 / 4 - not a stop) | `logs/fleet-round.log` 02:28:48 |
| live round at the start | **none** - no `logs/run-plan.pid` | `logs/run-plan.pid` absent |
| overnight loop | **dead**: last line `02:24:59 begin: until 07:00 ...`, no process with `overnight` in its command line | `logs/overnight-20261214.log`, `Get-CimInstance Win32_Process` |
| the tick at 02:29:13 | zimage-native: `refused: decide-fate` and `refused: port-gaps`, `summary: rounds=0 done=0 refused=2 minutes=0.1`, then `ran - zimage-native: round finished, exit 0` | `logs/fleet-round.log` |
| first-circle #1 | `CONFLICTING`, `needs-human` | `gh pr list` |
| lumen #1, #2 | both `CONFLICTING`, **no labels** | same |
| iimage, fc, harness-lab, plan-loop, local-llm-lab open PRs | none | same |

## Decision 1 - nothing merged

Every held pull request fails `MANAGER-CYCLE.md` §1.2, unchanged from the six cycles before this one:

- **first-circle #1** - `CONFLICTING`, and its body bumps `0.4.0 -> 0.5.0` (a release version) against a 0.6.0 trunk that
  already carries the feature. Kevin's to close (Q31).
- **lumen #1/#2** - `CONFLICTING` now, three landings ahead of their base, no `needs-human` label, and #2 still reads
  `Acceptance result: not run (this row names no executable acceptance)`, which is not the `exit 0` pair the merge clause
  requires (Q34).

## Decision 2 - no blocked row is a checker defect; one refusal is the driver's own write

harness-lab has no blocked rows; lumen's two await a person's merge; fc's six are person acceptance runs plus the stale
pong pin (row 28 already queued and claimable). None of §2's three admitted shapes is present.

**zimage-native is the new measurement, and it wedges its whole queue.** Both pending rows are refused at claim time:

```
refused: decide-fate - the kept tree at ...\zimage-native-work\decide-fate (branch plan/decide-fate) holds
uncommitted work: M  docs/PLAN.json
```

That is not a worker's draft. `git -C …/decide-fate diff --cached -- docs/PLAN.json` shows the previous round's own
verdict written into the **kept worktree's copy of the ledger**:

```diff
-                      "status":  "running",
+                      "status":  "blocked",
                       "owner":  "w1",
-                      "claimed":  "2026-12-13 23:43"
+                      "claimed":  "2026-12-13 23:43",
+                      "note":  "the version could not be bumped: README.md states no \"Version x.y.z\" line, so the change cannot say what it was",
+                      "finished":  "2026-12-13 23:52:59"
```

The trunk's ledger says `pending`, so the status write never reached the branch that carries it, and every later round
refuses both rows on that leftover - 0 rows per tick, for as long as the trees stay. Clearing them is explicitly
forbidden to a manager ("a kept tree with uncommitted changes"), so nothing was cleared. The engine half (a release that
writes the ledger in a worktree must commit it or restore it) belongs to `plan-loop`, which has no ledger - Q40. The
product half the note names - zimage-native's README carries no `Version x.y.z` line, so no change there can state its
version - is a row, not a checker fix.

## Actions taken, each verified

1. **Restarted the overnight loop** (contract §1 item 6): `powershell -NoProfile -File tools/overnight.ps1 -Until 07:00`,
   supervised pid **198252**, log line `begin: until 2026-12-14 07:00, 20 project(s) in scope, 45 min per round, max
   pending 60`. The previous pass died with the session that started it at 02:16 - the same shape the 01:34 and 02:16
   restarts had; a loop started from a cycle's shell does not outlive it unless it is supervised.
2. **Steering**: `python tools/manager.py --say zimage-native --row decide-fate` →
   `{"committed": true, "commit": "a0bc9f7", "pushed": true}`, carrying the staged diff, the refusal text, and the two
   halves named apart.
3. **This note and the state note**, committed before the cycle's last measured action (Q39).

## Not done, and why

- **No row queued.** zimage-native's ledger is `docs/PLAN.json` (no `docs/rows`), its two rows are refused by trees the
  manager may not clear, and adding a third row to a queue that cannot claim anything buys nothing. The version-line row
  is the right next candidate for that project once the trees are cleared by a person or the engine fix lands (Q40).
- **No checker fixed, no gate lowered, no status written, nothing deleted, no round started.**

## Counters that changed

`pending 34 -> 34` on the brief's table was already true before this cycle; harness-lab's row landed at 02:24
(`cfb2f74`) under the previous cycle's fix. The one count this cycle moved is the loop: **dead -> live**.

## Manager cycle 02:44 - overnight loop and its harness-lab driver both dead; nothing mergeable; loop restarted

Measured 02:44-02:45 (free physical 35.21 GiB; commit headroom fine; lock pid 291976 = this loop):

- **Held PRs: 0 mergeable.** first-circle #1 (`needs-human`, `CONFLICTING`, `0.4.0 -> 0.5.0` on a `0.6.0` trunk, Q31
  superseded); lumen #1/#2 (`CONFLICTING`, unlabelled, `0.63.0 -> 0.64.0`, #2 acceptance not run, Q34). Left as-is.
- **Blocked rows are real:** lumen 2 (PR awaiting merge); fc 1 (`c2-4-register-the-export-guard`, main's stale pong pin,
  row 28 `the-pong-pin-names-what-moved` pending). No checker defect proven.
- **No row queued:** the fleet's queues are not dry (harness-lab 33, lumen 12, local-llm-lab 6, iimage 4, fc 2,
  first-circle 1, zimage-native 2), and the one candidate zimage-native's README `Version x.y.z` row cannot be claimed
  until the kept trees are cleared (Q40, a person's).
- **New finding (Q41): the overnight loop restarted at 02:30 died again, taking its harness-lab driver with it.** pid
  198252 and the driver pid 289008 (heartbeat `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i`, started
  02:30:55, `alive: true`) were both gone by 02:45; the store still says `running` with a dead pid (Q33 shape). The 02:44
  scheduled `fleet-round` tick ran zimage-native and refused both rows on the same staged `docs/PLAN.json` (11 s, exit 0).
- **Action:** restarted the overnight loop supervised (`tools/overnight.ps1 -Until 07:00`), after committing this note
  (Q39). Nothing merged, fixed, published, deleted or started by hand.

---

# Manager cycle, 2026-12-14 02:59 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-025938.md`. The earlier sections are read first and not re-derived; this cycle looked
only at what changed since 02:44.

## Measured

| read | result |
|---|---|
| `gh pr list --state open` (first-circle, lumen, iimage, fc) | first-circle **#1** only (`needs-human`, `CONFLICTING`, `DIRTY`, body `version: 0.4.0 -> 0.5.0`, Q31); lumen **#1 and #2** (unlabelled, `CONFLICTING`, prose acceptance, Q34); iimage/fc **none** |
| `plan-status.ps1 -Repo C:/Users/kevin/lumen` | `pending 12 \| running 0 \| done 8 \| blocked 2 of 22`; blocked `0006-lattice`, `0007-retro` (PR awaiting merge - a person's) |
| `plan-status.ps1 -Repo C:/Users/kevin/fc` | `pending 2 \| running 0 \| done 25 \| blocked 1 of 28`; blocked `c2-4-register-the-export-guard` (main's stale pong pin; row 28 `the-pong-pin-names-what-moved` is pending and claimable); `aa-1..aa-5` now recorded done (`ac75b32`) |
| `plan-status.ps1 -Repo C:/Users/kevin/harness-lab` | `pending 33 \| running 1 \| done 13 \| blocked 0 of 47`; `running: the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i (owner w1)`; driver alive **False** (`run-plan.pid` names pid 284620, dead); tree clean at `59566c5` |
| newest harness-lab run `plan-20261214-024701-...log` | `archived: ... the kept tree held 1 commit(s) changing docs/MANAGER-CYCLE-2026-12-14.md, docs/QUESTIONS-..., docs/STATE-..., docs/evidence/..., notes/...` -> commits on `plan-stale/the-drivability-...-20261214-024702`; ends at `brief: ... 02:47:05`, then the driver and loop are gone |
| `logs/overnight-20261214.log` | last line `02:45:56 begin: until 07:00, 20 project(s)`; **no round finished after it**; no `overnight.ps1` process alive (live pids: `nightly.ps1` 292344 + `gates.ps1` 274136 since 02:30, manager-loop 289612, my session) |
| `logs/fleet-round.log` | 02:59:06 scheduled tick ran zimage-native: both rows refused on kept-tree staged `docs/PLAN.json` (Q40), `rounds=1 ran, exit 0` |
| memory | free physical **34.17 GiB**, commit headroom 47.15 GiB - above both stop thresholds |
| scheduled tasks | `omp-fleet-round` Ready, `omp-manager-cycle` Running, `omp-nightly-loop` Ready |

## Decisions

1. **Nothing merged.** first-circle #1 still fails all four clauses (superseded `0.5.0` vs `0.6.0` trunk, `CONFLICTING`,
   red `gates` check, Q31); lumen #1/#2 still `Acceptance result: not run`, now `CONFLICTING` (Q34). Both are Kevin's.
2. **No blocked row is a checker defect.** lumen's two are PR-awaiting-a-person; fc's one names its reproduction
   (`spec/sdk/export-test.mjs` 25/26, `pong.fc` html hash moved) and has queued fix row 28 pending. No reproduction of a
   false block.
3. **The overnight loop is dead again, third time tonight (Q41 recurrence).** Started at 02:45:56 from the 02:44 cycle's
   session, it got as far as starting the harness-lab round at 02:47:01 (which archived a kept tree holding manager note
   edits on `plan-stale/...-024702`), wrote the brief at 02:47:05, and vanished with its driver - leaving
   `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` recorded **running** with a dead driver (Q33/Q41 shape).
   The durable path is the scheduled `omp-fleet-round` tick (observed live at 02:59), which rotates projects; nothing was
   restarted from this session because a restart from a cycle shell has now died three times.
4. **No new row queued.** The one candidate from the record is the Q37 refused-row class (10 harness-lab rows whose
   acceptance already exits 0 at base), which needs a measured preflight acceptance before it is worth a round; with ~2
   minutes left it was not written. Row 48, row 53 and `the-drivability-...` (running, stale) already own the reporting,
   stall and drivability properties.
5. **Nothing deleted, nothing published, no gate lowered, no status written.** The `plan-stale/...-024702` branch and the
   stale `running` row are left in place for Kevin (a manager may not write status or delete a branch).

## Left for Kevin

| item | why it is his |
|---|---|
| first-circle #1, lumen #1/#2 | close/rebase (Q31, Q34) |
| zimage-native `decide-fate`/`port-gaps` kept trees | staged `docs/PLAN.json` refuses every round (Q40); manager may not clear kept trees |
| harness-lab `the-drivability-...` recorded `running` with dead driver, plus `plan-stale/...-024702` branch | stale status is the driver's to write; branch is not the manager's to delete (Q33/Q41) |
| overnight loop dying from a cycle shell (three restarts) | engine/launcher decision: make the overnight loop a scheduled task like `omp-fleet-round`, or detach it from the spawning session (Q41) |
| Q37 refused-row acceptances | whether the manager rewrites them or a row owns the audit |

---

# Manager cycle, 2026-12-14 03:15 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-031521.md`. Only what changed since 02:59 was read.

## Measured

| read | result |
|---|---|
| `gh pr list` (first-circle) | **#1** only: `needs-human`, `CONFLICTING`, body `version: 0.4.0 -> 0.5.0`, Gate result exit 0, Acceptance result exit 0 - but it changes the release version and is superseded against the 0.6.0 trunk (Q31) |
| lumen #1/#2 | unlabelled, `CONFLICTING`, `Acceptance result: not run`, bumps `0.63.0 -> 0.64.0` (Q34) |
| `plan-status.ps1` harness-lab | `pending 33 \| running 1 \| done 13 \| blocked 0 of 47`; running `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` with dead driver pid 284620 (Q33/Q41, stale) |
| `plan-status.ps1` lumen | `pending 12 \| running 0 \| done 8 \| blocked 2 of 22`; blocked 0006/0007 = PR awaiting a person |
| `plan-status.ps1` fc | `pending 2 \| running 0 \| done 25 \| blocked 1 of 28`; blocked `c2-4` = main's stale pong pin, fix row 28 pending/claimable |
| `plan-status.ps1` iimage | `pending 3 \| running 1 \| done 221 \| blocked 0 of 225`; `the-manual-names-the-no-records-card` claimed 03:14:14 (scheduled tick) |
| `plan-status.ps1` first-circle | `pending 1 \| running 0 \| done 6 \| blocked 0 of 7` |
| memory | free physical **33.13 GiB** |
| overnight loop | no live `overnight.ps1`; last line `02:45:56 begin` (third death, Q41) |

## Decisions

1. **Nothing merged.** first-circle #1 meets the two exit-0 lines but changes the release version (`0.4.0 -> 0.5.0`) and is `CONFLICTING`/superseded (Q31); lumen #1/#2 have `Acceptance result: not run` (Q34). All three are Kevin's.
2. **No blocked row is a checker defect** - lumen 2 are PR-awaiting-merge, fc 1 is main's stale pong pin with row 28 pending, harness-lab 0.
3. **Queued row 54** `the-overnight-loop-runs-as-a-scheduled-task` (store sync `{"added":1,"pruned":[]}`, `pending 34 | done 13 | blocked 0 of 48`): Q41's durable fix measured three times tonight - every `overnight.ps1` started from a cycle shell died with it, while the scheduled `omp-fleet-round` tick outlives cycles; `tools/schedule.ps1` gets a third task `omp-overnight-loop` bounded to one night. Acceptance names `tools/test-overnight-task.ps1`, absent at base, so the row is claimable and must go red first.
4. **No round started, nothing published/deleted.** Overnight loop not restarted from this shell (Q41).

## Left for Kevin

- first-circle #1 and lumen #1/#2 (Q31, Q34) - close or rebase.
- zimage-native kept trees with staged `docs/PLAN.json` (Q40).
- harness-lab `the-drivability-...` stale `running` row with dead driver, and `plan-stale/...-024702` branch (Q33/Q41).
- Q41: overnight loop as a scheduled task - now row 54.

---

# Manager cycle, 2026-12-14 03:30 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-033029.md`. Only what changed since 03:15 was read.

## Measured

| read | result |
|---|---|
| `gh pr list --state open` (first-circle, lumen, harness-lab, fc, iimage, plan-loop) | first-circle **#1** only (`needs-human`, `CONFLICTING`, `0.4.0 -> 0.5.0`, Q31); lumen **#1/#2** (unlabelled, `CONFLICTING`, `Acceptance result: not run`, `0.63.0 -> 0.64.0`, Q34); harness-lab, fc, iimage, plan-loop **none** |
| `plan-status.ps1 -Repo C:/Users/kevin/iimage` | `pending 3 \| running 0 \| done 221 \| blocked 1 of 225`; blocked `the-manual-names-the-no-records-card` - timed out after 15 minutes, 1 commit on the branch |
| iimage round log `plan-20261214-031414-the-manual-names-the-no-records-card.log` | scheduled `omp-fleet-round` tick started 03:13:51, claimed iimage at 03:14:02, worker ran 915.3 s, `TIMEOUT ... after 15 minutes, 1 commit(s) on the branch`; kept tree `C:\Users\kevin\iimage-work\the-manual-names-the-no-records-card` holds branch commit `6d5a90a`; iimage master is 1 ahead of origin (`b077dff plan: bookkeeping`) |
| `plan-status.ps1 -Repo C:/Users/kevin/harness-lab` | `pending 36 \| running 0 \| done 13 \| blocked 0 of 49`; `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` is now pending/claimable (the stale running state of 03:15 is gone) |
| `plan-status.ps1` lumen / fc / first-circle | lumen `pending 12 \| done 8 \| blocked 2 of 22` (PR awaiting a person); fc `pending 2 \| done 25 \| blocked 1 of 28` (`c2-4` stale pong pin, row 28 pending); first-circle `pending 1 \| done 6 of 7` |
| memory | free physical **33.73 GiB**, commit headroom **47.89 GiB** - above both stop thresholds |
| scheduled tasks | `omp-fleet-round` **Running**, `omp-manager-cycle` **Running**; `omp-nightly-loop` Ready; `omp-fleet-round` LastRunTime 03:28:36, **LastTaskResult 2147946720 (0x80070020)**; 03:13:51 tick's `logs/fleet-round.lock` still held at 03:31 while its iimage driver pid 285712 was alive |
| overnight loop | dead since 02:45:56 (Q41); last line `begin: until 07:00, 20 project(s) in scope`; scheduled `omp-fleet-round` tick is the live path |

## Decisions

1. **Nothing merged.** first-circle #1 meets both exit-0 lines but changes the release version (`0.4.0 -> 0.5.0`) and is `CONFLICTING`/superseded (Q31). lumen #1/#2 have `Acceptance result: not run` and bump `0.63.0 -> 0.64.0` (Q34). All three remain Kevin's.
2. **No blocked row is a checker defect.** iimage's new block is a real 15-minute timeout (`TIMEOUT ... 1 commit(s) on the branch`, worker still had a wip commit at the deadline), not a false red; lumen's two are PR-awaiting-merge; fc's one is main's stale pong pin with row 28 pending.
3. **Queued row 55** `the-second-tick-refuses-by-name-while-a-round-is-live` (`{"added":1,"pruned":[]}`, `pending 36 | done 13 | blocked 0 of 49`): at 03:28:36 the scheduled `omp-fleet-round` tick fired while the 03:13:51 tick was still running iimage and recorded `0x80070020` (ERROR_SHARING_VIOLATION) - the failure the 62e7c8d lock was meant to replace with an exit-0 refusal by name. `tools/fleet-round.ps1:36` opens `logs/fleet-round.lock` with `FileShare.None`, so `:40`'s `Get-Content` cannot read the holder pid, catches to `holder=0`, assumes stale, and falls through with `$lockHandle` null. Acceptance names `tools/test-fleet-round-lock.ps1` (absent at base).
4. **No round started, nothing published/deleted, no gate lowered.** Overnight loop not restarted from this shell (Q41 / row 54); scheduled tasks are running.

## Left for Kevin

- first-circle #1 and lumen #1/#2 (Q31, Q34) - close or rebase.
- iimage `the-manual-names-the-no-records-card` blocked on timeout, kept tree with `6d5a90a`, and master 1 commit ahead of origin/master.
- zimage-native kept trees with staged `docs/PLAN.json` (Q40).
- Q41: overnight loop as a scheduled task - now row 54; row 55 fixes the fleet-round lock refusal.

## Manager cycle 03:46 - fixed a checker defect: rounds.ps1 skipped first-circle on a stale view (Q42)

- **Measured**: free physical 35.21 GiB, commit headroom ~34 GiB; no round live (no `run-plan.pid`, lock pid 279584 gone);
  overnight loop dead since 02:45:56 (Q41, row 54 pending); scheduled `omp-fleet-round` at 03:43:48 rotated to
  first-circle and printed `skipped - first-circle: no pending row` while `plan-status.ps1 -Repo first-circle` reported
  `pending 1 | done 6 of 7`, next `the-ci-checks-workflow-fails-on-main-too`.
- **Cause (proven reproduction)**: `tools/rounds.ps1` pre-flight read `docs/PLAN.json` first when it exists. first-circle
  carries a tracked generated view from 23:54:49 whose tasks show `pending []`; the store `logs/plan-state.db` holds the
  pending CI row. `Get-PlanStateAfterRound` already preferred the store; the pre-flight did the opposite.
- **Fixed** in `harness-lab` `tools/rounds.ps1`: the store (`docs/rows` + `plan-state.ts dump`) is read first, the
  generated view only when no `docs/rows` exists. The existing `-StopSelfTest` fixtures now carry a stale
  `docs/PLAN.json` (task `done`) written after seeding, so the pre-flight bug fails the self-test.
- **Verified after the last edit**: `powershell -NoProfile -File tools/rounds.ps1 -StopSelfTest` -> PASS (both fixtures
  ran, stopped line named exit 1 and the claimed row; clean fixture finished exit 0); `rounds.ps1 -Only first-circle
  -DryRun` -> `first-circle: 1 pending row(s), trunk main` / `would run`.
- **Held PRs: 0 mergeable.** first-circle #1 meets both exit-0 lines but changes the release version (`0.4.0 -> 0.5.0`)
  and is CONFLICTING/superseded (Q31); lumen #1/#2 are CONFLICTING with `Acceptance result: not run` and bump
  `0.63.0 -> 0.64.0` (Q34). Left for Kevin.
- **Blocked rows are real, not checker defects**: iimage `the-manual-names-the-no-records-card` (15-min timeout, one
  commit `6d5a90a` on its kept branch; master smoke later failed `a_wheel_storm_on_999_slots_keeps_the_loop_and_keeps_what_it_decoded`
  in the 03:29 smoke, recorded, not re-run); lumen 0006/0007 PR-awaiting-merge; fc `c2-4` stale pong pin with row 28
  pending/claimable. No row queued (queue not dry; no round started).
- **Steering**: `first-circle/docs/reviews/fleet-b98ddd1f.md` (`57da358`, pushed).
- **Left for Kevin**: Q31/Q34 held PRs; Q40 zimage-native kept trees; Q41 overnight loop (row 54); Q42 stale
  `docs/PLAN.json` views remain in the repositories (harmless while the store is read first, but the view can be
  regenerated or removed per repo).

## Manager cycle 04:00 - lumen 0012 live, nothing mergeable, no row queued

- **Measured**: free physical 34.52 GiB, commit headroom sufficient; manager lock pid 292436 (this cycle); `logs/fleet-round.lock`
  held by a live round: lumen `0012-incremental`, driver pid 72196, session started 03:58:46. No other project has a live
  `run-plan.pid`.
- **Fleet**: lumen `pending 11 | running 1 | done 8 | blocked 2 of 22` (next `0015-queue`, passed over 2);
  harness-lab `pending 36 | running 0 | done 13 | blocked 0 of 49` (next `the-drivability-...`, 5 passed over);
  fc `pending 2 | running 0 | done 25 | blocked 1 of 28` (next `the-pong-pin-names-what-moved`, row 28);
  iimage `pending 3 | running 0 | done 221 | blocked 1 of 225` (next `a-user-visible-change-updates-the-manual`).
- **Held PRs: 0 merged.** first-circle #1 shows `Gate result: exit 0` and `Acceptance result: exit 0` but bumps
  `0.4.0 -> 0.5.0` (a release version change, forbidden without Kevin) and is CONFLICTING/`needs-human` (Q31).
  lumen #1/#2 are `CONFLICTING`, unlabelled, `Acceptance result: not run`, and bump `0.63.0 -> 0.64.0` (Q34).
  No open PR in iimage, fc, harness-lab or plan-loop.
- **Blocked rows are real, not checker defects**: iimage `the-manual-names-the-no-records-card` (15-min timeout, one
  commit on its kept branch); fc `c2-4` (post-merge `node tools/checks.mjs --strict` red on main's stale pong pin, row 28
  pending); lumen 0006/0007 (PR awaiting merge).
- **No row queued**: harness-lab's queue is not dry (36 pending, positions 51-55 still pending) and no new defect was
  measured this cycle. The overnight loop remains dead (Q41, row 54 pending); not restarted from this shell because three
  restarts from a cycle shell died with it (measured), and the scheduled `omp-fleet-round` ticks are still running.
- **Nothing merged, fixed, published, deleted or started.** Stop-condition note: a round is live on lumen's tree, so
  this cycle touched harness-lab's docs only.

## Manager cycle 04:14 - nothing mergeable, blocked rows real, no row queued

- **Measured**: free physical 34.66 GiB, commit headroom 46.86 GiB; manager pid 286480 (this cycle).
  `logs/fleet-round.lock` is held by a live round: lumen `0012-incremental` (driver pid 72196, session started 03:58:46);
  no other project has a live `run-plan.pid`. There is no `logs/run-plan.pid` in harness-lab.
- **Fleet**: iimage `pending 3 | running 0 | done 221 | blocked 1 of 225` (next `a-user-visible-change-updates-the-manual`);
  first-circle `pending 1 | done 6 of 7`; lumen `pending 11 | running 1 | done 8 | blocked 2 of 22` (next `0015-queue`);
  fc `pending 2 | running 0 | done 25 | blocked 1 of 28` (next `the-pong-pin-names-what-moved`, row 28);
  harness-lab `pending 36 | running 0 | done 13 | blocked 0 of 49` (next `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i`).
- **Held PRs: 0 merged.** first-circle #1 is OPEN, `CONFLICTING`, `needs-human`, files touch `Cargo.toml`, `Cargo.lock`,
  `README.md`, `version.py`, `scripts/gate-m2.ps1`, `src/main.rs`; body shows `Gate result: exit 0` and
  `Acceptance result: exit 0` but bumps `version: 0.4.0 -> 0.5.0 (feature)` - a release version change, forbidden
  without Kevin (Q31). lumen #1/#2 are OPEN unlabelled, `CONFLICTING`, `Acceptance result: not run`, and bump
  `0.63.0 -> 0.64.0` (Q34). No open PR in iimage, fc, harness-lab.
- **Blocked rows are real, not checker defects**: iimage `the-manual-names-the-no-records-card` - row declares
  `budget: 15`, clean tree settled with 1 path and 1 commit on branch `plan/...`, log records `ran 915.3 s at its deadline`
  (the timeout is the row's own band, not a lost flag); fc `c2-4-register-the-export-guard` - post-merge
  `node tools/checks.mjs --strict` red, row 28 `the-pong-pin-names-what-moved` pending/claimable; lumen 0006/0007 await a
  person's PR merge.
- **No row queued**: harness-lab's queue is not dry (36 pending; positions 51-55 from this morning remain pending -
  `the-fleet-forwards-its-per-round-minute-budget`, `the-overnight-loop-uses-the-hand-pinned-project`,
  `the-stall-rule-counts-landed-rows`, `the-overnight-loop-runs-as-a-scheduled-task`,
  `the-second-tick-refuses-by-name-while-a-round-is-live`), and no new defect was measured this cycle. The overnight loop
  is still dead (Q41, row 54 pending); not restarted from this shell (three restarts from a cycle shell died with it);
  the scheduled `omp-fleet-round` ticks continue and are serving lumen.
- **Nothing merged, fixed, published, deleted or started.** Stop-condition note: a round is live on lumen's tree, so this
  cycle touched harness-lab's docs only.

## Manager cycle 04:29 - fc row 28 live, nothing mergeable, blocked rows real, no row queued

- **Measured**: free physical 34.76 GiB; manager pid 62408 (this cycle). `logs/fleet-round.lock` is held by a live
  scheduled round: fc `the-pong-pin-names-what-moved` (row 28), driver pid 291836, claimed 04:28:55, session started.
  No other project has a live `run-plan.pid`.
- **Fleet**: harness-lab `pending 36 | running 0 | done 13 | blocked 0 of 49` (next
  `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i`); lumen `pending 11 | running 0 | done 9 | blocked 2 of 22`;
  iimage `pending 3 | running 0 | done 221 | blocked 1 of 225`; fc `pending 1 | running 1 | done 25 | blocked 1 of 28`;
  first-circle `pending 1 | running 0 | done 6 | blocked 0 of 7`.
- **Held PRs: 0 merged.** first-circle #1 is OPEN, `CONFLICTING`, `needs-human`, `DIRTY`; its body shows both
  `Gate result: exit 0` and `Acceptance result: exit 0` but bumps the release version `0.4.0 -> 0.5.0` on a 0.6.0 trunk
  (Q31). lumen #1/#2 are OPEN, unlabelled, `mergeable UNKNOWN`, `Gate result: exit 0`,
  `Acceptance result: not run (this row names no executable acceptance)` (Q34). No open PR in iimage, fc, harness-lab,
  plan-loop, zimage-native or local-llm-lab.
- **Blocked rows are real, not checker defects**: iimage `the-manual-names-the-no-records-card` (own 15-min band, one
  commit on kept branch); fc `c2-4-register-the-export-guard` (main's stale pong pin; row 28 is running right now);
  lumen 0006/0007 (PR awaiting merge).
- **No row queued**: harness-lab's queue is not dry (36 pending; rows 51-55 still pending), and no new defect was measured
  this cycle. Overnight loop remains dead (Q41, row 54 pending); not restarted from this shell (three restarts from a
  cycle shell died with it).
- **Nothing merged, fixed, published, deleted or started.** A round is live on fc's tree, so this cycle touched
  harness-lab's docs only and committed them immediately (Q39).

## Manager cycle 04:44 - fc row 28 landed, c2-4 still blocked on main's CRLF checkout, steering left

- **Measured**: free physical 35.13 GiB, commit headroom 45.92 GiB; manager pid 292388 (this cycle). A scheduled
  `omp-fleet-round` tick was running fc row 28 `the-pong-pin-names-what-moved` (driver pid 291836, 04:28:55-04:46:18,
  1045 s), so the cycle waited for the round to finish before touching anything.
- **Fleet after the round** (`plan-status.ps1`): fc `pending 2 | running 0 | done 26 | blocked 1 of 29`, next
  `the-export-normalizes-page-line-endings`; lumen `pending 11 | done 9 | blocked 2 of 22`; harness-lab `pending 36 |
  done 13 | blocked 0 of 49`; iimage `pending 3 | done 221 | blocked 1 of 225`; first-circle `pending 1 | done 6 of 7`.
- **Held PRs: 0 mergeable.** first-circle #1 `CONFLICTING`/`needs-human`/0.4.0->0.5.0 (Q31); lumen #1/#2
  `CONFLICTING`, unlabelled, `Acceptance result: not run`/0.63.0->0.64.0 (Q34). No open PR in iimage, fc, harness-lab.
- **fc row 28 landed** at 04:41 (merge `f533527`, main `25d7b48`), master smoke green: `node tools/checks.mjs --strict`
  **38 passed / 0 failed of 38** in ~2.5 min (gate-master 04:43:39). The worker's evidence proved the red was main's
  stale CRLF `index.html` (i/lf w/crlf, `core.autocrlf=true`), not the pin, and filed the fix row
  `the-export-normalizes-page-line-endings` (position 29, pending/claimable).
- **c2-4 is NOT unblocked yet (Q43)**: `node spec/sdk/export-test.mjs` on main still prints **25/26**
  (`examples/pong.fc: html hash moved (10391 bytes, pinned 10292)`, 4.2 s). c2-4 registers `sdk-export` into the
  aggregate gate, so resetting it to pending now would repeat the post-merge red. Block stands until the fix row lands
  and export-test is 26/26 on main; then `plan-status.ps1 -Set c2-4-register-the-export-guard -Status pending`
  (Q35/Q43).
- **No other blocked row is a checker defect**: iimage `the-manual-names-the-no-records-card` (own 15-min band);
  lumen 0006/0007 (PR awaiting merge).
- **No row queued**: harness-lab has 36 pending (rows 51-55 still pending) and the fix row the fc round needed was
  already filed by its worker.
- **Steering**: `python tools/manager.py --say fc --row c2-4-register-the-export-guard` ->
  `fc/docs/reviews/c2-4-register-the-export-guard-61bd3ddd.md`, `{"committed": true, "commit": "9460e8e", "pushed": true}`.
- **Left for Kevin**: first-circle #1 and lumen #1/#2 (Q31, Q34); iimage timeout row; zimage-native kept trees (Q40);
  overnight loop dead (Q41, row 54); Q42 stale tracked `docs/PLAN.json` views.
- **Nothing merged, fixed, published, deleted or started.** Committed immediately so no round sees a dirty tree (Q39).

## Manager cycle 05:00 - nothing mergeable, local-llm-lab rounds blocked by untracked files (Q44)

- **Held PRs: 0 mergeable.** first-circle #1 (`DIRTY`, `needs-human`, both exit 0 lines but `0.4.0 -> 0.5.0` release
  version bump, Q31); lumen #1/#2 (`DIRTY`, unlabelled, `Acceptance result: not run`, `0.63.0 -> 0.64.0`, Q34). No open
  PR in iimage, fc, harness-lab, plan-loop. Nothing merged.
- **Blocked rows are real**: iimage `the-manual-names-the-no-records-card` (own 15-min budget timeout); lumen 0006/0007
  (PR awaiting merge); fc `c2-4` (main's CRLF checkout, Q43; fix row 29 pending/claimable). harness-lab 0 blocked. No
  checker defect proven.
- **New finding (Q44): local-llm-lab's 04:59:05 scheduled round refused in 8 s** with `stopped before starting: the
  working tree is not clean` because of three untracked files dated 2026-12-11/12:
  `instruments/knowledge-deep-mirror/knowledge-deep-corpus-20261010.json` (391K),
  `results/matched-probe-2026-12-12.jsonl` (1.9K), `results/matched-probe2-2026-12-12.jsonl` (2.0K). Not a manager's
  to delete or commit (not created here); left for Kevin to commit or gitignore. local-llm-lab `pending 6 | running 0 |
  done 10 | blocked 0 of 16`.
- **Fleet measured**: free physical 35.58 GiB / commit headroom 45.20 GiB; iimage `pending 3 | done 221 | blocked 1`;
  first-circle `pending 1 | done 6 | blocked 0`; lumen `pending 11 | done 9 | blocked 2`; fc `pending 2 | done 26 |
  blocked 1`; harness-lab `pending 36 | done 13 | blocked 0`; `logs/fleet-round.lock` holds dead pid 288912 (stale,
  takeover works); no live round; overnight loop dead (Q41, row 54 pending).
- **No row queued** (harness-lab queue not dry: 36 pending, rows 51-55 still pending), no fix, no steering, nothing
  published/deleted/started. Left for Kevin: Q31/Q34 PRs, iimage timeout row, Q40 zimage-native kept trees, Q41/Q54
  overnight task, Q42 stale views, Q43 fc c2-4, Q44 local-llm-lab untracked files.
- Committed immediately so no round sees a dirty tree (Q39).

## Manager cycle 05:14 - live harness-lab round (stop condition), nothing mergeable, no new defect

- **Stop condition hit:** a scheduled `omp-fleet-round` tick started at 05:13:40 and is writing the harness-lab
  tree right now: driver pid 291868 (session started 05:13:44) running row
  `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` (size small, owner w1), after the empty kept
  worktree was reclaimed. `logs/run-plan.pid` = 291868, alive. Per the contract no work was started on that tree
  and no round was launched; only this note and the state-note line were written, and committed immediately (Q39).
- **Held PRs: 0 mergeable.** first-circle #1 `CONFLICTING`, `needs-human`, `Gate result: exit 0` +
  `Acceptance result: exit 0` but `0.4.0 -> 0.5.0` release-version bump (Q31); lumen #1/#2 `CONFLICTING`,
  unlabelled, `Acceptance result: not run`, `0.63.0 -> 0.64.0` (Q34). No open PR in fc, iimage, harness-lab,
  plan-loop, local-llm-lab. Nothing merged.
- **Fleet** (`plan-status.ps1`): iimage `pending 3 | done 221 | blocked 1 of 225`; fc `pending 2 | done 26 |
  blocked 1 of 29` (next `the-export-normalizes-page-line-endings`); lumen `pending 11 | done 9 | blocked 2 of 22`;
  harness-lab `pending 35 | running 1 | done 13 | blocked 0 of 49`; local-llm-lab `pending 6 | done 10 | blocked 0
  of 16`. Free physical 33.32 GiB (Win32_OperatingSystem 33322728 KB) at 05:14.
- **Blocked rows real, no checker defect proven:** iimage `the-manual-names-the-no-records-card` (own 15-min band);
  lumen 0006/0007 (PR awaiting merge); fc `c2-4` (main's CRLF checkout, Q43; fix row 29 pending). local-llm-lab's
  three untracked files still block its rounds (Q44, left for Kevin).
- **No row queued** (harness-lab queue not dry: 35 pending + rows 51-55 still pending; queue tree is live anyway).
  Overnight loop remains dead (Q41, row 54 pending); scheduled `omp-fleet-round` ticks continue.
- Nothing merged, fixed, published, deleted or started. Left for Kevin: Q31/Q34 PRs, Q40 zimage-native kept trees,
  Q41/Q54 overnight task, Q42 stale views, Q43 fc c2-4, Q44 local-llm-lab untracked files.

## Manager cycle 05:30 - 05:13 round landed, nothing mergeable, blocked rows real, no row queued

Brief: `logs/manager-brief-20261214-052942.md` (1 of 1, budget 10 min). Earlier sections were read and not re-derived.

- **Measured (05:30):** free physical 35.55 GiB; no round live (`logs/fleet-round.lock` pid 292848 dead; the 05:29:18
  scheduled tick ended `exit 0 after 13 s`); overnight loop still dead since 02:45:56 (Q41, row 54 pending);
  scheduled `omp-fleet-round` task Ready, last run 05:28:36, result 0.
- **Since 05:14:** the 05:13:40 harness-lab round landed `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i`
  (merge `bcd1628`, commit `6c4e84d`, master smoke `check-docs` exit 0); worker filed
  `the-fleet-sees-a-row-its-view-hides` (now next, claimable). Harness-lab `pending 35 | running 0 | done 14 | blocked 0
  of 49`. The 05:29 scheduled tick rotated to zimage-native and refused both rows on the staged `docs/PLAN.json` in
  their kept trees (Q40; `exit 0`, reported `ran - zimage-native: round finished, exit 0`).
- **Held PRs: 0 mergeable.** first-circle #1 `CONFLICTING`, `needs-human`, `Gate result: exit 0` + `Acceptance result:
  exit 0` but `version: 0.4.0 -> 0.5.0 (feature)` (release version, forbidden without Kevin; superseded on the 0.6.0
  trunk, Q31). lumen #1/#2 `CONFLICTING`, unlabelled, body does **not** contain `Acceptance result: exit 0`
  (`not run`), `0.63.0 -> 0.64.0` (Q34). No open PR in iimage, fc, harness-lab, plan-loop, local-llm-lab. Nothing merged.
- **Fleet** (`plan-status.ps1`): iimage `pending 3 | running 0 | done 221 | blocked 1 of 225` (blocked
  `the-manual-names-the-no-records-card`, own 15-min timeout, 1 commit on branch); lumen `pending 11 | running 0 |
  done 9 | blocked 2 of 22` (0006/0007 PR awaiting a person); fc `pending 2 | running 0 | done 26 | blocked 1 of 29`
  (next `the-export-normalizes-page-line-endings`; blocked `c2-4` on main's CRLF checkout, Q43); harness-lab
  `pending 35 | done 14 | blocked 0 of 49`; first-circle `pending 1 | done 6 of 7`.
- **Step 2:** no blocked row is a proven checker defect (iimage timeout real; lumen PR-awaiting-merge real; fc `c2-4`
  reproduced as main's CRLF checkout with fix row 29 pending). No checker touched.
- **Step 3:** no row queued - harness-lab's queue is not dry (35 pending; 51-55 still pending: minutes forwarding, hand
  pinned project, stall rule, overnight scheduled task, second-tick lock refusal) and no new defect was measured.
- Nothing merged, fixed, published, deleted, started or steered. Notes committed immediately (Q39).
- Left for Kevin: Q31/Q34 held PRs, Q40 zimage-native kept trees, Q41/row 54 overnight scheduled task, Q42 stale views,
  Q43 fc c2-4 (row 29 pending), Q44 local-llm-lab untracked files.

## Manager cycle 05:44 - live iimage round, nothing mergeable, blocked rows real, no row queued

Brief: `logs/manager-brief-20261214-054443.md` (1 of 1, budget 10 min). Earlier sections were read and not re-derived.

- **Measured (05:45-05:52):** free physical **35.03 GiB** (36734768 KB); no harness-lab round writing this tree
  (`logs/fleet-round.lock` stale pid, `logs/run-plan.pid` absent here); a scheduled `omp-fleet-round` tick started
  05:43:40 and is running **iimage** row `a-user-visible-change-updates-the-manual` (driver pid 46360, session started
  05:43:44) - another tree, so harness-lab notes only and committed immediately (Q39). The 05:29 tick rotated to
  zimage-native and again refused **both** rows on the kept trees' staged `docs/PLAN.json` (`decide-fate`,
  `port-gaps`; both `M  docs/PLAN.json` verified by `git status`), Q40 recurring; `rounds=0 done=0 minutes=0.1`,
  reported `round finished, exit 0`. Overnight loop still dead since 02:45:56 (Q41, row 54 pending).
- **Held PRs: 0 mergeable.** first-circle #1 `CONFLICTING`, `needs-human`, `Gate result: exit 0` +
  `Acceptance result: exit 0`, `version: 0.4.0 -> 0.5.0 (feature)` - release version, forbidden without Kevin (Q31);
  lumen #1/#2 `CONFLICTING`, unlabelled, `Gate result: exit 0` but `Acceptance result: exit 0` absent, `version:
  0.63.0 -> 0.64.0 (feature)` (Q34). Nothing merged.
- **Fleet** (`plan-status.ps1 -Repo`): iimage `pending 2 | running 1 | done 221 | blocked 1 of 225` (blocked
  `the-manual-names-the-no-records-card`, own 15-min timeout, real); fc `pending 2 | done 26 | blocked 1 of 29`
  (blocked `c2-4`, merge broke `node tools/checks.mjs --strict`, fix row `the-export-normalizes-page-line-endings`
  next/claimable, Q43); lumen `pending 11 | done 9 | blocked 2 of 22` (0006/0007 PR awaiting a person); harness-lab
  `pending 35 | done 14 | blocked 0 of 49` (next `the-fleet-sees-a-row-its-view-hides`); first-circle `pending 1 |
  done 6 | blocked 0 of 7`; zimage-native `pending 2 | done 0 | blocked 0 of 2`.
- **Step 2:** no blocked row is a proven checker defect (iimage timeout real; lumen PR-awaiting-merge real; fc `c2-4`
  a genuine red merge with its fix row pending). No checker touched.
- **Step 3:** no row queued - harness-lab queue not dry (35 pending, rows 51-55 still pending) and the new measured
  defect (Q40 kept-tree ledger write in plan-loop's driver) belongs to plan-loop, which has no ledger/queue; left for
  Kevin in Q40.
- Nothing merged, fixed, published, deleted, started or steered. Left for Kevin: Q31/Q34 held PRs, Q40 zimage-native
  kept trees + engine verdict write, Q41/row 54 overnight task, Q42 stale views, Q43 fc c2-4, Q44 local-llm-lab
  untracked files. Notes committed immediately (Q39).

## Manager cycle 05:59 - live iimage round, nothing mergeable, blocked rows real, no row queued

Brief: `logs/manager-brief-20261214-055938.md` (1 of 1, budget 10 min). Earlier sections were read and not re-derived.

- **Measured (05:59-06:02):** free physical **34.46 GiB**, commit headroom 46.89 GiB. A scheduled `omp-fleet-round`
  tick started 05:43:40 and is still running **iimage** row `a-user-visible-change-updates-the-manual` (driver pid
  46360 alive, budget 60 min, cargo/rustc running at 05:59:49); that is another tree, so harness-lab notes only and
  committed immediately (Q39). `logs/fleet-round.lock` held by the live round. Overnight loop still dead since
  02:45:56 (Q41, row 54 pending).
- **Held PRs: 0 mergeable.** first-circle #1 `CONFLICTING`, `needs-human`, `Gate result: exit 0` + `Acceptance result:
  exit 0`, `version: 0.4.0 -> 0.5.0` (release version, forbidden without Kevin, Q31); lumen #1/#2 `CONFLICTING`,
  unlabelled, `Acceptance result: exit 0` absent, `0.63.0 -> 0.64.0` (Q34). No open PR in iimage, fc, harness-lab.
  Nothing merged.
- **Fleet** (`plan-status.ps1 -Repo`): iimage `pending 2 | running 1 | done 221 | blocked 1 of 225`; first-circle
  `pending 1 | done 6 | blocked 0 of 7`; lumen `pending 11 | done 9 | blocked 2 of 22`; fc `pending 2 | done 26 |
  blocked 1 of 29` (next `the-export-normalizes-page-line-endings`); harness-lab `pending 35 | done 14 | blocked 0 of
  49`; zimage-native `pending 2 | done 0 of 2`; local-llm-lab `pending 6 | done 10 | blocked 0 of 16`.
- **Step 2:** no blocked row is a proven checker defect. iimage `the-manual-names-the-no-records-card` declares
  `size: small, budget: 15` and its log records a real 915.3 s timeout with 1 commit on the branch; lumen 0006/0007
  are PR-awaiting-merge; fc `c2-4` is the genuine red merge with fix row 29 pending (Q43). No checker touched.
- **Step 3:** no row queued - harness-lab queue not dry (35 pending; rows 51-55 still pending) and no new defect
  measured; Q40 (plan-loop driver writes staged `docs/PLAN.json` into kept trees) belongs to plan-loop, which has no
  queue.
- Nothing merged, fixed, published, deleted, started or steered.
- Left for Kevin: Q31/Q34 held PRs, Q40 zimage-native kept trees + engine verdict write, Q41/row 54 overnight
  scheduled task, Q42 stale views, Q43 fc c2-4, Q44 local-llm-lab untracked files.

## Manager cycle 06:15 - live iimage round holds the fleet lock, nothing mergeable, no row queued

Brief: `logs/manager-brief-20261214-061446.md` (1 of 1, budget 10 min). Earlier sections were read and not re-derived.

- **Measured (06:14-06:17):** free physical **34.73 GiB**, commit headroom **78.96 GiB**. The iimage round started
  05:43:40 is still live (driver pid 46360 alive, `logs/fleet-round.lock` held by it) on row
  `a-user-visible-change-updates-the-manual`; different tree, so harness-lab notes only and committed immediately
  (Q39). `logs/manager.pid` holds this cycle's launcher pid 185364.
- **Held PRs: 0 mergeable.** first-circle #1 `CONFLICTING`, `needs-human`, body shows `Gate result: exit 0` and
  `Acceptance result: exit 0` but `version: 0.4.0 -> 0.5.0` (release version change, forbidden without Kevin, Q31);
  lumen #1/#2 `CONFLICTING`, unlabelled, `Gate result: exit 0`, `Acceptance result: not run`, `0.63.0 -> 0.64.0`
  (Q34). No open PR in iimage, fc, harness-lab. Nothing merged.
- **Fleet** (`plan-status.ps1 -Repo`): iimage `pending 2 | running 1 | done 221 | blocked 1 of 225`; first-circle
  `pending 1 | done 6 | blocked 0 of 7`; lumen `pending 11 | done 9 | blocked 2 of 22` (0006/0007 PR awaiting a
  person); fc `pending 2 | done 26 | blocked 1 of 29` (blocked `c2-4`, next `the-export-normalizes-page-line-endings`,
  Q43); harness-lab `pending 35 | done 14 | blocked 0 of 49` (next `the-fleet-sees-a-row-its-view-hides`); zimage-native
  `pending 2 | done 0 of 2`; local-llm-lab `pending 6 | done 10 | blocked 0 of 16` (Q44 untracked files).
- **Step 2:** no blocked row is a proven checker defect (iimage row timed out at its own 15-min budget; lumen rows are
  PR-awaiting-merge; fc `c2-4` is a genuine red merge with its fix row pending). No checker touched.
- **Step 3:** no row queued - harness-lab queue not dry (35 pending, rows 51-55 still pending) and no new defect
  measured; Q40/Q41/Q44 are engine or person-owned and already recorded.
- Nothing merged, fixed, published, deleted, started or steered. Left for Kevin: Q31/Q34 held PRs, Q40 zimage-native
  kept trees + engine verdict write, Q41/row 54 overnight scheduled task, Q42 stale views, Q43 fc c2-4, Q44
  local-llm-lab untracked files. Notes committed immediately (Q39).

## Manager cycle 06:29 - iimage PR #27 merged (both gates exit 0, no version bump), row recorded done

Brief: `logs/manager-brief-20261214-062948.md` (1 of 1, budget 10 min).

- **Measured (06:29-06:33):** free physical **34.48 GiB**, commit headroom **46.74 GiB**; no round live
  (`logs/run-plan.pid` absent, `logs/fleet-round.lock` empty); WSL not running. `logs/manager.pid` 291464 is this
  cycle's launcher.
- **Merged iimage PR #27** (`a-user-visible-change-updates-the-manual`) as merge commit
  **`28c874c7e40fdd433a702dc06d26af304c59af43`**, `MERGEABLE`/`CLEAN`. Checked per contract:
  - body carried `Gate result: exit 0` and `Acceptance result: exit 0` (both `cargo test -- --test-threads=1`),
    and `version: nothing to bump`;
  - files touched: `scripts/run-plan.ps1`, `scripts/test-plan-dispatch.ps1`,
    `docs/evidence/a-user-visible-change-updates-the-manual.md`, and two worker notes under `notes/` - no
    `AGENTS.md`, no licence, no visibility change, no release version;
  - safe because the change adds the manual rule to the worker brief and a landing-review check
    (`Get-ManualReview`) that refuses a `src/view.rs`/`src/cli.rs`/`src/process.rs` change without
    `docs/user-manual.md` unless the note says `no user-visible change`, with 13 new dispatch checks passing
    (680/680 in the PR's evidence); it only tightens the judge, touches no product source.
  - row recorded by the driver's own command: `scripts/plan-status.ps1 -Finish
    a-user-visible-change-updates-the-manual -Commit 28c874c7e` -> `recorded ... done at 28c874c7e`.
- **Held: first-circle #1** (`needs-human`, `CONFLICTING`, version `0.4.0 -> 0.5.0`): release version change,
  forbidden without Kevin (Q31). Left.
- **Blocked rows real, no checker defect:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout;
  now `pending 2 | done 222 | blocked 1 of 225`, next `the-landing-scope-reads-the-branch-row-spec`); lumen
  0006/0007 PR-awaiting-merge; fc `c2-4` main's CRLF pong pin (fix row 29 pending, Q43). No fix attempted.
- **No row queued:** existing queues are not dry (harness-lab 35 pending; rows 51-55 pending) and no new defect
  was measured.
- WSL idle and already stopped; overnight loop still dead since 02:45:56 (Q41, row 54 pending), left for Kevin
  rather than restarted from this cycle shell. Nothing published, deleted or started.

## Manager cycle 06:44 - first-circle PR #5 held (version bump 0.6.0 -> 0.6.1), lumen 0013 live, nothing merged

Brief: `logs/manager-brief-20261214-064443.md` (1 of 1, budget 10 min).

- **Measured (06:44-06:50):** free physical **35.13 GiB**, commit headroom **45.76 GiB**; WSL not running
  (`wsl -l --running`: none); `logs/manager.pid` 59292 is this cycle's launcher. A lumen round is live:
  `0013-artists` claimed 06:43:46, driver pid 38440 (`logs/run-plan.pid`), so harness-lab notes only, committed
  immediately (Q39).
- **Held PRs: 0 merged.**
  - **first-circle #5** (`the-ci-checks-workflow-fails-on-main-too`) is NEW: `MERGEABLE`/`CLEAN`,
    `needs-human`, both checks-workflow CI runs `SUCCESS`, body carries `Gate result: exit 0` and
    `Acceptance result: exit 0`. Files: `.github/workflows/checks.yml`, `scripts/gate-ci.ps1`,
    `scripts/gate-m4.ps1`, `scripts/gates.ps1`, the row spec, the evidence file, two worker notes - and the
    driver's own **version bump `0.6.0 -> 0.6.1`** (`Cargo.toml`, `Cargo.lock`, `README.md`, `version.py`).
    A release-version change is forbidden to the manager (MANAGER-CYCLE.md rule 4), so it is left held for
    Kevin (Q45). Steering left at `first-circle/docs/reviews/the-ci-checks-workflow-fails-on-main-too-717eafb5.md`
    (`a0ba741`, pushed).
  - **first-circle #1** still `CONFLICTING`/`needs-human`, `0.4.0 -> 0.5.0` (Q31). **lumen #1/#2** still
    `CONFLICTING`, unlabelled, `Acceptance result: not run`, `0.63.0 -> 0.64.0` (Q34). No open PR in iimage, fc,
    harness-lab or plan-loop.
- **Blocked rows real, no checker defect:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout,
  1 commit on branch); first-circle `the-ci-checks-workflow-fails-on-main-too` (PR #5 awaiting merge); lumen
  0006/0007 (PR awaiting merge); fc `c2-4` (main's CRLF pong pin, fix row 29 pending/claimable, Q43). No fix
  attempted.
- **Fleet:** iimage `pending 2 | done 222 | blocked 1 of 225`; first-circle `pending 0 | done 6 | blocked 1 of 7`;
  lumen `pending 10 | running 1 | done 9 | blocked 2 of 22`; fc `pending 2 | done 26 | blocked 1 of 29`;
  harness-lab `pending 35 | done 14 | blocked 0 of 49`; local-llm-lab `pending 6 | done 10 | blocked 0 of 16`
  (Q44 untracked files).
- **No row queued:** queues are not dry (harness-lab 35 pending; rows 51-55 pending), no new defect measured;
  Q45 records the PR #5 version-bump policy question for Kevin.
- Overnight loop still dead since 02:45:56 (Q41, row 54 pending); left for Kevin rather than restarted from this
  cycle shell. Nothing merged, fixed, published, deleted, started or queued.

## Manager cycle 07:00 - nothing mergeable, fc row 29 live, no new defect

Brief: `logs/manager-brief-20261214-065943.md` (1 of 1, budget 10 min).

- **Measured (07:00-07:05):** free physical **35.19 GiB** (36,901,264 KiB free of 66,538,236), WSL stopped
  (`wsl -l --running`: none), `logs/run-plan.pid` absent, `logs/fleet-round.lock` held by a live fleet process
  (lock busy), and a **fc round is live**: `the-export-normalizes-page-line-endings` (row 29, small, budget 25 min,
  brief 06:58:57, fc `pending 1 | running 1 | done 26 | blocked 1 of 29`). Harness-lab notes only; committed
  immediately (Q39).
- **Held PRs: 0 merged.**
  - **first-circle #5** (`the-ci-checks-workflow-fails-on-main-too`) still `MERGEABLE`, `needs-human`, body shows
    `Gate result: exit 0` and `Acceptance result: exit 0` - left because it carries the driver's `0.6.0 -> 0.6.1`
    version bump (`Cargo.toml`, `Cargo.lock`, `README.md`, `version.py`), forbidden to merge without Kevin per
    MANAGER-CYCLE.md rule 4 (Q45, same reading as Q31/Q34).
  - **first-circle #1** (Q31) and **lumen #1/#2** (Q34, `Acceptance result: not run`, both `CONFLICTING`) still
    held. No open PR in iimage (PR #27 merged 06:29 at `28c874c7e`), fc, harness-lab or plan-loop.
- **Blocked rows real, no checker defect:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout,
  1 commit); first-circle `the-ci-checks-workflow-fails-on-main-too` (PR #5 awaiting merge); lumen 0006/0007
  (PR awaiting merge); fc `c2-4` (main's CRLF pong pin, fix row 29 now running, Q43). Harness-lab `pending 35 |
  done 15 | blocked 0 of 50`, next `the-landing-scope-reads-the-branch-row-spec`; iimage `pending 2 | done 222 |
  blocked 1 of 225`; local-llm-lab 6 pending still blocked by untracked files (Q44); zimage-native 2 pending still
  refused on kept-tree `M docs/PLAN.json` (Q40).
- **Step 2:** no blocked row is a proven checker defect. No fix attempted.
- **Step 3:** no row queued - harness-lab queue is not dry (35 pending; rows 51-55 unreviewed) and no new defect
  was measured; Q40/Q41/Q44/Q45 are engine or person-owned and recorded.
- Overnight loop dead since 02:45:56 (Q41, row 54 pending); left for Kevin rather than restarted from this cycle
  shell (it died within minutes of two prior cycle-shell restarts). Nothing merged, fixed, published, deleted,
  started or steered.

---

# Manager cycle, 2026-12-14 07:14 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-071440.md`. Prior sections read and not re-derived. This cycle found and fixed the
first checker defect of the morning.

## Measured

| read | result |
|---|---|
| `gh pr list` first-circle | **#1** (`CONFLICTING`/`DIRTY`, `needs-human`, 0.4.0->0.5.0, Q31) and **#5** (`MERGEABLE`/`CLEAN`, `needs-human`, 0.6.0->0.6.1, Q45) - neither mergeable under rule 4 |
| `gh pr list` lumen / others | lumen #1/#2 still held (Q34); no open PR in iimage, fc, harness-lab, local-llm-lab, plan-loop, zimage-native |
| `plan-status.ps1` fc | `pending 1 | running 0 | done 26 | blocked 2 of 29`; **the-export-normalizes-page-line-endings** blocked `node tools/checks.mjs --strict failed` |
| `logs/gate-the-export-normalizes-page-line-endings-20261214-070632-305.txt` | `37 passed - 1 failed of 38`; the only failure is **release-check**: `the newest published release could be read ... GitHub answered 403` |
| `curl api.github.com/.../releases/latest` | **403** `API rate limit exceeded` (unauthenticated 60/hr per IP); `gh api repos/kevinelong/fc-releases/releases/latest` -> `v1.0.3-4` |
| fc row 29 log | worker committed `c689bfb` (`sdk/export.mjs` normalizes line endings), verified `export-test.mjs` 26/26 on LF and CRLF; `exit=1` in the driver only on the gate's release-check |
| other blocked rows | iimage timeout (real), lumen 0006/0007 PR-awaiting-merge, fc `c2-4` Q43 - all real |
| memory | free 35.79 GiB, commit headroom 34.59 GiB; no round live; WSL stopped; overnight loop dead since 02:45:56 (Q41) |

## Decision - checker defect fixed in fc (`3a24972`, pushed)

`tools/release-check.mjs` fetched api.github.com with **no token**, so the shared IP's 60/hr limit produced the 403 that
failed a green branch's gate ("a transient network answer" in `MANAGER-CYCLE.md` rule 3). Fixed: send `Authorization:
Bearer` from `GITHUB_TOKEN`/`GH_TOKEN`, else `gh auth token`, and honour `FC_RELEASE_API_BASE` for a test server.
Added `tools/release-check-test.mjs`: local server answers 403 without the token, 200 with it; fixed path **9/9 exit 0**,
unauthenticated path **7/8 exit 1** (`2/2 cases pass`). Real `node tools/release-check.mjs` now 9/9 (token via `gh`).

The blocked row `the-export-normalizes-page-line-endings` was set back to **pending** with that evidence
(branch `c689bfb` left in place). fc is now `pending 2 | done 26 | blocked 1 of 29`, next `the-export-normalizes-page-line-endings`.

## What was not done

- Nothing merged: first-circle #5 changes `0.6.0 -> 0.6.1` (release version, Q45); #1 and lumen #1/#2 unchanged.
- No new row queued (harness-lab queue not dry; rows 51-55 pending).
- No live round started; nothing published/deleted; WSL stopped.

## Left for Kevin

Same list as 06:44: first-circle #1 (close, Q31) and #5 (Q45), lumen #1/#2 (Q34), iimage timeout row,
fc `c2-4` after the export rows land (Q43/Q35), overnight loop dead since 02:45:56 (Q41, row 54 pending), lumen main
carries an uncommitted `M Cargo.lock` from the 06:43 round.

## Manager cycle 07:29 - live harness-lab round, nothing mergeable, brief's held-list bug measured (Q47)

- **Held PRs: 0 merged.** first-circle #5 (`MERGEABLE`/`CLEAN`, body `Gate result: exit 0` + `Acceptance result: exit 0`)
  bumps `0.6.0 -> 0.6.1` in `Cargo.toml`/`Cargo.lock`/`README.md`/`version.py` - a release-version change the manager
  may not merge (Q45). first-circle #1 (`CONFLICTING`, 0.4.0->0.5.0, Q31); lumen #1/#2 (`CONFLICTING`, acceptance not
  run, 0.63.0->0.64.0, Q34). No open PR in iimage, fc, harness-lab.
- **Blocked rows are real:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout, 1 commit on branch);
  first-circle #5 (PR awaiting merge); lumen 0006/0007 (PR awaiting merge); fc `c2-4` (main's CRLF export hash, fix
  row 29 pending/claimable, Q43). No checker defect.
- **Stop condition:** the 07:28:55 scheduled tick started harness-lab row `the-fleet-sees-a-row-its-view-hides` (driver
  pid 16072, session live, holds `logs/fleet-round.lock`), so no tree change beyond notes and no row queued. Steering to
  row 36 was refused by `tools/manager.py` because that round is live.
- **Finding (Q47):** the brief our own launcher wrote at 07:29:43 rendered `held pull requests (needs-human):
  #System.Object[] System.Object[] (kevinelong/first-circle)`. Reproduced against live first-circle in PowerShell 5.1:
  `ConvertFrom-Json` returns a JSON array as ONE pipeline object, so `@($raw | ConvertFrom-Json)` is a one-element
  array whose element is the whole `Object[]`; `foreach ($pr in $list)` binds `$pr` to the array and member enumeration
  makes `number=[5 1]`, `title=[both titles]`, `labels=[both]`. Row 36 `the-manager-counts-a-pull-request-nobody-labelled`
  already owns `tools/manager-loop.ps1` + `tools/test-manager-loop.ps1`, so no duplicate row was queued; its fixture
  must answer a two-PR array (one labelled, one not) or the single-PR case passes vacuously.
- **Measured:** free physical 35.14 GiB / headroom 45.71 GiB; WSL stopped; overnight loop dead since 02:45:56
  (Q41, row 54 pending). Fleet: harness-lab `pending 34 | running 1 | done 14 | blocked 0 of 49`; iimage `pending 2 |
  done 222 | blocked 1 of 225`; first-circle `pending 0 | done 6 | blocked 1 of 7`; lumen `pending 10 | done 10 |
  blocked 2 of 22`; fc `pending 2 | done 26 | blocked 1 of 29`. Nothing merged, fixed, published, deleted, queued or
  started; notes committed immediately (Q39).

## Manager cycle 07:44 - no round live, nothing mergeable, steering left for row 36 (Q47)

- **Measured:** free physical 35.77 GiB; `logs/fleet-round.lock` held dead pid 291424 (the 07:44:03 scheduled tick ended
  after 11 s on zimage-native - both rows refused on kept-tree staged `docs/PLAN.json`, Q40, unchanged since 12-13);
  no other live round or driver. WSL not running. Scheduled tasks `omp-fleet-round` Ready, `omp-manager-cycle` Running.
  The overnight loop is past its 07:00 end and no longer running (Q41/row 54 remain open for the next night).
- **Held PRs: 0 merged.** first-circle #5 (`MERGEABLE`/`CLEAN`, both `exit 0` lines) bumps `0.6.0 -> 0.6.1`
  (`Cargo.toml`, `Cargo.lock`, `README.md`, `version.py`) - forbidden release-version change (Q45); first-circle #1
  `CONFLICTING`, `0.4.0 -> 0.5.0` (Q31); lumen #1/#2 `CONFLICTING`, `Acceptance result: not run`, `0.63.0 -> 0.64.0`
  (Q34). No open PR in iimage, fc, harness-lab.
- **Blocked rows are real:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout, 1 commit on branch);
  first-circle PR #5 awaiting merge; lumen 0006/0007 PR-awaiting-merge; fc `c2-4` (main's CRLF export hash, fix rows
  pending/claimable). No checker defect among them.
- **Steering left for row 36** `the-manager-counts-a-pull-request-nobody-labelled` (next claimable in harness-lab;
  `61eecb5`, pushed): carries Q47's exact reproduction and the requirement that `tools/test-manager-loop.ps1`'s
  stand-in `gh` answers a **two-PR array** (one needs-human, one not), because a single-PR fixture passes vacuously.
- Fleet: harness-lab `pending 34 | running 0 | done 15 | blocked 0 of 49`; iimage `pending 2 | done 222 | blocked 1
  of 225`; first-circle `pending 0 | done 6 | blocked 1 of 7`; lumen `pending 10 | done 10 | blocked 2 of 22`;
  fc `pending 2 | done 26 | blocked 1 of 29`. No row queued (queues not dry; 51-55 pending).
- Nothing merged, fixed, published, deleted, queued or started. Lumen main still carries uncommitted `M Cargo.lock`
  (left for Kevin as at 06:44). Notes committed and pushed immediately (Q39).

## Manager cycle 08:00 - live harness-lab round (stop condition), nothing mergeable

- **Stop condition taken:** a scheduled `omp-fleet-round` tick started a harness-lab round at 07:58:58
  (`the-landing-scope-reads-the-branch-row-spec`, session started 07:59:00, `logs/fleet-round.lock` updated 07:58:59
  and held by the live driver; iimage `logs/run-plan.pid` from the same tick exists at 07:58). Notes only, committed and
  pushed immediately (Q39). The previous heartbeat still pointed at the 07:28 row `the-fleet-sees-a-row-its-view-hides`
  with a frozen elapsed 421 s - re-read, not relied on.
- **Held PRs: 0 merged.** first-circle #5 (`MERGEABLE`, `needs-human`, body lines `Gate result: exit 0` and
  `Acceptance result: exit 0` - but it bumps `0.6.0 -> 0.6.1` in `Cargo.toml`/`Cargo.lock`/`README.md`/`version.py`,
  a release-version change the manager may not merge without Kevin: Q45). first-circle #1 `CONFLICTING`,
  `0.4.0 -> 0.5.0` (Q31). lumen #1/#2 `CONFLICTING`, `Acceptance result: not run`, `0.63.0 -> 0.64.0` (Q34). No open
  PR in iimage, fc, harness-lab (first-circle #5 re-read live via `gh pr list`; lumen #1/#2 likewise).
- **Blocked rows are real:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout, 1 commit on branch);
  first-circle PR #5 awaiting merge; lumen 0006/0007 PR-awaiting-merge; fc `c2-4` (main's CRLF export hash, Q43, fix
  rows pending/claimable). No checker defect among them; no fix attempted.
- **Measured:** free physical 35.12 GiB; live round on harness-lab (see above), so the tree is not ours to write.
  Fleet counts from the brief: harness-lab `pending 34 | blocked 0`; iimage `pending 2 | blocked 1`; first-circle
  `pending 0 | blocked 1`; lumen `pending 10 | blocked 2`; fc `pending 2 | blocked 1`.
- **No row queued** (harness-lab queue not dry: 34 pending, rows 51-55 pending); no merge, fix, publish, deletion,
  steering or round started. Overnight loop past its 07:00 bound (Q41, row 54 pending for the next night).

## Manager cycle 08:14

- **Held PRs: 0 merged.** first-circle #5 (`MERGEABLE`/`CLEAN`, `Gate result: exit 0` + `Acceptance result: exit 0`)
  touches `.github/workflows/checks.yml`, `scripts/gate-ci.ps1`, `scripts/gates.ps1`, `scripts/gate-m4.ps1`, row spec,
  evidence and notes **and** `0.6.0 -> 0.6.1` in `Cargo.toml`/`Cargo.lock`/`README.md`/`version.py` - a release-version
  change, forbidden to merge unattended (Q45). first-circle #1 `CONFLICTING` `0.4.0 -> 0.5.0` (Q31). lumen #1/#2
  `Acceptance result: not run`, `0.63.0 -> 0.64.0` (Q34). All left for Kevin.
- **Blocked rows real:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout); first-circle PR #5
  awaiting merge; lumen 0006/0007 PR-awaiting-merge; fc `c2-4` (main CRLF export hash, Q43, fix row 29 pending).
  No checker defect proven; no fix attempted.
- **Live round on iimage only:** driver pid 88616 holds `logs/fleet-round.lock`; harness-lab tree was clean, so
  notes written and committed immediately (Q39). No round started by the manager.
- **No row queued** (harness-lab queue not dry: 34 pending, rows 51-55 pending).
- **Measured:** free physical 35.04 GiB; WSL stopped; fleet iimage `pending 1 | running 1 | done 222 | blocked 1`,
  first-circle `pending 0 | done 6 | blocked 1`, lumen `pending 10 | done 10 | blocked 2`, fc `pending 2 | done 26 |
  blocked 1`, harness-lab `pending 34 | done 15 | blocked 0`. Overnight loop past its 07:00 bound (Q41, row 54 pending).

## Manager cycle 08:29 - iimage PR #28 merged and row recorded done

- **Merged iimage PR #28** (`the-landing-scope-reads-the-branch-row-spec`) at merge commit `087e8eab5a71141978a728125a9d4858f1739646`.
  Checked before merging: body carries both `Gate result: exit 0` and `Acceptance result: exit 0`; `version: nothing to
  bump` (no release-version change); files touched are `docs/evidence/the-landing-scope-reads-the-branch-row-spec.md`,
  `notes/2026-12-14-the-landing-scope-reads-the-branch-row-spec-worker.txt`, `scripts/run-plan.ps1` and
  `scripts/test-plan-dispatch.ps1` (no visibility, licence or `AGENTS.md` change); `MERGEABLE`/`CLEAN`. Safe because the
  branch changes only the driver's scope check to judge a worker's declared-file correction by the branch's own row spec
  with evidence-named additions and refusals for removals/strays, and adds four fixture cases; PR #27 precedent merged a
  judge change with both green lines and no version bump. Recorded done through `plan-status.ps1 -Finish`: iimage
  `pending 1 | running 0 | done 223 | blocked 1 of 225`, next `the-weakening-check-writes-its-verdict`.
- **Held PRs left:** first-circle #5 (`MERGEABLE`/`CLEAN`, both `exit 0` lines) changes `0.6.0 -> 0.6.1` in four version
  files - release-version change (Q45); first-circle #1 (`CONFLICTING`, `0.4.0 -> 0.5.0`, Q31); lumen #1/#2
  (`CONFLICTING`, acceptance not run, `0.63.0 -> 0.64.0`, Q34). No open PR in iimage, fc, harness-lab.
- **Blocked rows real:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout, 1 commit on branch);
  first-circle PR #5 awaiting merge; lumen 0006/0007 PR-awaiting-merge; fc `c2-4` (Q43, fix row 29 pending/claimable).
  No checker defect proven; no row queued (queues not dry, rows 51-55 pending).
- **Live round:** lumen `0014-shuffle-repeat` claimed 08:28:55 (driver pid 36936 alive, holding `logs/fleet-round.lock`),
  so harness-lab notes only, committed and pushed immediately (Q39). Memory free 35.13 GiB, commit used 45.57 GiB;
  WSL not running; overnight loop past its 07:00 bound (Q41, row 54 pending). Nothing published, deleted or started.

## Manager cycle 08:44 - nothing mergeable, fc row 29 live, no row queued

- **Held PRs: 0 merged.** first-circle #5 `MERGEABLE`/`CLEAN`, body `Gate result: exit 0` + `Acceptance result: exit 0`,
  but files include `Cargo.toml`, `Cargo.lock`, `README.md`, `version.py` (`0.6.0 -> 0.6.1`) - a release-version change
  the manager may not merge (Q45). first-circle #1 `DIRTY`/`needs-human`, `0.4.0 -> 0.5.0` (Q31). lumen #1/#2
  `UNKNOWN`, acceptance not run, `0.63.0 -> 0.64.0` (Q34). No open PR in `plan-loop`, `harness-lab`, `local-llm-lab`,
  `kevin-long-resume-project`, `iimage`, `fc`.
- **Blocked rows real**: iimage `the-manual-names-the-no-records-card` (own 15-min timeout, 1 commit on branch);
  first-circle PR #5 awaiting merge; lumen 0006/0007 PR-awaiting-merge; fc `c2-4` (Q43, fix row 29 now running).
  No checker defect proven.
- **Live round:** fc `the-export-normalizes-page-line-endings` (row 29) claimed 08:43:47, driver pid 3992 alive,
  heartbeat alive 08:43:51, `logs/fleet-round.lock` absent, `run-plan.pid` 3992. Different tree from harness-lab, so
  harness-lab notes only, committed and pushed immediately (Q39).
- **Fleet:** harness-lab `pending 34 | running 0 | done 15 | blocked 0 of 49`, next
  `the-manager-counts-a-pull-request-nobody-labelled` (owns Q47); iimage `pending 1 | done 223 | blocked 1 of 225`;
  lumen `pending 9 | running 0 | done 11 | blocked 2 of 22` (0014 landed since 08:29); first-circle `pending 0 | done 6 |
  blocked 1 of 7`; fc `pending 1 | running 1 | done 26 | blocked 1 of 29`; local-llm-lab `pending 6 | done 10 | blocked
  0 of 16` (Q44 untracked files, Kevin's).
- **No row queued** (harness-lab queue not dry: 34 pending; rows 51-55 pending; Q47 already owned by row 36).
- **Measured:** free physical 34.41 GiB, commit headroom ~45.76 GiB; WSL not running; overnight loop past its 07:00
  bound (Q41, row 54 pending); no manager lock conflict (pid 288228 is this cycle). Nothing merged, fixed, published,
  deleted, steered or started.

## Manager cycle 09:00 - fc row 29's declaration omitted the test the acceptance requires; fixed and reset

- **Held PRs: 0 merged.** first-circle #5 `MERGEABLE`/`CLEAN` with both `exit 0` lines but bumps `0.6.0 -> 0.6.1`
  (`Cargo.toml`, `Cargo.lock`, `README.md`, `version.py`) - release version, forbidden (Q45); first-circle #1
  `CONFLICTING`, `0.4.0 -> 0.5.0` (Q31); lumen #1/#2 `CONFLICTING`, acceptance not run, `0.63.0 -> 0.64.0` (Q34).
  No open PR in iimage, fc, harness-lab.
- **fc row 29 was blocked on a row-spec defect, not on its work:** the 08:43:47 round committed `b70ad51`
  (`sdk/export.mjs` + `spec/sdk/export-test.mjs`, `export: 26/26` on LF and CRLF, `tools/checks.mjs --strict` 38/38)
  and the driver blocked it at 08:53:26: `1 file(s) outside the declaration: spec\sdk\export-test.mjs`. The declaration
  named only `sdk\export.mjs`, but `spec/sdk/export-test.mjs` reads raw `index.html` in `pageRegions()` and the
  `pageSha256` assertion, so the CRLF acceptance cannot pass without editing the guard test as well.
  Fix: added `spec\sdk\export-test.mjs` to the row's `files` (`docs/rows/the-export-normalizes-page-line-endings.json`),
  store synced (`{"added":0,"pruned":[]}`), row reset to **pending** with the reason via `plan-status.ps1 -Set`;
  fc `7eb88e7` (pushed). Branch `plan/the-export-normalizes-page-line-endings` at `b70ad51` kept. fc now
  `pending 2 | running 0 | done 26 | blocked 1 of 29`, next `the-export-normalizes-page-line-endings`.
- **Blocked rows otherwise real:** iimage `the-manual-names-the-no-records-card` (own 15-min timeout, 1 commit);
  first-circle PR #5 awaiting merge; lumen 0006/0007 PR-awaiting-merge; fc `c2-4` (Q43, waits on row 29). No other
  checker defect. No row queued (harness-lab 34 pending; rows 51-55 pending; Q47 owned by row 36).
- **Measured:** free physical 35.19 GiB, commit headroom 34.8 GiB; manager lock pid 37236 is this cycle; fleet lock
  `logs/fleet-round.lock` holder 38144 dead (no live round); WSL not running; overnight loop past its 07:00 bound
  (Q41, row 54 pending). Nothing published, deleted, or started; no round started.

---

# Manager cycle, 2026-12-14 09:29 (1 of 1, budget 10 min)

Brief: `logs/manager-brief-20261214-092935.md`. Prior sections read first; nothing earlier re-derived.

## Measured

| read | result |
|---|---|
| `gh pr list` (first-circle) | **#5** `MERGEABLE`, `needs-human`, head `plan/the-ci-checks-workflow-fails-on-main-too`; **#1** `CONFLICTING`, `needs-human` (`plan/m2-aim-missiles`) |
| `gh pr list` (lumen) | **#1** and **#2**, unlabelled, both `CONFLICTING` |
| `gh pr list` (iimage, fc, harness-lab, local-llm-lab, plan-loop, zimage-native) | **none** |
| `plan-status.ps1` iimage | `pending 1 \| running 0 \| done 223 \| blocked 1 of 225`; block = `the-manual-names-the-no-records-card`, 15-min timeout - real |
| `plan-status.ps1` first-circle | `pending 0 \| running 0 \| done 6 \| blocked 1 of 7`; block = PR #5 awaits merge |
| `plan-status.ps1` lumen | `pending 9 \| running 0 \| done 11 \| blocked 2 of 22`; blocks = PR #1/#2 awaiting merge (person's, version bump 0.63.0 -> 0.64.0) |
| `plan-status.ps1` fc | `pending 2 \| running 0 \| done 26 \| blocked 1 of 29`; block = `c2-4` (Q43, row 29 pending/claimable) |
| `logs/overnight-20261214.log` | loop pid 39236 live (begun 09:12:25, until 2026-12-15 07:00); landed harness-lab rows at 09:20 (`pending 34 -> 33`, 422 s) and 09:28 (`33 -> 32`, 432 s); 09:11 15 s refusal not counted |
| free physical | 33.93 GiB |
| `logs/fleet-round.lock` | absent at read (last round finished 09:28:34); no round live in harness-lab at read |
| last commits | `b0ebabd`, `93d9cba` (harness-lab trunk clean) |

## Decisions

- **Nothing merged.** first-circle #5 shows both `exit 0` lines but bumps `0.6.0 -> 0.6.1` on four version surfaces
  (Q45 - release version, a person's call); first-circle #1 is conflicting and superseded at `0.5.0` (Q31); lumen #1/#2
  are conflicting with `Acceptance result: not run` and bump `0.63.0 -> 0.64.0` (Q34).
- **No blocked row is a checker defect.** Every block names a real cause (iimage timeout; three PR-awaiting-merge; fc
  `c2-4` with its fix row 29 pending and claimable).
- **No row queued.** Queues are not dry (harness-lab 32 pending, lumen 9, local-llm-lab 6); Q47 is owned by harness-lab
  row 36, and the fleet is actively landing harness-lab rows via the supervised overnight loop.
- **No round started, no loop relaunched, nothing published/deleted/steered.** Overnight pid 39236 is live (single-instance
  guard confirmed at 09:12).
- Notes committed immediately after writing (Q39) so the tree is not dirty for the next round.
