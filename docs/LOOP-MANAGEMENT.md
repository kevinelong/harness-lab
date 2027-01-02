# Managing the loops that manage the loops

**The management layer now has a loop too**: `docs/MANAGER-CYCLE.md` is the contract for one unattended manager cycle (what it may decide, what it must not, and why a question becomes a file rather than a pause), and `tools/manager-loop.ps1` spawns it with a budget and a lock (2026-12-13: moved out of `%TEMP%\omp-scratch`, where it had gone stale against the 12-09 extraction and measured only two repositories).

**After a reboot, read `docs/STATE-2026-12-03.md` first** - it carries the fleet's live state, the first five commands to run, and the failure catalogue (every checker defect found on 2026-12-03 with its measurement and fix).

What iimage's unattended plan loop actually is, layer by layer: what decides what, which invariant each layer holds,
**how each layer is tested**, and the measured results so far. Written 2026-12-01, after the first round ran under the
`land: pr` default, because the stack had grown to six layers and the only description of it was a run log.

Companion pages: `docs/PLAN-LOOP-STATE-2026-12-01.md` (the defects and their measurements, as they happened),
`docs/PARALLEL-WORKERS.md` (worktree-per-task mechanics), and iimage's own `docs/CONCURRENCY.md` (the four concurrency
failures of 2026-11-12 and the rules they produced). This page is the map; those are the case law.

**Moved 2026-12-09**: the engine is its own repository, `C:\Users\kevin\plan-loop`, extracted from iimage with
its history, 23 gates and the docs that describe it. Paths below read `scripts\...` because that is still where
they live, but they now resolve under plan-loop; the fleet's `devloop.json` names plan-loop's runner and no
longer reads a product checkout. A product keeps its rows, gates and version; the loop keeps the engine.

Everything below is in `C:\Users\kevin\plan-loop` unless a path says otherwise.

## The stack

```mermaid
flowchart TD
    P["person (Kevin)<br/>starts, stops, merges PRs"] --> W["wrapper<br/>scripts/run-plan-bg.ps1<br/>detached process"]
    W --> D["driver<br/>scripts/run-plan.ps1<br/>claim, supervise, gate, verdict, record"]
    D -->|brief| S["worker session<br/>omp.exe, one row, one worktree"]
    S -->|commits| B["branch plan/&lt;row&gt;"]
    D -->|merge or open PR| T["master"]
    D <-->|claim/set/done + verified_commit| Q[("logs/plan-state.db<br/>SQLite, git-ignored")]
    R["rows<br/>docs/rows/&lt;id&gt;.json<br/>tracked content"] --> D
    D -->|heartbeat, log| H["logs/plan-heartbeat.json<br/>logs/driver-*.log"]
    V["watcher / reviewer session<br/>scripts/plan-status.ps1"] --> H
    V --> Q
    GH["GitHub PR review"] --> P
    D -->|land: pr| GH
```

Read it as: a **person** starts a **detached wrapper**, which runs a **driver**; the driver hands one **row** to one
**worker session** in its own **worktree**; the worker commits to a **branch**; the driver decides from the tree whether
the branch may reach **master**, and writes the **record** to a store; a **watcher** (a script, or a second session)
reads the heartbeat and the store without touching the tree.

## The layers

| # | layer | artefact | what it decides | invariant | how its health is visible |
|---|---|---|---|---|---|
| 1 | person | — | start/stop, merge PRs, publish, gate inference | nothing lands on master that a person has not read | `gh pr list`, the queue |
| 2 | wrapper | `scripts/run-plan-bg.ps1` | that the driver is detached from any terminal | a session that kills its own parent cannot kill the driver | `logs/run-plan.pid`, `-Action Status` |
| 3 | driver | `scripts/run-plan.ps1` (3,553 lines) | which row, how long, whether the round may land, who says `done` | a round's verdict comes from the tree and the transcript, never from the session's own claim | `logs/driver-*.log` |
| 4 | policy | `scripts/plan-dispatch.ps1`, `plan-merge.ps1`, `plan-settle.ps1` | which row is claimable, what may be merged, when a tree has stopped moving | each decision is a testable function, not a paragraph inside the loop | `test-plan-dispatch.ps1` |
| 5 | worker | `omp.exe` + the generated brief | one row, in one worktree, nothing else | a worker cannot commit outside its declared files, merge, or write `done` | its branch, its note, its evidence file |
| 6 | store | `scripts/plan-state.ts` → `logs/plan-state.db` | a row's status, owner, minutes, `verified_commit` | a status write is one transaction, and `done` requires a commit the trunk carries | `plan-state.ts dump`, `plan-status.ps1` |
| 7 | record | `docs/rows/<id>.json`, `notes/`, `docs/evidence/`, `docs/RESUME.md` | what the work was and what it proved | content is tracked; status is not | `git log`, the evidence files |

The split between 6 and 7 is deliberate and dated 2026-12-01: row **specs** are content and live in git; row **status**
is runtime state and lives where a merge cannot reach it. Before that split, a status was a tracked write, so two
rounds merged each other's queue state.

Row 1 is the person, not code. The six rows under it are the machine, and above all seven sits a fleet layer that drives
whole repositories one at a time (`harness-lab/tools/rounds.ps1` and its four siblings — see *Above the loop*, below).

Layer 2 exists because of a specific failure (2026-11-05): the driver ran in a terminal as the parent of the session it
drove, so a session that decided to stop the loop killed its own parent chain and the terminal exited with `-1`.

## The verdict: what a round must pass

In the order the driver applies them (`scripts/run-plan.ps1`, `Invoke-Task`):

1. **The tree settled.** `scripts/plan-settle.ps1` reads the worktree twice, 500 ms apart, and needs two identical
   readings — a session's process exits *before* its tree stops moving (the shell that ran it is still unlinking the file
   it wrote). Measured form, tonight's round: `tree settled: ... read 2 time(s) over 616 ms`.
2. **The acceptance command ran and exited 0.** It is the row's own command, extracted from the row's `acceptance` text;
   a row whose acceptance is prose is run as prose and says so in the PR body.
3. **The declared scope held.** A branch that changes a path the row never named is blocked by name, before the tests.
4. **The version is the integration step's.** `Find-VersionEdits` refuses a branch that bumped `Cargo.toml`,
   `Cargo.lock` or the README's `Version x.y.z` line on its own; `Write-MergedVersion` writes it once on the trunk.
5. **The gate is green and included.** `cargo test -- --test-threads=1` in the worktree; the round's own release rebuild
   is a gate too, because 0.200.0 landed with `rebuild FAILED ... exited 101` and still recorded `done`.
6. **The trunk is read back.** After the push, `origin/master` is read; only then does `Set-RowDone` write
   `status=done`, `verified_commit=<trunk sha>` and `finished` in **one** store call (`scripts/run-plan.ps1`).

A stop that cannot kill its session does not end the round: `Get-TaskkillVerdict` + `Stop-Session` name the pid that
survived and the round still forms its verdict from the tree (0.201.3, 2026-12-01).

`done` has exactly one writer now. The brief no longer tells a worker to record a result, `plan-status.ps1` writes no
status unless asked, and `plan-state.ts`'s `refuseDone` rejects a `done` whose row names no commit the trunk holds:

```
refused: '<id>' cannot be done - docs/CONCURRENCY.md rule 5 (a verdict must name its evidence):
a row is done only when the trunk carries it, and this row names no commit
```

That refusal is what makes a hand-recorded landing honest: the person merging a PR must name the merge commit, and the
store checks it is on the trunk (`git merge-base --is-ancestor`).

## How the loop itself is tested

Five instruments, all runnable by hand and in the unattended sweep. Numbers are from runs on this machine on
2026-12-01 unless a different date is given.

| instrument | size and wall | what it proves | a known-bad case it catches |
|---|---|---|---|
| `scripts/test-plan-dispatch.ps1` | **413 checks, 352.85 s** (402 at base; 386 on 0.201.2) | the dispatch policy *and* whole rounds, against throwaway repositories: claim, land decision, PR path, refused stop, store refusal, brief text | a row called `done` by a worker with `verified_commit` null while master holds nothing |
| `scripts/test-run-plan-worktree.ps1` | **104/104, 162 s** | the per-round worktree lifecycle: create, exclusive claim, remove, reap leftovers under the root | a tree removed with the round's commits still uncommitted |
| `scripts/test-plan-rows.ps1` | **88/88** | row/status split: `docs/rows/*.json` is the row set, `docs/PLAN.json` a generated view, status only in the store | a status written to a tracked file, so a merge carries it |
| `scripts/gates.ps1` | **31 gates + `PASS plan-state check`, 842-994 s** | the product's own gates, including the installed-binary check and the app-driven ones (separate `-AppDriven` set) | the installed binary being *behind* the tree it claims to be |
| `run-plan.ps1 -Preflight` | one row, its acceptance command | that a row is not *already* green at base — the shape of every row that grows the suite it names | tonight's row: refused in the green-at-base direction at 20:09, 386 checks |

Two rules keep these instruments honest, both learned the hard way: a checker must catch one **known-bad** case
(`harness-lab` README rule 7: 2026-11-07, a YAML scalar parsed as 2 characters and the checker reported clean), and a
suite that grows is not "green at base" — the row that added the five cases tonight reported 402 checks before them.

One property of `test-plan-rows.ps1` is worth knowing before you queue a row: it clones the **trunk** (tracked content
only), copies the live store beside the clone, regenerates the view there, and compares its bytes with the working
tree's. A row file that exists only in the working tree therefore makes it red — measured 2026-12-01: **85 of 88** with
position 140 present as an untracked file and in the store, **88 of 88** once it was committed. The red was the
instrument working, not a defect in the loop; commit the row instead of re-running around it.

The same clone makes it sensitive to a **repository being mutated underneath it**: measured 2026-12-02, **86 of 88** while
a landed worktree was being removed and its branch deleted, then **88 of 88** ninety seconds later with no change to any
row. Instruments that read a live repository need the same "one writer" discipline as the loop itself.

The dispatch suite's cases are the ones to read first if you port this: they are whole rounds against fixture
repositories whose fake sessions commit, refuse to commit, or write a status, so the driver's decisions are measured
rather than argued.

## Results so far

| when | what | number |
|---|---|---|
| 2026-12-01 12:02 | `test-plan-dispatch.ps1` after the acceptance-extractor row | 352 checks, exit 0 |
| 2026-12-01 10:30 | `test-plan-dispatch.ps1` / worktree / gates, in one round | 345/345 (166 s), 104/104 (162 s), 31 gates (842 s) |
| 2026-12-01 15:33-17:25 | `the-supervisor-does-not-outlive-its-round` ran 62.8 min, green, and **landed nothing** — the driver was ended by one of its own defects | landed by hand as 0.201.2 at 19:10 |
| 2026-12-01 20:09 | `-Preflight` refused the next row in the green-at-base direction | 386 checks, 317 s |
| 2026-12-01 22:07-22:50 | `a-done-row-names-a-trunk-commit-and-a-failed-stop-is-named`, first `land: pr` round: **42.7 min wall, 32.36 min measured**, `done=0 review=1` | PR #5, `MERGEABLE`, gate + acceptance exit 0; 413 checks (352.85 s) |
| 2026-12-02 07:03 UTC | PR #5 merged by hand, then recorded | trunk `6844cd3`; `cargo build --release` on the merged trunk **Finished in 1m 22s**; the row recorded through the merged tree's own `refuseDone`, which accepted the sha only because the trunk carries it |
| 2026-12-02 07:11 UTC | `test-plan-rows.ps1` on the committed trunk (`7609e98`) | **88/88** (85 of 88 while the new row file was untracked — see the instrument note above) |
| 2026-12-02 08:12-08:45 UTC (00:12-00:45 PST) | `a-reviewed-row-is-recorded-at-its-merge` (position 140), second `land: pr` round | **32.7 min wall, 21.38 min measured**, worker `exit=0`; PR #6, `0.201.3 -> 0.201.4` |
| 2026-12-02 08:46 UTC (00:46 PST) | PR #6 merged, rebuilt, and recorded by the command it shipped | trunk `fd128c658`; rebuild **1m 16s**; `-Finish` wrote status, commit and `finished` in one call, and a second run answered "already … nothing was written" |
| store | the queue then | 140 rows: 139 landed, 1 pending (position 140) |
| 2026-12-02 09:28-10:12 UTC (01:28-02:12 PST) | `the-launcher-returns-while-its-round-runs` (position 141), third `land: pr` round | **43.8 min wall, 30.66 min measured**, worker `exit=0`; PR #7 → `0.201.5`; rebuilt 1m 20s; recorded by `-Finish` in one write |
| 2026-12-02 10:15 UTC (02:15 PST) | the identical **piped** start on `0.201.5` | **1 s** (before the fix: blocked past 180 s); the round it started claimed its row 5 s later |
| 2026-12-02 10:15-10:38 UTC (02:15-02:38 PST) | `the-launchers-warning-path-is-run-and-its-stop-is-timed` (position 142), fourth round | **23 min measured**; worker green (495 checks) — but the driver's gate verdict was **red with nothing written under it**, and master plus the tree measured green afterwards |
| 2026-12-02 10:51 UTC (02:51 PST) | `0.201.6` landed by hand through the driver's own merge code | `Find-VersionEdits` clean → `Write-MergedVersion` `0.201.5 -> 0.201.6` → merge `5068c47`; post-merge `cargo test` exit 0; release build 1m 30s |
| 2026-12-02 17:21-18:05 UTC (09:21-10:05 PST) | `a-red-gate-keeps-its-reason` (position 143), fifth round | **43.64 min measured**; blocked with the same empty red; the kept tree measures **exit 0, 826 passed, 107.6 s**; its worker measured the 20 s WMI process enumeration that holds 7 pre-existing checks red |
| 2026-12-02 19:40-20:05 UTC (11:40-12:05 PST) | `process-enumeration-does-not-take-twenty-seconds` (144), sixth round | 24.8 min measured; blocked with the same empty red; suite **496/496** and `cargo test` exit 0 measured by hand in the kept tree |
| 2026-12-02 20:18 UTC | `0.201.7` landed through the driver's own merge code | merge `fb3b811`; rebuild 1m 20s; worktree and branch removed |
| 2026-12-02 20:32 UTC | `0.201.8` landed the same way | trunk merged into its branch first (clean); suite **520/520** on the merged branch; merge `ecd9e68`; rebuild 1m 18s |
| 2026-12-02 20:45-20:58 UTC (12:45-12:58 PST) | `the-pin-has-a-chord` (145), seventh round - **the first landing nobody made** | 8.82 min measured, `done=1`; `Ctrl+Shift+P` through the same `toggle_pin`, `cargo test` exit 0 (829); smoke names its own file; **rebuild FAILED: `'cargo': The handle is invalid. (os error 6)`** while the same command by hand finished in 1m 31s |
| 2026-12-02 21:20-22:19 UTC (13:20-14:19 PST) | `the-landing-rebuild-runs` (146), eighth round - **the first refusal that named its check** | 42.32 min measured; `refused to land: … its acceptance fails on the branch :: CHECK FAILED: the version fixture has a lock file cargo wrote`; no PR opened; the kept tree re-ran **535/535** green, so the refusal was transient |
| 2026-12-02 22:34 UTC | `0.202.1` landed by hand, branch as it stood | merge `3eb4356`; rebuild 1m 21s; row recorded with `verified_commit=3eb4356` |
| 2026-12-02 23:19-23:52 UTC (15:19-15:52 PST) | `a-fixture-that-fails-says-why` (150), ninth round | **timed out at 30 min with 1 commit** ("the clock is not a verdict on the work"); the smoke then ran one second later and reported **2 failures on a green trunk** — the same suite alone: 829 passed, exit 0, 110.8 s, and the two tests alone: 8 passed. Re-queued at medium/45 with its half-done tree dropped |
| 2026-12-03 00:06-00:19 UTC (16:06-16:19 PST) | `the-count-is-not-a-hostage-of-the-base` (151), tenth round — **the first landing whose rebuild ran** | 7.62 min measured, `done=1`; counts stay live with a base armed because one upload yields **N distinct seeds** (the refusal's premise was false); rebuild **exit 0 in 82 s**, installed-binary **4/4** — 0.202.1's handle fix working; smoke exit 0, 873 lines; trunk `94b218e`, `0.202.2` |
| store | the queue now | **157 rows: 147 landed, 10 pending** (147 page refresh, 148 market sweep, 149 re-vote, 150 silent fixture, 152 smoke race, 153-156 image models, 157 changelog line) |

What those numbers say about cost: a medium row is **30-45 minutes of wall clock** and one worker session. The same row
run by hand in an interactive session took 62.8 minutes and a person watching. The difference is not the work; it is
that nobody was waiting for a decision between steps.

## What has failed, and what each failure closed

| date | failure | closed by |
|---|---|---|
| 2026-11-11 | a finished task called a timeout — the clock was a verdict on the round, not the work | measured bands (small 25 / medium 40 / long 75 min), timeout commits and reports the branch's commit count |
| 2026-11-12 | a refused merge read as a conflicted merge (`0 conflicted path(s)`) | zero conflicted paths means nothing was merged: the row returns to pending and the branch is kept |
| 2026-11-12 | three rounds killed by a ledger write (`another process holds it`) | 200 × 250 ms writer retries, a reader that shares delete |
| 2026-11-12 | two workers made each other's benches red | `--test-threads=1` **and** the named mutex `Global\iimage-plan-benches` across processes |
| 2026-11-27 | the driver outlived its round on a stale heartbeat | 0.201.2: driver owns its pid, quiet clock counts work not tree writes, artifact holder named |
| 2026-12-01 | a stop that could not kill its session ended the round | 0.201.3: `Get-TaskkillVerdict`, pid named, verdict still formed |
| 2026-12-01 | a worker wrote `done` for a row nothing had landed | 0.201.3: `Set-RowDone` after the read-back; `refuseDone` in the store |
| 2026-12-02 | a merged pull request was a hand record; the queue could not say what the trunk carried | 0.201.4: `plan-status.ps1 -Finish`, one store write at the merge commit, refuses off-trunk, idempotent on retry |
| 2026-12-02 | the launcher blocked its caller under a pipe for the round's whole life | 0.201.5: `Start-Process` inherits handles, so the driver held a copy of the caller's pipe (handle 3180, `TypeIndex 42 (File)`, inheritable); `Clear-InheritableHandles` before the spawn — piped start went from >180 s to **1 s** |
| 2026-12-02 | a red verdict destroyed its own evidence and blocked a green row | 0.201.8 (`ecd9e68`): the command's output goes to a named file, silence is reported as unwritten with its exit code, a cut-short gate is `unfinished` |
| 2026-12-02 | process enumeration through WMI costs ~20 s per call, so a Stop cannot meet its own bound | 0.201.7 (`fb3b811`): the tree is read natively — child enumeration **20.3 → 0.26 s**, one Stop **38.1 → 1.4 s**; the 60 s bound untouched, suite 496/496 |
| 2026-12-02 | a landing's rebuild could not spawn `cargo`, and the verdict recorded `done` beside `RED rebuild` | **queued** as position 146: the rebuild runs inside the round, a spawn failure blocks with the error named, and the verdict names the installed-binary gate |
| 2026-12-02 | a fixture threw the failing command's output away, so even a named check arrived without a reason | **queued** as position 150: no fixture step whose success a Check asserts discards its output, and the suite names its fixture root |
| 2026-12-02 | the master smoke ran one second after a timeout and raced the orphaned session's own tests, reporting two failures on a green trunk | **queued** as position 152: the smoke waits for the timed-out session's cargo/rustc to be gone and takes the same `Global\iimage-plan-benches` desk the gate takes |

### The first landing nobody made (2026-12-02, seventh round)

Position 145 (`the-pin-has-a-chord`, feature, small) ran 12:45:18-12:58:23 — **8.82 min measured**, `done=1 blocked=0`
— and landed `0.202.0` itself: version bumped, merged, pushed, tree removed, and the row written `done` with
`verified_commit=679cafc21` by `Set-RowDone`. First round in this record where a person did not land anything.

The same log shows the two fixes that made the verdict trustworthy:

```
master smoke: passed - 'cargo test -- --test-threads=1' in C:\Users\kevin\iimage, exit 0 after 100.5 s,
  870 line(s); full output: C:\Users\kevin\iimage\logs\gate-master-20261202-125826-394.txt
master smoke: tests_ok=True
```

That is 0.201.8's rule doing its job — a verdict that names what it ran and where the output lives — and the false red
is gone, which is 0.201.7's native walk. `tests_ok=True` had been `False` (or absent) for three rounds.

**And one red thing shipped with it**, which is the next row: the rebuild the landing owes could not spawn cargo —

```
rebuild FAILED: cargo build --release exited 1: error: command failed: 'cargo': The handle is invalid. (os error 6)
 - the installed binary is behind the tree, which gate-installed-binary reports
row: the-pin-has-a-chord is done at 679cafc21
done: the-pin-has-a-chord (... RED rebuild FAILED ...)
```

— where the identical command by hand on the same trunk finished in **1m 31s**. The verdict chose the branch 0.200.0's
defect 4 allowed (record `RED` in the same line as `done`), and measured tonight that branch lets a landing ship a binary
that does not match its tree. Queued as position 146.

### A red verdict with no reason (2026-12-02, the fourth round)

Round four ran position 142 (small, 30 min) 02:15:15-02:38:19 — 23 minutes measured, `done=0 blocked=1` — and its worker
finished green: 495 checks on its own suite, `exit=0`, commits `071e44f` and `e2d704f`. The driver then wrote

```
test: 'cargo test -- --test-threads=1' failed in the task tree; its last lines:

blocked: the-launchers-warning-path-is-run-and-its-stop-is-timed - cargo test failed
master smoke: tests_ok=False
```

The header has nothing under it: the only evidence of the red was not written anywhere. Measured the same hour, all
three were green — **master** `cargo test -- --test-threads=1` exit 0 in 101 s; **the kept tree** exit 0, 826 tests,
175.8 s; and **the driver's own call shape** reproduced in that tree (`Invoke-Expression`, `2>&1`, `$LASTEXITCODE`):
`ok=True`, 863 output lines, 100 s. The round's own clock says why: the verdict was written **4 seconds** after the
session ended, and a cold gate measured **175.8 s**, so the gate was cut short or never ran — and neither possibility was
recorded.

That is the worst shape a verdict can take for a loop whose whole claim is *the tree decides*: the tree said green, the
line said red, and the reason was thrown away. The row was landed by hand through the driver's own code —
`Find-VersionEdits` (the branch states no version), `Write-MergedVersion` (`0.201.5 -> 0.201.6`), `git merge --no-ff` =
`5068c47`, post-merge `cargo test` exit 0, release build 1m 30s — which is the recovery this defect should not require.

**And one rule about this machine's changelog, learned in the same landing:** the README's `Version x.y.z` line is the
**first sentence of the row's note**. The first landing shipped `Version 0.201.6 — Named by the row that fixed the pipe
block (0.201.5, PR #7)…`, because that note opened with provenance rather than with what shipped. Nothing was pushed; the
note was corrected and the landing redone. Whoever writes a row's note writes the changelog line, so it opens with the
change.

### The layer under it: process enumeration costs twenty seconds (2026-12-02)

The row written to fix the empty verdict was itself blocked by a red gate with an empty tail — the second in a row — and
its worker found the machine-level cause instead of guessing at the driver. Measured by the worker and repeated here:

| query | rows | time |
|---|---|---|
| `Get-CimInstance Win32_Process` (unfiltered) | 620 | **19.7 s**, then **19.8 s** |
| the same with a `-Filter` | 0 | 0.0 s |
| `Get-Process` (native) | 620 | **0.4 s** |
| `Get-CimInstance Win32_Service` | 313 | 0.3 s |

Every child-process walk in the loop pays that twenty seconds **per call**: the launcher's `Stop` measured 36.8 s
internally and 56.8 s to the caller's EOF against a 60 s bound, and seven pre-existing suite checks went red in a file
the row was not allowed to edit. So the loop's supervision was, on that machine, priced by WMI's process provider rather
than by the work — and a red gate is what that looks like from above.

Two lessons, both now in the queue rather than in prose: **read process trees natively** (0.4 s vs 19.7 s), and **do not
widen a bound to make a check pass** — a check made green by relaxing its window is the failure, not the fix. The row
that fixes it (`process-enumeration-does-not-take-twenty-seconds`, iimage position 144) is queued *ahead* of the
empty-verdict row, because that row's own acceptance cannot go green while this is true.

### Three false reds, and how the loop got out (2026-12-02)

Rounds four, five and six each ended the same way: the driver reported `cargo test failed` with **nothing under its last
lines**, and each tree measured green when run by hand — 826 tests passing in 84, 107.6 and 84.1 s. The driver's own gate
was the untrustworthy part, and it was writing no evidence about itself.

Two rows were built against that, deliberately **ahead of** the one that fixes the verdict layer, and both were landed
through the driver's own merge code after a person measured both gates:

| version | merge | measured before the merge | after |
|---|---|---|---|
| `0.201.7` | `fb3b811` | suite **496/496** (436.9 s), `cargo test` exit 0 (826 passed, 84.1 s) | child enumeration 20.3 → **0.26 s**; one launcher `Stop` 38.1 → **1.4 s** |
| `0.201.8` | `ecd9e68` | suite **520/520** (570 s), `cargo test` exit 0 (826 passed, 84.7 s) | a failing gate's output goes to a named file; silence is *unwritten* + exit code; a cut-short gate is `unfinished` |

**The recovery rule, stated because it will happen again:** when the *verdict layer* is the defect, a retry is not a
recovery. What worked was the driver's own merge code — `Find-VersionEdits`, `Write-MergedVersion`, `git merge --no-ff`
— plus a measurement a person can re-run, and neither row was landed with a widened bound or a relaxed check. And the
fix for the verdict layer had to land *despite* the verdict, which is why it went second: the row that records why a gate
failed could not pass its own gate while the enumeration defect held seven checks red.

One more measured correction, from the enumeration row: **a `-Filter` on `Win32_Process` is not a fix** (18.5 s, 20.7 s,
19.3 s re-measured, against 0.3-0.4 s native). The premise in the acceptance that filtering was free was mine, and the
row corrected it in its own note rather than only in its log.


### Closed: defect 6, and the command that closes it

`land: pr` opens a pull request, removes the tree, sets the row `blocked` with `review: pull request <url> awaits a
merge`, and stops. Nothing read that back: `Set-VerifiedCommit` had one caller — the driver's own merge — no code ran
`gh pr view`, and `plan-status.ps1` took no commit field. A merged PR was a hand record, and the queue could not tell
"merged last night" from "waiting since Tuesday".

It was held back until PR #5 merged, on purpose: its fix is in the same five files that row changed. **Queued 2026-12-02
as position 140, ran 00:12:32-00:45:11 (21.38 min measured), landed as PR #6 and merged at `fd128c658` as
`0.201.4`. The command it shipped:

```
scripts/plan-status.ps1 -Finish <row-id>
recorded: <id> is done at fd128c658, the merge commit origin/master holds for .../pull/6 - status, commit and finished in one write
already:  <id> is done at fd128c658, which origin/master carries - nothing was written
```

Those two lines are the first and second run of the command on its **own** row: the store (`plan-state.ts finish`) owns
the rule, refuses when `origin/master` does not carry the branch while naming the branch and what the trunk holds, and
answers a retry with "already … nothing was written" — the retry/idempotent/announce triple, measured on the real store
rather than a fixture. `plan-status.ps1` also gained `== awaiting review ==`, which lists each `review:` row's
pull-request url and whether the trunk carries its branch, from git and the store, with no network call.

Limits the row named itself: a **squash merge** or a **deleted head branch** still needs the explicit `set` write, and
the driver does not poll GitHub — so the merge is still a person's act, and now its record is a command instead of a
transcription.

## Porting a repository onto the loop (measured 2026-12-02, on fc)

Being in `devloop.json` is not being drivable. `fc` was registered for weeks with `test = node tools/checks.mjs
--strict` and still could not run a round, because it had a one-file ledger and no row/status split; and its work sat on
an **unpushed branch of a second clone** (`projects/fc/fc`, `plan/agent-worker-platform`, 2 commits). The whole port took
one worker pass and looked like this:

1. **push the branch first**, from whichever clone holds it — an unpushed branch is work that does not exist;
2. `powershell -File C:\Users\kevin\plan-loop\scripts\migrate-ledger-to-rows.ps1 -Repo <path> -Check` then `-Write`: one
   `docs/rows/<id>.json` per row, and the index regenerated;
3. `bun C:\Users\kevin\plan-loop\scripts\plan-state.ts sync --repo <path>` — the store starts empty and adopts the rows;
4. **ignore both** the store and the view (`/logs/plan-state.db*`, `/docs/PLAN.json`), because status must not travel
   through a merge;
5. verify with `migrate-ledger-to-rows.ps1 -Check` (fc: *"108 row field(s) compared … byte-identical"*,
   *"the index is in sync … reproduces all 12 row(s)"*), then `plan-status.ps1 -Repo <path>`
   (`pending 11 | done 1 | blocked 0 of 12`), then the project's own gate (`node tools/checks.mjs --strict` → **31
   passed, 0 failed, 0 skipped of 31**, exit 0).

**The one trap, and it bit on the first try: `.gitignore` does not untrack a file, and a merge resurrects it.** The
canonical clone ran `git rm --cached docs/PLAN.json`, then merged the branch — which still *tracked* the view — and git
auto-resolved by **restoring the file to the index**. The fix is to `git rm --cached` again *after* the merge and amend
the merge commit; a port that stops at the merge ships a tracked view and the collision the split exists to prevent comes
back with it.

## Moving the queues while nobody is watching (2026-12-02)

A `land: pr` row stops the loop by design and waits for a person. With nobody present that pause is however long the
person is away, so a **keeper** was written to take the pause out of the middle of a four-hour window:
`omp-scratch\keep-going.ps1`, launched detached, log at `omp-scratch\keep-going.log`.

What it does, in one loop: **waits while any driver is alive** (one worker at a time, the machine rule); **lands open pull
requests only when the pull request's own body says both gates exited 0** — the driver's verdict, not the keeper's — then
fast-forwards the trunk, rebuilds the release binary, and records the row with `plan-status.ps1 -Finish`; otherwise
**starts one round** through `tools/rounds.ps1 -Only <project>`, **alternating iimage and fc**, with the turn kept in
`keeper-turn.txt` so a restart cannot put one project ahead for ever — trying iimage first every cycle starved fc for four
hours on 2026-12-02 while iimage had nine pending rows; and refreshes the dashboard after each landing.

What it refuses: merging anything whose gate line is red or missing; touching a row whose acceptance failed; running two
rounds at once; installing or downloading anything; deleting a branch someone may be reading.

**Why `rounds.ps1` and not the launcher**: the launcher splits `-Arguments` on whitespace, so a project whose test
command has spaces in it — fc's `node tools/checks.mjs --strict` — would be judged by iimage's `cargo test` and fail for
the wrong reason. The fleet runner reads each project's own `test`, `branch` and `budget` from `devloop.json`.

The honest limit: a keeper can land work, but it cannot judge a *new* kind of failure. A round that blocks for a reason
nobody has seen still needs the reason read by a person, which is what the gate's own output file is for.

## Above the loop: the fleet layer

`scripts/run-plan.ps1` drives **one** repository. Four tools in `harness-lab/tools/` sit above it, and each exists
because assembling a night by hand failed:

| tool | question it answers | the failure behind it |
|---|---|---|
| `rounds.ps1` | every registered project, **one at a time**, one line per project | a night assembled by hand lost two things: a project whose round was running looked the same as one that had finished, and the machine's memory held two |
| `devloop.ps1` | "is this repository drivable at all?" — read-only, one table | a project is queued as work and turns out to have no rows or no suite to judge them |
| `nightly.ps1` | the deterministic gates first, then the app-driven ones | the app-driven gates start a process, so they run deliberately and never inside the unattended sweep |
| `round-watch.ps1` | "is this round still making progress?" | measured 2026-12-01: a watcher that grepped for `done:` in the round's log saw an older `claim refused` line, and a caller's own timeout killed a working round; the watcher now reads the heartbeat and the tree, not a needle in a log |
| `worker-dashboard.ps1` | one row per project, each carrying its heartbeat's age | `running` as a claim with a timestamp beside it, so a stale ping shows as stale |

**Frozen evidence is skipped before selection (2026-12-19).** `devloop.json`'s `noRounds` lists path prefixes whose
trees are frozen evidence: `rounds.ps1` refuses any project there (`frozen evidence tree - read-only by rule`), and
the two selectors above it now apply the same case-insensitive prefix rule before choosing, so a frozen project costs
no tick. `tools/fleet-round.ps1`'s rotation prints `skip project <name>: frozen evidence tree under devloop noRounds
- the rotation looks at the next project` and continues to the next candidate; `tools/overnight.ps1` removes those
projects before ranking by pending count and prints the skip into its log. Measured 2026-12-19: at 06:59 the rotation
picked diagram-bench (`C:\Users\kevin\ai_bench\image-models-20261020`, under the `ai_bench` prefix) and `rounds.ps1`
skipped it, and at 07:14:43 and 07:29:46 overnight called `fleet-round.ps1 -Only diagram-bench`; both selectors now
skip it before selecting. `tools/test-fleet-round-frozen.ps1` covers the rotation skip, the all-frozen answer
(`skip=true`, no rotation line) and the overnight selector.

**A watcher is code with its own defects, and it must fail visibly.** Measured 2026-12-02 on the round above: the first
watcher polled `tasklist //FI "PID eq <pid>"`, which this shell rejects as an invalid option — so its `grep` never
matched, the loop fell through on the first poll, and it announced `DRIVER EXITED` five minutes into a healthy round.
The replacement used `Get-Process -Id`, polled every 20 s, and printed `STILL ALIVE after N minutes` when it reached
its cap instead of an exit it had not seen. A watcher that cannot distinguish "gone" from "my probe is broken" reports
the loop's most alarming fact as its most common one.

**The launcher has the same shape of defect, measured the same night.** `scripts/run-plan-bg.ps1 -Action Start` behind a
pipe does not return until the round is over: at 00:12 the driver started correctly (`pid 1164256`, its row claimed 5 s
later, heartbeat live) while the caller's `… Start | tail -12` never saw EOF and its own tool killed the caller at
**180 s**. `-Action Status` through the same pipe returns in **16 s**, so the pipe is not the cause — the successfully
started detached tree keeps the caller's stdout open. Start it bare or redirect it to a file, and never put it behind a
timeout that would kill the launcher mid-round; that class of accident is what `round-watch.ps1` exists to make visible.
The mechanism is *unconfirmed* (the redirects should have separated the handles); the behaviour is measured with a control
that starts a round correctly, and the practical rule does not depend on the mechanism: the same command **unpiped**
next morning returned in **1.11 s** with `started: pid 1120384` and its log path, and the round it started claimed its
row 5 s later. Piped: blocked past 180 s. Unpiped: 1.11 s.

**Fixed the same night as 0.201.5, with the cause measured rather than assumed.** `Start-Process` creates the driver with
`bInheritHandles` true, so the driver received every inheritable handle the launcher held — including a second copy of
the launcher's stdout, which *is* the caller's pipe write end. The redirects were never at fault (the child's own output
was in the log file in both shapes). The probe read a sleeper's handle table from outside with
`NtQueryInformationProcess(ProcessHandleInformation)`: **handle 3180, `TypeIndex 42 (File)`**, inheritable, equal to the
spawner's `GetStdHandle(-11)`. `Clear-InheritableHandles` clears `HANDLE_FLAG_INHERIT` on every handle before the spawn,
and announces when the table cannot be read. The probe went from "no EOF in 8 s" to "EOF after 1.1 s" with the sleeper
still alive; **the production path went from >180 s to 1 s** on the identical piped command. Four cases in
`test-plan-dispatch.ps1` now cover Start behind a pipe, the single driver and its pid file, Stop behind a pipe, and the
handle probe — the instrument the wrapper never had.

**Still open, running as iimage position 142 at the time of writing:** the announce path is not exercised by any test,
and `-Action Stop`'s 47.2 s under load (inside its 60 s bound by ~13 s) is an inference from a passing test rather than a
number the launcher prints.

## What a person still decides

Only four things, and each is a disclosure or resource decision rather than a code question:

1. **Merging a pull request.** `land: pr` is the default for any row that touches `scripts\*.ps1` (it judges every other
   row) or declares more than a handful of files (`Get-TaskLandDecision`, `Test-TaskPrDriverFile`). Since 0.201.4 the
   record is not part of the decision: `plan-status.ps1 -Finish <row>` writes it at the merge commit the trunk holds.
2. **Whether to publish.** Visibility of a repository, a release, a site.
3. **Whether local inference runs while a worker does.** One inference workload at a time; no model resident while a
   round runs.
4. **Starting and stopping the loop.** `-Action Start` / `-Action Stop` — a machine-wide commitment, not a per-row one.
   Start it **bare or redirected to a file**, never behind a pipe or a timeout (measured 2026-12-02, above).

## Commands

```powershell
# start detached, two rounds at most, one hour - bare, not piped
powershell -NoProfile -File scripts/run-plan-bg.ps1 -Action Start -Arguments '-Max 2 -Minutes 60'

# watch without touching the tree (safe while a round runs)
powershell -NoProfile -File scripts/run-plan-bg.ps1 -Action Status
powershell -NoProfile -File scripts/plan-status.ps1 -Repo C:\Users\kevin\iimage

# queue work: a row spec is a tracked file, then the store syncs it
bun scripts/plan-state.ts sync --repo .

# record a merge you approved, once: status, merge commit and finished in one store write.
# refused while origin/master lacks the branch; a retry answers "already ... nothing was written".
powershell -NoProfile -File scripts/plan-status.ps1 -Finish <row-id>

# the older explicit form, still needed after a squash merge or a deleted head branch
bun scripts/plan-state.ts set --repo . --row <id> --status done --note '<one line>' --field verified_commit=<merge sha>

# prove the loop
powershell -NoProfile -File scripts/test-plan-dispatch.ps1
powershell -NoProfile -File scripts/test-run-plan-worktree.ps1
powershell -NoProfile -File scripts/test-plan-rows.ps1
```

A round replaces the shell's own authority on purpose: the acceptance command is the verdict, the trunk is the
completion record, and the only claims that count are the ones the store can check against the tree.

## The unattended keeper rotates over the registry (2026-12-03)

`%TEMP%\omp-scratch\keep-going.ps1` no longer knows two projects by name. It reads `harness-lab/devloop.json`, starts
after the project it ran last (persisted in `keeper-turn.txt`), and takes the first entry with a pending row. Two
consequences that were measured on the first night: a repository added to the registry is picked up without restarting
anything, and an entry that is not a git work tree costs one skip line per rotation (`iimage-master-0950`, 14 pending rows
in an archive, was removed from the registry rather than run).

Stopping it is a file, not a one-liner: `stop-keepers.ps1` assembles its match pattern from pieces (`'keep' + '-going.ps1'`)
because a `powershell -Command` that contains the pattern it searches for matches itself and dies mid-line.

## The seam the keeper must not cross: a PR that changes the judge (2026-12-03)

`keep-going.ps1` lands any open iimage PR whose own body carries a clean verdict. On its first night it landed **#13**,
a change to `scripts\measure-models.ps1` — the script that judges every row. The driver had refused it on purpose and
said "a person merges it" in the log, but nothing told the keeper to skip it, so the supervisor approved a change to its
own judge. That is the seam a score's machinery must not cross, and one of the few seats Anthropic's Python-to-Rust talk
kept a human in (transcript 01: an engineer review on every inner-loop PR).

The fix is a label, not a sentence in a log: the driver diffs the branch against the trunk and adds **`needs-human`** to
any PR touching `scripts\` or `.github\`; the keeper skips labelled PRs by name and writes "left for a person" to its log.
Everything else is still landed unattended. Verified: `scripts\gate-land-pr.ps1` 13/13, and a probe branch touching
`scripts\__probe.txt` is classified judge-touched.

Lesson for any future supervisor: **a policy a machine writes into a log is not a policy the machine obeys.** If an
actor must not do something, the refusal has to be visible to that actor (a label, a field, an exit code) — prose in a
log file is read only by the person who was asleep.

## The fleet shares one machine: what to watch while it runs (2026-12-03)

The 08:24 reboot was not only a GPU event: **Kevin reports runaway python, bun and chrome processes alongside extreme
slowness**, and a wedged `nvidia-smi` was the symptom I happened to see. Renders are the heaviest thing a round can start
(a candidate render row pulled ComfyUI up at 6.3 GB and ran `tools/render.py --seeds 101,102` under an omp worker), so a
fleet run is watched, not trusted.

`%TEMP%\omp-scratch\cpu-gpu-monitor.ps1` writes one line a minute to `cpu-gpu-monitor.log`: CPU %, free physical, commit,
GPU used/total/util/temperature, the counts and RAM of `python`, `bun`, `chrome`, `node`, `msedge`, `powershell`, and the
top three processes by RAM. It warns — and never kills, because no script on this machine stops an unrelated app — when:

| threshold | why it is the number it is |
|---|---|
| free physical < **6 GiB** | the lab's own gates start at 9 GiB for inference; 6 GiB is the point where Windows starts to page |
| python total > **12 GiB** | ComfyUI plus a render model sat at 6.3 GB healthy; 12 GB is where last night's growth became the problem |
| chrome > **30 processes** | the browser is the usual co-culprit in "extreme slowness" reports |
| `nvidia-smi` silent for 8 s | the card is wedged (it was, 02:07-08:24) — stop the fleet rather than write verdicts into it |

Two habits that came out of the same night: **WSL is shut down when idle** (it held 774 MB after the reboot and
`wsl --shutdown` returned 3 GiB to the free figure), and a GPU-needing registry entry is skipped by name when the probe
fails rather than started into a dead card.

## The keeper-landing audit, attempted on 2026-12-03 and what it can honestly say

The plan was to compare keeper-landed merges against hand-landed ones by defect and revert rate. The measurements:

- **Zero reverts** since 2026-12-02 (`git log --grep=Revert` over the repository that has the traffic, iimage), across the
  eight merges in that window, six of them keeper-landed (#8-#13).
- **Counting "follow-up commits" by touched file does not work here**: every merge bumps `Cargo.toml`, `Cargo.lock` and
  the README's version line, so the number is a count of bumps, not of repairs. The naive query returned 9-21 per merge
  and meant nothing; it is written down so nobody runs it again and believes the number.
- **What did fail, failed in the verdict layer, not in the landed code**: three blocks in one morning, all false - a
  transient 502 on one citation, a declaration compared against the trunk instead of the branch, and a gate's own flags
  dropped by the acceptance extractor. Each was fixed at the checker; none was a worker's defect. One merge (#13) needed
  a hand merge for the same reason (a false red), not because its change was wrong.

**The honest verdict on the audit itself: inconclusive, and the sample is the reason.** Six merged pull requests cannot
support a defect rate. What the data does support is narrower and worth keeping: no landed change has been reverted, and
every stop in the window was a checker mistake - which is the opposite of the risk the audit was written to look for
(a keeper merging bad work), and argues that the next effort belongs in the verdict layer rather than in more supervision.

## Queued 2026-12-03: the fleet does not pass -FrozenTests

`run-plan.ps1` can freeze the trunk's test files before the gate (`-FrozenTests`), and it now refuses a branch that
**deletes** an assertion or a `#[test]` by name - that half is always on. The frozen half is not: `tools/rounds.ps1`
never passes the flag, so every unattended round still runs the tests the branch carries, and the protection is only
against deletion, not against a weakened body that keeps the assert and loosens it.

**The row:** `rounds.ps1` passes `-FrozenTests` for every project, with an opt-out in the registry (`"frozenTests": false`)
for a project whose gate cannot work that way; a round's finish line then carries `tests frozen at <base sha>` for every
project, which is what makes "which tests judged this branch" answerable from the log alone. Acceptance: a fixture round
whose branch weakens an assertion inside a test body lands RED with that test named, and one that adds a test lands
unchanged.

**Why it waits:** it changes the gate every round runs, and a red gate where the branch was green is the intended effect -
worth doing deliberately, with the first rounds watched, not in the middle of a queue of unrelated rows.

## Do not hand-bump a version while the loop is running (2026-12-03)

Twice this afternoon a hand-made version bump collided with the driver's own. The loop merges a row and bumps
`Cargo.toml`, `Cargo.lock` and the README's version line as part of that merge; a session that read the file *before* the
merge and replaced a literal afterwards changes nothing (the literal is gone), and a commit whose subject names a version
the tree does not carry is a record that lies - one such commit exists today (`f4fb05f`, subject 0.212.1, tree 0.213.1).

The rule: **read the version from the tree at the moment you bump it, replace exactly what you read, and verify the
subject matches `Cargo.toml` before committing.** If a bump seems not to have taken, `git show <commit>:Cargo.toml` says
what actually landed; do not assume the working tree was the one you edited.

## Queued 2026-12-03: the worktree suite is 6 of 104 red on master

`scripts/test-run-plan-worktree.ps1` - the suite that covers the driver's own worktree lifecycle - reports **6 of 104
checks FAILED** on master, and the same six on the parent commit (measured twice at 17:06 and 17:08, the failing sets
identical apart from a temp path in one message). The loop's gate is `cargo test`, not this suite, so a red suite has been
invisible: any regression it *would* catch is already covered by noise.

The six, as they stand: "the round still finishes a task", "the third task ran in its own tree", "the work that failed is
still readable in the kept branch", and three more in the same family. **The row:** each is either a stale expectation
(the driver's behaviour changed and the fixture did not) or a real defect; say which, per check, in the file, and bring the
suite to 104/104 - a check list that is red on master cannot guard anything.

**Why it matters more than the number:** this is the third red-but-unnoticed artefact today after the audit's method and the
`-FrozenTests` default. Our own instruments are not covered by the gates they serve.

## A merge approval is keyed to the pull request head it reviewed (2027-01-02)

Source: HARNESS-NEWS-2027-01-01 shortlist 3, arXiv 2612.50241 "XTwin" - TOCTOU target drift across timeouts, crashes
and human approvals is fixed by keying the irreversible side effect to an approval identity so a drifted target cannot
execute. The manager's merge of a held pull request was authorised by row state alone: nothing tied the authorisation
to the head SHA the manager actually reviewed, so a PR that gained a new head between review and merge merged without
being re-read. The memo signature already names held PRs as `repo#number@head`, so the identity form was established;
what was missing was a recorded approval at that identity and a check against the current head.

The rule, now in `tools/manager.py`:

- **The approval identity** is `approval_identity(repo, number, head)` = `<repo>#<number>@<head>`.
- `record_merge_approval(root, repo, number, head, who, note='')` records it in `docs/reviews/merge-approvals.json`,
  commits that one path and pushes when a remote exists; a repeat of the same repo+number+head is idempotent
  (`changed false`) and writes nothing. CLI: `python tools/manager.py --approve-merge REPO --pr N --head SHA --text WHO`.
- `approval_check(root, repo, number, current_head)` returns `{allowed, identity, reason}` and allows only an exact
  repo+number+head match. A drifted head is refused naming **both** the approved and the current identity; an
  unapproved target is refused naming its own identity; an approval never matches the same number in another repository
  or another number. CLI: `python tools/manager.py --check-merge-approval REPO --pr N --head SHA` exits 1 on refusal
  and prints the reason.
- `python tools/manager.py --selftest-approval` proves the identity, the drift refusal and the same-target allow
  offline against a throwaway git repository.

A held pull request is merged only at the head identity that was approved: the manager records the approval after
reviewing it, and a new push that changes the head is a drifted target the check refuses by name.

## Prove a project is drivable before the fleet points at it (2026-12-04)

`tools/check-project-drivable.ps1` creates a throwaway worktree at a project's trunk, links the stores its registry entry
declares, runs its gate there, and compares the result with the same gate in the main checkout. A gate that passes in main
and skips or fails in the tree is the verdict **NO**, with the skip count named.

Built because fc blocked **three rows in a row** for three different environment defects and none for its own code: no
`node_modules` in a bare tree (31 skips read as failures), the registry naming the tracked `apid/` instead of the ignored
`apid/node_modules`, and a deregistered directory left by a surviving junction. Each was found by a person reading a block,
after the row had been spent. Measured on fc 2026-12-04: **36 passed, 0 failed, 0 skipped in main and in a task tree** -
drivable, in four minutes, before a round.

Its own three bugs are the same lesson again, and are written in its comments: `WaitForExit(ms)` returns false while
redirects drain, `Start-Process -PassThru` leaves `ExitCode` empty, and a command string passed through `-Command` is split
on spaces (`node` sat in a REPL for the timeout). **The output is the verdict; the exit code is a convenience that PowerShell
5.1 sometimes withholds.**
