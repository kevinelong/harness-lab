# The plan loop, as of 2026-12-01: what is decided, what is running, what is trying

One page, so the record is not scattered across six repositories and a chat log. Each row says what was
decided, the measurement it rests on, and **where the durable copy lives**. If something here is not in a
file that is pushed, it says so.

**This page is the case law; `LOOP-MANAGEMENT.md` is the map.** That page describes the six layers (wrapper,
driver, policy functions, worker session, store, record), the six checks a round must pass before it may land, the
five instruments that test the loop with their measured sizes, and the results so far. Read it first if you are
picking the loop up rather than debugging one night of it.

## Where the record lives

| repository | what it holds | state |
|---|---|---|
| `harness-lab` | decisions (this page, `DEVLOOP-EVALUATION-2026-11-29.md`, `PLAN-QUEUE-STORAGE-2026-12-01.md`), the fleet tools (`tools/rounds.ps1`, `tools/round-watch.ps1`, `tools/devloop.ps1`, `tools/nightly.ps1`), the evening's notes | pushed |
| `iimage` | the runner (`scripts/run-plan.ps1`), its state model (`docs/rows/`, `docs/PLAN.json`), the driver rules (`docs/CONCURRENCY.md`), the queue itself | pushed |
| `omp-config` | `AGENTS.md` (the machine's rules), `config.yml`, the lab skill | pushed |
| `rust_lessons`, `sim`, `tile-lab`, `fc` | the rows each queue carries, and the gates that judge them | pushed |
| `tc`, `textcrush-android`, `textcrush-ios` | end-of-line policy, the vendored-game gate fix, the state notes | **local only** - Kevin's standing no-push exception |

## Decided, with the measurement behind it

| # | decision | evidence | durable copy |
|---|---|---|---|
| 1 | **Agents are capped by resource shape, not count**: at most two workers, disjoint repositories only, none while local inference is resident; default stays one | n = 2 sampled: agents cost ~0.3 GB of working set; 2.4-3.6 GiB of movement was `cargo test` plus a release rebuild | `omp-config` `AGENTS.md`; `harness-lab` `DEVLOOP-EVALUATION` Decision 1 |
| 2 | **The failed-reason word is `fix`, not `bug`** - an unrecognised kind is now refused by name instead of silently earning a minor bump | `rust_lessons` was refused twice after green work; iimage 0.197.2 refuses the word before a claim | `iimage` `scripts/plan-dispatch.ps1` + `test-plan-dispatch.ps1` |
| 3 | **A README must state `Version x.y.z` at the line start** for a Rust repository to land | the landing's rule was anchored at column 0, so a bolded line read as no line | `iimage` `scripts/plan-merge.ps1`; recorded in `rust_lessons` history |
| 4 | **Row specs are one file each** (`docs/rows/<id>.json`); the ledger is a directory, not a file | two of two `rust_lessons` merges conflicted on the single ledger | `iimage` 0.199.0, `docs/rows/` |
| 5 | **Status never lives in git**: it is runtime state, and a write that travels through merges is the conflict | same measurement as 4; the lock never failed, the collision was at merge time | `iimage` `scripts/plan-dispatch.ps1` (`Read-PlanRows`), state under `logs/plan-state` |
| 6 | **A generated index may be rebuilt, never hand-edited**; `migrate -Check` proves rows and index agree | an index hand-edited during a live round was caught: 1207 then 1216 fields compared, and the live claim's owner/time disagreed | `iimage` `scripts/migrate-ledger-to-rows.ps1` |
| 7 | **State moves to a transactional store** (SQLite via `bun:sqlite`); specs stay files; the index leaves git | three reads then three writes silently drop rows: the last index write wins. No `sqlite3` or `System.Data.SQLite` on this machine; Bun 1.4.5 is installed and carries `bun:sqlite` | **decided, not built** - queued as `state-moves-to-a-transactional-store` in `iimage` |
| 8 | **A row that changes the driver lands as a pull request**; the PR is the completion record | the PR path existed and nothing set it, so rows rewrote the running driver with no review; and a round killed mid-flight left a log-grep watcher holding for six hours with no agreed "done" | `iimage` `docs/CONCURRENCY.md` (policy); implementation queued as `the-loop-lands-its-own-code-as-a-pull-request` |
| 9 | **Completion is process state, progress is the newest write**; a watcher stops only after N hours without movement | a `done:` log line never appeared, the last line was an older `claim refused`, and the round was already dead | `harness-lab` `tools/round-watch.ps1`; used twice tonight |
| 10 | **A fixture waits for its child's readiness signal, not a guessed delay** | PowerShell 5.1 took >700 ms to start here, so a 400 ms sleep let the settle window open on an untouched tree: 4 checks failed on a machine merely slow to fork | `iimage` `scripts/test-plan-dispatch.ps1` (315 checks) |
| 11 | **The vendored-game gate reads its pin without a carriage return**, and `game/UPSTREAM` is pinned `eol=lf` | the check failed on every Windows checkout with "has no commit b8d04bc0", blaming the upstream clone | `textcrush-android` `9f3e2cb`, `a74835b` (**local only**) |
| 12 | **End-of-line policy is `* text=auto eol=lf` in all three Text Crush repositories** | every text file was already stored `i/lf`, so only the checkout changes; a fresh clone otherwise builds to a different APK digest | `tc` `83c9f97`, `textcrush-ios` `607b195`, `textcrush-android` `eb191ab` (**local only**) |

## Rejected, with the reason

| shape | why not |
|---|---|
| SQLite **committed to git** as the queue | unmergeable binary: it trades a fixable text conflict for an unfixable one |
| **State folders in git** (`01_todo/` -> `04_integrated/`) | a status change becomes a rename, the most conflict-prone operation git has, and a tracked write on every transition |
| One ledger file with a file lock | measured: 2 of 2 merges conflicted |
| `zimage-scenes`, `ai_bench` in the fleet | frozen evidence; a round there could rewrite what a published number was measured from |

**Shape 4, considered and deferred:** a status-folder *view* - `logs/plan-board/00_hold/…05_deployed/` as
git-ignored markers rendered from the store. It gives the kanban experience and `ls` without any tracked
rename. Not built; it belongs with decision 7, because both want the store to be the only writer.

## Running, and what is trying to be true

| row | state |
|---|---|
| `a-committed-broken-branch-is-blocked-not-refused` | **landed** 0.199.2: a clean committed branch whose test fails is blocked, not refused as a kept tree |
| `confirming-a-move-does-not-freeze-the-window` | **landed** 0.199.1: the click paints before the work, a worker does the write, `scripts/move-confirm-responsive.ps1` is the app-driven check |
| `state-moves-to-a-transactional-store` | queued (long, 90 min): the three-writer case, `kill -9` mid-claim, index leaves git |
| `the-loop-lands-its-own-code-as-a-pull-request` | queued: default PR landing for `scripts\\*.ps1` rows, gate result in the PR body |

## Known defects, recorded before they are queued

Two, both measured tonight, both deliberately **not** queued: they live in the same code the row now
running (`state-moves-to-a-transactional-store`) rewrites, and a second row touching it would conflict at
merge — the rule that produced this page in the first place.

1. **The driver lingers after a landing.** Twice tonight the round finished (0.199.1 and 0.199.2 both
   merged and pushed) while the driver process stayed alive with a heartbeat 400+ seconds stale;
   `run-plan-bg.ps1 -Action Status` reported *"the driver looks wedged"*, and each time the fix was a hand
   `-Action Stop`. Until it is fixed, "landed" and "the driver exited" are different facts, and a watcher
   keyed on the pid sees a round that never ends.
2. **The quiet clock counts tree writes, not work.** `-QuietMinutes` defaults to 5; a row that must read five
   scripts and 130 ledger rows was ended at five minutes while its own transcript had grown to 1 MB. The
   parameter exists and is passed now (`-QuietMinutes 25`), but the default is wrong for a read-heavy row, and
   a supervisor that cannot tell reading from stalling will keep making that mistake.

3. **An app-driven gate can leave the app running, and then the next rebuild fails.** Measured 2026-12-01: a
   round's app-driven check started `target\release\iimage.exe` and never closed it, so the driver's own
   `cargo build --release` returned *"Access is denied. (os error 5)"* and `gate-installed-binary` reported
   the installed binary behind the tree. The round still landed (0.200.0) with the rebuild failing, which is
   how a red gate can ride along with a green round. The harness must close what it starts, and the sweep
   should fail naming a running `iimage.exe` rather than letting the next build discover it.

4. **A round can land while its own rebuild failed, and say `done`.** Measured 2026-12-01 on 0.200.0: the log
   carried `rebuild FAILED: cargo build --release exited 101`, `gate-installed-binary` reported the installed
   binary behind the tree, and the row still landed and was recorded done. The rebuild is a *gate*, so this is
   the same disease as a green gate over a violation: the verdict does not include one of its own checks. A
   failed rebuild must block the row (or be recorded as red in the same line as `done`), otherwise every later
   round judges a tree whose binary does not match it.

All four belong in `run-plan.ps1`'s supervision and verdict code, and the third also in the harness that starts
the app. They are here so the next reader does not rediscover them as fresh observations.

## The row that fixed the four above was itself stranded, and landed by hand

`the-supervisor-does-not-outlive-its-round` (defects 1-4 in one block of code) ran 15:33-17:25 on 2026-12-01 and its
driver died before it could land. **Landed by hand at 19:10 as 0.201.2**, merge `1f4fe20` on `master`; the branch's own
tree was `3df3512`, clean, with `scripts/test-plan-dispatch.ps1` all 386 checks exit 0 (twice) and
`scripts/gates.ps1` 31 of 31 exit 0 in 994 s.

**The driver's own stop was the failure** (`logs/driver-20261201-153304.log`):

```
stopped: the driver failed - ERROR: The process with PID 1035832 (child process of PID 1107280) could not be terminated.
kept tree: C:\Users\kevin\iimage-work\the-supervisor-does-not-outlive-its-round
... rounds=0 done=0 minutes=62.8
```

**Defect 5, measured 2026-12-01 16:35: `Stop-Session` fails with "could not be terminated", and that is not the shape
the round had fixed.** The branch scoped `$ErrorActionPreference` around `taskkill` to survive *"The process ... not
found"*; a child that cannot be killed - a different failure - still ends the round, and the driver then refuses its
own verdict and keeps a **finished** tree. Two consequences worth stating:

- **A round can be complete, green, and land nothing.** The work passed its own 386 checks and the 31-gate sweep and
  still sat outside master, because the verdict was never formed.
- **A dead driver does not stop its worker.** The session ran on unattended to 17:25, wrote its note and evidence, and
  recorded the row `done` in the state store - so the queue said done while the trunk did not have the change, and the
  row named no commit. `Set-VerifiedCommit` exists for exactly this and only the driver writes it. A row's `done` from a
  worker is a claim, not a landing.

**Recovery, and the order that matters** (the tree holds the only copy of the work): `cargo test` in the kept tree,
`Find-VersionEdits` + `Write-MergedVersion` (dot-sourced from `scripts/plan-merge.ps1`, unchanged), `git merge --no-ff`,
post-merge rebuild, then `verified_commit` and `minutes` in the state store. The next driver run would have REFUSED the
row instead - "the kept tree ... holds 3 commit(s) changing scripts/..." - and passed to the next pending row, so the
work would have been redone from scratch by a second paid session.

**Not yet fixed, and it belongs in the next supervision row:** `Stop-Session` must treat "could not be terminated"
the way it now treats "not found" - announce it, name the pid, and still form the verdict from the tree - and a worker
must not be able to write `done` for a row nothing has verified.

**Queued 2026-12-01 as `a-done-row-names-a-trunk-commit-and-a-failed-stop-is-named`** (iimage position 139, medium,
60 min, kind `fix`): the driver writes `done` itself after the push with `verified_commit` in the same store call; the
store refuses a done row whose commit is absent or not an ancestor of the trunk; the brief stops telling a worker to
record `done`; and the failed stop is announced with its pid while the verdict is still formed from the tree. Preflight
refused it in the "green at base" direction (the acceptance command exits 0 at master, 386 checks, 317 s) - the shape of
every row that grows the suite it names, recorded in the row's own note.

## The first unattended `land: pr` rounds, and what they could not finish (measured 2026-12-01 to 12-02)

The row above was the first to run under the new default. Kevin started the driver himself
(`scripts/run-plan-bg.ps1 -Action Start -Arguments '-Max 2 -Minutes 60'`) at 22:07:15; a second omp session watched it
and touched nothing in the tree (one writer per tree; a dirty main tree also fails the driver's own `Assert-CleanMain`).

**What the loop did, from `logs/driver-20261201-220715.log`:** one round, 42.7 minutes, `done=0 review=1`. The worker
session was ended by the quiet rule at 5 minutes ("the tree is clean and neither it nor the transcript (17 file(s)) has
been written for 312 s") with the work already committed; the round then measured it (`1941.5 s`, ledger `32.36`
minutes), wrote the version bump `0.201.2 -> 0.201.3` on the branch, and opened
[PR #5](https://github.com/kevinelong/iimage/pull/5) - `MERGEABLE`, body carrying `Gate: cargo test -- --test-threads=1`
exit 0 and `Acceptance: scripts/test-plan-dispatch.ps1` exit 0 (the branch's own evidence records 413 checks in 352.85 s
against 402 at base). `origin/master` stayed at `7b96f2e`; only the round's bookkeeping commit `8dc0fa4` was left
unpushed locally, and it is pushed now.

**Defect 6, measured the same night: a row landed as a pull request has no completion path.** `land: pr` opens the PR,
removes the tree, sets the row `blocked` with `review: pull request <url> awaits a merge` and commits that ledger line
(`scripts/run-plan.ps1:2983-2987`), then stops - and nothing ever reads it again. `Set-VerifiedCommit` is called from
exactly one place, the driver's own merge path (`scripts/run-plan.ps1:3263`); no code runs `gh pr view`, and
`scripts/plan-status.ps1` takes no commit field on master. So the merge that completes a PR row is a hand write, and the
queue cannot distinguish "merged last night" from "waiting since Tuesday": every `land: pr` row is a manual record
forever, which is the same disease 0.201.2 fixed for the direct path - a result only a person can state.

**It is deliberately not queued yet.** Its fix lives in `plan-state.ts`, `plan-status.ps1`, `run-plan.ps1` and
`test-plan-dispatch.ps1` - the same five files PR #5 changes - and the rule that produced this page is that a second row
over a row's files conflicts at merge. Order: merge #5, then queue "a reviewed row is recorded at its merge" with a case
in `test-plan-dispatch.ps1` that a `review:` row is written `done` with the merge commit when `origin/master` carries the
branch, and refused when it does not.

**How a person merges #5 today, and why the record needs care:** GitHub's merge button is enough for the code (the
version is already committed on the branch, so no post-merge `WriteMergedVersion` is owed), but the row then has to be
recorded by hand - `bun scripts/plan-state.ts set --repo . --row <id> --status done --note '<line>' --field
verified_commit=<merge-sha>`, after checking the sha is on `origin/master`. That manual step is the defect, not the
workaround.

**Merged and recorded at 23:03 PST (2026-12-02T07:03:12Z), in that order:** `gh pr merge 5 --merge` → merge commit
**`6844cd3`**; `master` fast-forwarded to it and the branch confirmed an ancestor
(`git merge-base --is-ancestor 7dbb0c3 origin/master`); `cargo build --release` on the merged trunk **Finished in
1m 22s**; then the record - which the merged tree itself now checks: `plan-state.ts` ran `refuseDone` (the 0.201.3
rule) and accepted `verified_commit=6844cd3` only because the trunk carries it, returning the row `done`,
`minutes=32.36`, `minutes_source=measured`. Defect 6's successor was queued the same night as position 140,
`a-reviewed-row-is-recorded-at-its-merge` (five declared files, medium, 60 min), and pushed at `7609e98`.

**0.201.4 closed it the next morning, and recorded itself (2026-12-02).** The same loop ran position 140 unattended
00:12:32-00:45:11 (**32.7 min wall, 21.38 min measured**, worker `exit=0`), landed it as **PR #6** with
`0.201.3 -> 0.201.4` on the branch, and it was merged by hand at 00:46 -> trunk **`fd128c658`**, rebuilt in **1m 16s**.
Then the command the row shipped recorded the row:

```
scripts/plan-status.ps1 -Finish a-reviewed-row-is-recorded-at-its-merge
recorded: ... is done at fd128c658, the merge commit origin/master holds for .../pull/6 - status, commit and finished in one write
already:  ... is done at fd128c658, which origin/master carries - nothing was written
```

The first line and the second are two runs of the same command: `plan-state.ts finish` owns the rule (refuses while
`origin/master` lacks the branch, naming the branch and what the trunk holds), writes status, `verified_commit` and
`finished` in one transaction, and answers a retry without writing. That is the retry/idempotent/announce triple measured
on the real store rather than a fixture. Named limits from the row's own evidence: a squash merge or a deleted head
branch still needs the explicit `set` write, and the driver does not poll GitHub - the merge stays a person's act.

**The fourth round produced a red verdict with no reason, and a green row was landed by hand (2026-12-02).** Position
142 (`the-launchers-warning-path-is-run-and-its-stop-is-timed`, small) ran 02:15:15-02:38:19, and its worker finished
green: 495 checks on its own suite, `exit=0`, commits `071e44f`, `e2d704f`. The driver wrote

```
test: 'cargo test -- --test-threads=1' failed in the task tree; its last lines:

blocked: the-launchers-warning-path-is-run-and-its-stop-is-timed - cargo test failed
master smoke: tests_ok=False
```

with nothing under the header. Measured the same hour: master `cargo test -- --test-threads=1` exit 0 in 101 s; the kept
tree exit 0, 826 tests, 175.8 s; and the driver's own call shape reproduced in that tree - `ok=True`, 863 output lines,
100 s. The verdict was written **4 seconds** after the session ended, and a cold gate measures **175.8 s**, so the gate was
cut short or never ran; neither was recorded. Landed by hand through the driver's own code: `Find-VersionEdits` (no version
edits), `Write-MergedVersion` (`0.201.5 -> 0.201.6`, commit `7db7e03`), `git merge --no-ff` = **`5068c47`**, post-merge
`cargo test` exit 0, release build 1m 30s. Queued as position 143, `a-red-gate-keeps-its-reason`.

**One more rule, learned in that landing: the README's `Version x.y.z` line is the first sentence of the row's note.**
The first landing shipped `Version 0.201.6 - Named by the row that fixed the pipe block (0.201.5, PR #7)...` because the
note opened with provenance; master was reset before any push, the sentence was rewritten (`43be01a`) and the landing was
redone. Whoever writes a row's note writes the changelog line.

## Not published, and why

- `tc` (1 local commit), `textcrush-android` (3: the gate fix, the eol pin, the state note) and
  `textcrush-ios` (1): these carry tonight's end-of-line policy and gate fixes. The standing exception says
  commit locally and stop, so nothing is pushed until Kevin says so.
- The APK digest claim (`b12ae94c…` reproduces from a fresh clone) is **argued, not measured**: the rebuild
  could not complete in this shell (`cygpath -m` writes nothing when redirected, so `sources.txt` stayed
  empty). Recorded as unmeasured in `textcrush-android/docs/STATE.md`.
- The signing identity is copied to `D:\backup\textcrush-signing-2026-12-01\` with hashes - the **same
  machine**. An off-machine copy still needs a destination Kevin trusts.

## Open for Kevin

1. Approve or reject the `land: pr` default (decision 8) - the policy is written, the code is queued.
2. Confirm the destination for the off-machine signing backup.
3. Say whether the `01_todo … 05_deployed` board view is wanted (shape 4), now that its storage decision
   (7) is queued.
