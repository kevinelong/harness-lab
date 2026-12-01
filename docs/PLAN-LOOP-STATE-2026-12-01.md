# The plan loop, as of 2026-12-01: what is decided, what is running, what is trying

One page, so the record is not scattered across six repositories and a chat log. Each row says what was
decided, the measurement it rests on, and **where the durable copy lives**. If something here is not in a
file that is pushed, it says so.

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
