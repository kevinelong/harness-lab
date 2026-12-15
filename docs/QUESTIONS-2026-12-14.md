# Questions for Kevin, raised by manager cycles 2026-12-14

Numbering continues from `docs/QUESTIONS-2026-12-13.md` (last used: Q30). Each line is a decision the loop may not make.
The cycle continued with the conservative choice in every case.

## Q31 - first-circle PR #1 is superseded: close it, and the version clause is why (extends Q30)

Q30 asked whether a held PR whose row is `done` elsewhere should be marked superseded. This cycle's read adds the one
fact that settles the merge question for #1 and leaves only the close:

- **trunk `4685ad4` is `0.6.0`** (`Cargo.toml version = "0.6.0"`), and `main` already carries the feature;
- the PR states `version: 0.4.0 -> 0.5.0` on four surfaces (`Cargo.toml`, `Cargo.lock`, `version.py`,
  `README.md` `Version 0.5.0 — …`), so merging it **walks the trunk backwards** two minors;
- `mergeable: CONFLICTING` (2 ahead / 6 behind per the 23:59 cycle);
- `gh api …/commits/4d78793/check-runs` answers **`gates` = `failure` (twice)** on the head commit, contradicting the body's
  `Gate result: exit 0`.

Four independent disqualifiers; no merge was attempted. **Closing the PR is the act that ends it** and it is a person's,
because a manager may not delete work it did not create. Until it is closed, every cycle pays to re-read it - which is
exactly Q30's cost.

## Q32 - the assertion detector: an EDITED assertion is reported as a DELETED one (extends Q29; one new constraint)

Q29 already carries the engine defect and the ledger problem, and the 23:59 cycle measured the same block
(`203` assertions on `main` vs `206` on `plan/0008-replaygain`, "the three being rewrites for a 16th cache column").
This cycle's read adds the diff pair and one constraint on the fix:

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

`plan-dispatch.ps1` compares a removed line's trimmed text against added lines **exactly**, so a one-token edit
(`old.split('\t')` -> `fields.len()`, `14` -> `16`) reads as removal. **The new constraint: the fix must not be a fuzzy
matcher.** An edited assertion can hide a weakened one - `14 -> 15` here would be a test bent to fit a bug - so a
similarity threshold trades a false block for a false pass. What is defensible is wording only: quote the removed and the
added form, and say `edited` when the exact text is absent but a same-property assertion is added. The verdict stays a
block. No code was written this cycle: it is an engine change with no ledger (Q29), and its proof is the 352 s dispatch
suite.

## Q33 - lumen `0008-replaygain` is recorded `running` with a dead driver

`logs/run-plan.pid` names pid 28252, which is not a live driver for lumen; `logs/plan-state.db` still says `running`. A
stale `running` is invisible to `next:` and blocks nothing visibly, so it will sit there. The brief's steps 1-2 give a
manager no way to write a row's status, so it was left. Either a person returns it to `pending` (**after** Q29/Q32, or the
same block is reproduced in 763 s), or the claim logic is meant to reclaim it - worth knowing which, because those are
different kinds of safety.

## Q34 - two lumen pull requests await a person but carry no `needs-human` label

`gh pr list --repo kevinelong/lumen --state open` answers **#1 and #2**, both `Gate result: exit 0`, both
`Acceptance result: not run (this row names no executable acceptance)`, both bumping `0.63.0 -> 0.64.0`, and **neither is
labelled**. The ledger does block both rows (`review: pull request awaits a merge`, set by manager cycles 19:29 and 20:14,
marked reversible), but `tools/manager-loop.ps1` sweeps held PRs by **label**, so its `held=1` was wrong for the fleet:
two of the three awaiting pull requests were invisible to this brief.

Two ways to close it, and they differ in cost: the sweep also reads the ledger's `review:` lines (pays a session per PR it
finds), or `run-plan.ps1` adds the label when it blocks on a pull request (costs nothing, and keeps label and store
agreeing). Not changed by a manager cycle - it decides how much the loop pays to read, and Q30 already shows that cost is
real.

## Q35 - a blocked "the merge broke the build" row is not claimable after the row that fixes the build lands

Measured this cycle on fc `c2-4-register-the-export-guard`. Its block is true but its *cause* is a defect the row itself
surfaced: the branch adds only the `sdk-export` registry entry (`spec/sdk/export-test.mjs` alone: `25/26`,
`examples/pong.fc: html hash moved (10391 bytes, pinned 10292)`, 4.3 s), so its post-merge `checks.mjs --strict` is red on
**main's** content, not on the branch's. The fix is queued as fc position 28 (`the-pong-pin-names-what-moved`, accepted
`a5e147f`), and once that lands `c2-4`'s gate goes green — but a `blocked` row is not claimable, so a person must set it
back to `pending` by hand, and `plan-status.ps1` prints `none: no blocked row awaits a merge` in the meantime.

The engine question is whether a block whose reason names a *different* row's defect should carry a `retry_after` (the row
id whose landing makes this one claimable) instead of a bare `blocked`. Cost of not having it: one hand edit per such
block, and the fleet's own queue cannot tell "blocked forever" from "blocked until 28 lands".

## Q36 - a row's title with a double quote breaks the landing merge, and the fleet reads the refusal as success

Measured 2026-12-14 00:22 and 00:31, twice, on harness-lab `the-resident-size-is-read-from-the-loader` (title: `A model's
"runs in N GB" claim is replaced by the loader's own buffer size for our quant`). Both rounds finished their work -
commits `789ccbc`, then `84012b7`, `check-docs` exit 0 - and both were refused at the union:

```
git merge --no-ff plan/the-resident-size-is-read-from-the-loader -m merge plan/the-resident-size-is-read-from-the-loader: A model's "runs in N GB" claim … failed in C:\Users\kevin\harness-lab: merge: in - not something we can merge
```

`-m` consumed only the word `merge`; the words after it became revisions and git stopped at `in`. The message is built as
one array element (`run-plan.ps1:4026`) and splatted (`:563`), so nothing in the driver builds a shell string - the split
is Windows PowerShell 5.1's native-argument re-quoting of an element containing `"`. Portable fix: `-F <tempfile>`. Test:
a fixture round whose row title contains a double quote, beside the others in `test-plan-dispatch.ps1` (~350 s).

The second half is the expensive one. The driver wrote `exit=1 minutes=8` in its own log while `fleet-round.ps1` read the
process exit code as **0** (`plan-run-done.json`: `tasks: 0, refused: []`), so the overnight loop reported two successful
rounds with `pending 37 -> 37`, then took the project out of scope as `stalled`. A refused landing that looks like a
success is retried forever at ~8 unrecorded minutes a time, and tonight it also removed the only project with claimable
rows from the night's rotation.

Question for Kevin: the refusal's exit code is the driver's contract with the fleet - should a refused landing exit
non-zero (so the round is visibly failed), or should `fleet-round.ps1` read the round's own verdict line instead of the
process code? The second keeps the driver's exit semantics and moves the fix into harness-lab; the first is one line in
`plan-loop` and changes what every wrapper sees.

## Q37 - harness-lab's pending-row acceptances pass before the work is done

`docs/PREFLIGHT-HARNESS-2026-12-14.md` (`3ee0b17`, 01:15) classified the 39 pending harness-lab rows: **15 released,
10 refused, 14 unclassified**. The refused class is rows whose acceptance already exits 0 at base, so a round cannot
tell fixed from unfixed; `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` (position 28) is the clearest:
its acceptance text starts with `powershell -NoProfile -File tools/check-project-drivable.ps1 -Only lumen` followed by
prose, the extractor runs only the command, and the checker exits 0 while printing `exit unread ok=0 fail=0 skip=0` -
the vacuous verdict the row exists to remove. The released class includes rows that fail on a usage error from a
partial extracted command (`--harnesses` with no value). Which repair belongs to the manager - rewriting these rows'
acceptances to machine-checkable commands that fail at base - or to a dedicated row that fixes the extractor/rows
audit? Not edited this cycle (10-minute budget spent on measurement); no new row queued because row 28 already owns the
drivability fix and a duplicate would split it.

## Q34 update (01:59 cycle, measured)

lumen #1 and #2 are `CONFLICTING` now, not merely `DIRTY`: the loop landed 0.65.0, 0.66.0, 0.67.0 as direct merges while
both PRs sat unlabelled on 0.63.0/0.64.0, and #2's body still reads `Acceptance result: not run`. Closing them as
superseded, or re-basing them, is a decision for Kevin - the manager may not close work it did not create.

## Q38 - a green self-test asserts the property that failed in production (Q36's lead)

`tools/rounds.ps1 -StopSelfTest` passes: fixture 1 (`tools/rounds.ps1:571`) runs a stand-in driver that exits 1 while
holding a claim and asserts the pass exits 1 and prints `round stopped, exit 1`. Yet the 00:31 round's **real** driver
recorded `exit=1 minutes=8` and `fleet-round.ps1` reported `exit 0` with `pending 37 -> 37`. Both cannot be right, so the
fixture is not reproducing the real exit path - the stand-in is invoked as `-File` (`rounds.ps1:528`) while the production
call nests `powershell -Command "& '$runner' -Repo ..."` (`rounds.ps1:757`), and the runner's own refusal happens behind a
`try/catch` that may reset `$LASTEXITCODE`.

Why no row was queued (02:14 cycle): the only acceptance a row could name today - `rounds.ps1 -StopSelfTest` - already
exits 0 at base, which is the refused-row class Q37 records. Queueing it would spend a round on work no check can
distinguish from nothing.

Question for Kevin: this is the same fork Q36 asks, seen from the other side. If the fix is "the fleet reads the round's
verdict line rather than the process code", the fixture must be rewritten to drive the **real** `run-plan.ps1` refusal
path (a $TEMP fixture repo whose row opens a PR, so the driver refuses without a merge); if the fix is "a refused landing
exits non-zero through every wrapper", the fixture stays and `plan-loop` changes. Either way the test that proves it has
to fail at base, and neither shape exists yet.

## Q39 - a manager cycle's own note edits block the next round, and the fleet has no shape for saying so

Measured 2026-12-14 02:15:48. A harness-lab round claimed `the-resident-size-is-read-from-the-loader`, refused with
`stopped before starting: the working tree is not clean: commit or stash before running the plan`, released the claim, and
finished in 18 s - because this cycle's three note edits were still uncommitted in the tree. `fleet-round.ps1` reported it as
`ran - harness-lab: round finished, exit 0`, the overnight stall rule counted it as stall 2 of 2, and the loop dropped
harness-lab with 34 rows pending. The notes were committed at 02:16 and the loop restarted at 02:16:41 (both verified), but
the window between a cycle's writes and its commit is a window in which every round on that repository refuses.

Three repairs, and only one of them is the manager's to choose:

- **the notes leave the tree during the cycle** (written to a scratch file, moved in and committed at the end) - no window,
  but a crash mid-cycle loses the note. The manager's choice, reversible, and what this cycle did by hand.
- **rounds ignore `docs/` dirt** - forbidden by the rule that a dirty tree must not run; a `docs/` edit can carry a row file,
  which is exactly what a round reads.
- **a refusal is reported as a refusal** (row 48) and **the stall rule counts closings, not counts** (row 53) - both queued;
  together they turn a silent lost night into a line that says which shape it was.

Question for Kevin: keep the scratch-then-commit shape for cycle notes (and, if so, whether `tools/manager.py --say` should
write the cycle note too, since it already commits and pushes), or accept the window and rely on rows 48 and 53 to make it
visible.

## Q40 - a release must not leave the verdict in a kept worktree's ledger (measured 2026-12-14 02:29)

zimage-native's two pending rows are refused every round because each kept tree holds a **staged** `docs/PLAN.json`: the
previous round's verdict (`decide-fate` -> `blocked`, with its note and `finished` time) was written to the worktree's copy
of the ledger and never reached the trunk, which still says `pending`. The visible cost: `refused=2`, `rounds=0`,
`minutes=0.1` at 02:29:13, reported to the loop as `round finished, exit 0` (row 48's reporting defect again).

Clearing the trees is forbidden to a manager ("a kept tree with uncommitted changes"). The engine question: when a round
ends in the worktree, its status write to the ledger must be committed **on the branch that will carry it** or restored -
a release that leaves it staged guarantees the next round refuses. Until that lands, the trees must be cleared by hand
(the refusal message names the two commands) and then zimage-native's README needs the `Version x.y.z` line the bump gate
reads, which is a row, not a checker fix.

Also measured this cycle: a loop started from a manager cycle's shell dies with it (the 02:16 pass was gone by 02:29);
`tools/overnight.ps1 -Until 07:00` runs as a supervised process at pid 198252 and outlives the session (verified: the
`begin: until 2026-12-14 07:00` line is the one this cycle's restart wrote).

## Q41 - the supervised overnight loop died within 15 minutes and left its row `running` with a dead driver

Measured 02:45: pid 198252 (`overnight.ps1 -Until 07:00`, started 02:30:01, log `begin: ... 20 project(s) in scope`)
was gone, and so was the harness-lab driver pid 289008 it spawned (`the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i`,
heartbeat at 02:30:55 with `alive: true`). No error line followed the 02:30:01 `begin:` in `logs/overnight-20261214.log`;
the row is still `running` in the store (Q33 shape). Restarted supervised at 02:46. Why a loop outlives one 45-minute round
in a PowerShell launched detached but not a 15-minute idle window is not established; the heartbeat's `alive: true` was
written by a driver that then vanished with its parent.

## Q41 update (02:59 cycle, measured)

Third death in a row: the 02:45:56 restart from the 02:44 cycle's shell logged `begin`, started the harness-lab round at
02:47:01, and was gone by 02:59 with its driver (row `the-drivability-...` left `running`, `run-plan.pid` 284620 dead).
Each restart from a manager cycle's shell has now died inside about two minutes; the scheduled `omp-fleet-round` tick
outlives cycles (02:59:06 observed). The practical fix is to run the overnight loop as a scheduled task or fully detached
from the session that starts it, not from a cycle shell.

## Q42 - the fleet tick skipped a pending project because it read the generated view before the store (measured 03:43:51)

`logs/fleet-round.log` at 03:43:51: `skipped - first-circle: no pending row`. `plan-status.ps1 -Repo first-circle` the
same minute: `pending 1 | done 6 of 7`, next `the-ci-checks-workflow-fails-on-main-too`. first-circle carries a tracked
`docs/PLAN.json` (mtime 23:54:49) whose tasks show `pending []`, and `tools/rounds.ps1` read that view before the store;
the post-round reader `Get-PlanStateAfterRound` already read the store first. Fixed in `tools/rounds.ps1` (store first;
`-StopSelfTest` fixtures now carry a stale view, PASS). Question for Kevin: the other repositories also keep tracked
`docs/PLAN.json` views (iimage, lumen, fc, harness-lab); regenerate or remove them so no reader can be misled again.

## Q43 - fc c2-4 is still blocked after row 28 landed: main's CRLF checkout, not the pin (measured 2026-12-14 04:46)

Row 28 `the-pong-pin-names-what-moved` landed at 04:41 (merge `f533527`), and main's aggregate gate is green
(`node tools/checks.mjs --strict` 38/38, gate-master 04:43:39-04:46:0x, exit 0). But its block's cause on the main
checkout is unchanged: `node spec/sdk/export-test.mjs` in `C:/Users/kevin/fc` still prints 25/26,
`examples/pong.fc: html hash moved (10391 bytes, pinned 10292)` in 4.2 s. The worker's own evidence file proves the
pins already name `95d36a6`'s LF output and that main's `index.html` is `i/lf w/crlf` (stale checkout before
`.gitattributes`, `core.autocrlf=true`), so `sdk/export.mjs` inlines 10391 bytes on main and 10292 in a fresh LF
worktree. c2-4 registers `sdk-export` into `tools/checks.mjs`, so re-running c2-4 now would make the master smoke red
again; its block stands until the fix row it filed, `the-export-normalizes-page-line-endings` (position 29, pending,
claimable), lands and `node spec/sdk/export-test.mjs` prints 26/26 on main. Then reset c2-4 to `pending`
(`plan-status.ps1 -Set c2-4-register-the-export-guard -Status pending -Note '<measurement>'`; Q35). No manager action
beyond the steering comment `fc/docs/reviews/c2-4-register-the-export-guard-61bd3ddd.md` (`9460e8e`, pushed).

## Q44 - local-llm-lab cannot run a round: three untracked files block the tree (measured 2026-12-14 04:59:05)

The scheduled `omp-fleet-round` tick rotated to local-llm-lab at 04:59:03, claimed
`the-2-bit-qwen4-pack-is-scored-on-the-quality-instrument`, and refused in 8 s with
`stopped before starting: the working tree is not clean: commit or stash before running the plan`. The dirty entries
are three untracked files dated before today:

```
?? instruments/knowledge-deep-mirror/knowledge-deep-corpus-20261010.json  (399643 bytes, 2026-12-11)
?? results/matched-probe-2026-12-12.jsonl                                 (1850 bytes, 2026-12-12)
?? results/matched-probe2-2026-12-12.jsonl                                (1995 bytes, 2026-12-12)
```

- They are not a manager's to delete or commit (not created by the loop), so local-llm-lab's 6 pending rows stay
  unclaimable until Kevin commits them or adds them to `.gitignore`. Queueing a row there cannot help: the row file itself
  would be a fourth untracked file.

## Q45 - first-circle PR #5 is sound but carries the driver's version bump (measured 2026-12-14 06:47)

PR #5 (`the-ci-checks-workflow-fails-on-main-too`) shows `Gate result: exit 0` and `Acceptance result: exit 0`,
`MERGEABLE`/`CLEAN`, both `checks` workflow runs `SUCCESS`, and changes only the CI workflow, gate scripts, row
spec, evidence and notes **plus** `0.6.0 -> 0.6.1` in `Cargo.toml`/`Cargo.lock`/`README.md`/`version.py` written by
the driver on `land: pr`. MANAGER-CYCLE.md rule 4 forbids the manager merging a release-version change, the same
reading as Q31 (first-circle #1, 0.4.0 -> 0.5.0) and Q34 (lumen #1/#2, 0.63.0 -> 0.64.0). So it waits for Kevin.
Question for Kevin: should a driver-written patch bump on a `land: pr` branch keep every such PR out of the
manager's reach (the current reading), or does the policy intent cover only a feature/major bump or a published
release? Until Kevin answers, the conservative choice holds: leave it unmerged.

## Q46 - fc release-check failed on api.github.com's unauthenticated rate limit (fixed 2026-12-14 07:24)

`the-export-normalizes-page-line-endings` was blocked because `node tools/checks.mjs --strict` gave 37/38; the single
failure was `release-check - GitHub answered 403`. Unauthenticated `api.github.com` allows 60 requests/hour per IP and
this machine shares its IP; `gh api` (authenticated) read `v1.0.3-4` at the same moment. Fixed in `3a24972` (token from
env or `gh auth token`, test `tools/release-check-test.mjs`, 2/2), row reset to pending. Question for Kevin: no - fc's
gate is authenticated now, so the 403 cannot recur on this machine; but any CI runner without a token will hit the same
limit, which is worth knowing before it is blamed on fc.

## Q47 - the manager brief's held-PR list collapses multi-PR answers into `System.Object[]` (measured 07:29-07:35)

The 07:29:43 brief read `- held pull requests (needs-human): #System.Object[] System.Object[] (kevinelong/first-circle)`
with two open PRs on first-circle. Reproduced with the script's own `Get-HeldPrs` against live first-circle (PS 5.1):
`held count=1`, `number=[5 1]` type `Object[]`, `title=[both titles]`. Cause: `ConvertFrom-Json` returns a JSON array as a
single non-enumerated object, so `@($raw | ConvertFrom-Json)` yields a one-element array whose element is the whole
`Object[]`; `foreach ($pr in $list)` then binds `$pr` to the array, member enumeration flattens `.number`/`.title`/`.labels`
across all PRs, and one needs-human label anywhere marks every PR in the list held. A single-PR fixture does not catch it
(member enumeration unwraps one element), so the test must answer a JSON array of two PRs, one labelled and one not.
Row 36 `the-manager-counts-a-pull-request-nobody-labelled` owns the same file and test; steering was refused because
the 07:28:55 `the-fleet-sees-a-row-its-view-hides` round is live in harness-lab. No question for Kevin - recorded so the
next manager cycle or row 36's worker has the reproduction; the conservative choice is to leave the code for that row.

## Q48 - a row declaration that omits a file its own acceptance requires blocks otherwise-complete work (fixed 09:00)

fc row 29 `the-export-normalizes-page-line-endings` declared only `sdk\export.mjs`, but its acceptance demands
`node spec/sdk/export-test.mjs` pass on a CRLF checkout, and that test reads raw `index.html` in `pageRegions()` and
its `pageSha256` assertion. The 08:43 round therefore edited both files (commit `b70ad51`), reported 26/26 on LF and
CRLF and 38/38 strict checks, and was blocked at 08:53:26 with `1 file(s) outside the declaration:
spec\sdk\export-test.mjs` (record `5735154`). The scope check was right; the row spec was wrong. Fixed by adding
`spec\sdk\export-test.mjs` to `files` and resetting the row to pending (`7eb88e7`, pushed; store synced). No question
for Kevin - recorded because any row whose acceptance runs a test may need to declare that test, and the driver's
message names the stray file but not whether the declaration or the work is wrong.

## Q45 answer (Kevin, 2026-12-14 09:50) - yes, a driver version bump may be merged

Kevin: "yes to the version-bump merge rule". Contract rule 4 (`docs/MANAGER-CYCLE.md`) and the cycle brief now allow
the manager to merge a held PR whose only extra change is the release version bump written by the driver, when the
bump matches the version rule (minor for a feature, patch for a fix), all surfaces agree (Cargo.toml, Cargo.lock,
README.md, version.py) and visibility, licence and AGENTS.md are untouched; the note names the old and new version.
first-circle PR #5 (0.6.0 -> 0.6.1, gate and acceptance exit 0, MERGEABLE) becomes mergeable on the next cycle
(`aaf995f`). Q34 (lumen #1/#2 conflicting) and Q31 (first-circle #1 superseded) remain a person's close.

## Q49 - a repair row that rewrites a prose acceptance cannot pass preflight itself (measured 10:26)

Lumen's head row 0015-queue is `unclassified` (prose acceptance), and the next eight pending rows are the same. The
brief's repair (a small row rewriting 0015-queue's acceptance to a command that exists and fails at base) needs its
own acceptance to exist and fail at base: lumen has no existing command that fails at base (`scripts/gates.ps1`,
`gate-*.ps1`, `cargo test` all exit 0), and a new `scripts/test-*.ps1` is `unclassified` because preflight requires
the named file at the base commit. Measured: `run-plan.ps1 -Repo C:/Users/kevin/lumen -Main main -Preflight -DryRun`,
base 88231ef, 9 pending, all unclassified (8 prose, 1 names a script not yet at base). Next cycle: either accept a
repair row whose acceptance is a new script (requires relaxing preflight for the row's own new script, a checker
change), or write 0015's acceptance against an existing CLI command that fails at base (e.g. `cargo run -p lumen-cli
-- <not-yet-implemented flag>`). Manager choice this cycle: block 0015-queue, queue no speculative row.

## Q50 - local-llm-lab's six pending rows are completed work; the store re-adopted them pending on 12-13 (measured 12:30)

All 6 local-llm-lab pending rows carry `status: done` in `docs/rows/*.json` (closing commits `01a1d83`, `80bcfc7`, `0d49063`, `c2c731c`, 2026-12-11, all on main), and two still carry `verified_commit` + "merged by a person" notes in the store (`a3b4156`, `df6066c`). The store has them `pending` with `updated 2026-12-13 03:30:21` (four rows lost verified_commit; the-2-bit was claimed at 03:30:22 and released at 08:59:09). Since then every round claims `the-2-bit...`, refuses before starting (`the working tree is not clean`, 3 untracked artefacts, Q21) and releases it - 8 claims today, 0 landed. Manager cycle 12:29 blocked the head row with the measured preflight verdict (placeholder `<qwen4 pack...>` dropped, `--model` argparse exit 2) and queued no repair row (any local-llm-lab row is blocked by Q21; Q49 covers new-script acceptances). Decision for Kevin: (a) commit/ignore/move the 3 untracked files (Q21), and (b) whether the 6 completed rows should be restored to done with their trunk close commits, or their acceptances rewritten to runnable checks.

## Q51 - fc's newly registered sdk-export guard flakes on its first sample under aggregate gate load (measured 15:29)

Row c2-4 registered `sdk-export` in `tools/checks.mjs` (commit `c6e1807`), then the 15:00 round's aggregate gate
(`node tools/checks.mjs --strict`) failed 38/39: `pong.fc: the canvas changes: the first frame is blank`, while the
same line showed `frames null->51, 8/8 distinct canvas signatures` - the loop ran, but sample 0 preceded the first
draw. `sampleExport` (`spec/sdk/export-test.mjs:240`) sleeps a fixed 120 ms after `Page.navigate` before its 8 samples;
re-run alone in the kept tree: 26/26 exit 0, frames 8->60. The block is a real gate red on the branch (not a checker
defect in plan-loop); the fix is to poll until the canvas has drawn (frame is a number / pixels > 0, bounded timeout)
before sampling, in `spec/sdk/export-test.mjs` - outside c2-4's declared files. No repair row queued because a race
fix cannot name an existing command that fails at base (the guard passes fast at base). c2-4 stays blocked; a person or
a follow-up row must fix the sampler and then reset c2-4 pending. Manager choice this cycle: leave blocked, queue
nothing speculative.

## Q52 - harness-lab rounds.ps1 lost double quotes from a quoted test command (fixed 16:01)

Measured 2026-12-14 15:26-15:55: every harness-lab round after the 13:15 devloop change (`cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."`) failed its gate in 0.2-0.3 s with `the gate did not finish - the command never started - no marker was written`, blocking three rows (`the-comparison-reports-time-and-tokens-per-solved-task`, `the-unblock-is-reachable-from-the-desk-cli`, `the-loop-transformer-costs-latency`) and reading `master smoke: tests_ok=False`. Cause: `tools/rounds.ps1:845` passed `-Test '$test'` inside a `powershell -Command "..."` string; PowerShell 5.1 native-argument quoting stripped the double quotes, so the driver's gate wrapper (PowerShell 5.1) parsed `cmd /c python ... && python ...` with `&&` outside a string = parse error, script exited before writing its start marker. The command passes when run properly (`cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."` exit 0, 3.4 s) and the wrapper script with the quoted command completes (exit 0). Fixed in `tools/rounds.ps1` by sending the child command as `-EncodedCommand` (base64 UTF-16LE); `tools/test-rounds.ps1` case 4 asserts a test string containing double quotes reaches the runner verbatim (PASS). The three blocked rows were reset pending with the verdict in their notes.

## Q53 - rounds.ps1 threw on a >12 KB CLIXML stderr stream after a successful round (fixed 16:33)

Measured 2026-12-14 16:15 and 16:29: harness-lab rounds exited 1 with `the runner threw - Cannot process the XML from
the 'Error' stream of 'C:\windows\System32\WindowsPowerShell\v1.0\powershell.exe': Unexpected end of file ... Line 1,
position 12287` even though the row had landed (`the-loop-transformer-costs-latency` at 4d103b7) and master smoke
printed `tests_ok=True`. Cause: `tools/rounds.ps1` ran the nested runner with `& powershell ... 2>&1 | ...`; PowerShell
5.1's native-command pipeline parsed the child's redirected CLIXML error stream and failed once it exceeded ~12 KB.
Fixed by starting the child with `System.Diagnostics.Process` (raw redirected stdout/stderr, async stderr drain) and
discarding CLIXML stderr. `tools/test-rounds.ps1` case 5 writes 13 KB of malformed CLIXML to stderr; rounds.ps1 now
reports `ran - fixture: round finished, exit 0` (PASS, 8.4 s).

## Q54 - lumen's 15:50 row-spec repair made acceptances runnable but not failing-at-base (measured 17:00)

Commit a804f3f (the-row-specs-say-what-a-machine-runs, 15:50) prepended a command to every lumen row's acceptance
and mapped sizes to small|medium|long (`scripts/check-row-specs.ps1` now exits 0). Preflight at base a804f3f
(`run-plan.ps1 -Repo C:/Users/kevin/lumen -Main main -Preflight -DryRun`) shows the queue still bounces: head
`0019-vfd` unclassified - `scripts/gate-grid.ps1` exits 1 because `target/release/lumen.exe` is not built in the clean
worktree (only `gates.ps1` runs gate-cargo first), and the classifier printed `the command could not be found:
powershell`; next `0020-resampler-docs` refused - `scripts/gates.ps1` exits 0 at base (2m+). Every pending row's
leading command is `cargo test -p lumen-cli`, `cargo test -p lumen-core`, `scripts/gates.ps1` or `gate-grid.ps1`, all
green or unbuilt at base; none fails at base. No repair row queued: as Q49, no existing lumen command fails at base,
so a repair row cannot pass preflight itself. For Kevin: add a preflight allowance for feature rows (a new test or
flag named in the acceptance) or rewrite acceptances to name an unimplemented command. Manager choice this cycle:
blocked `0019-vfd` in the store (reversible) with the measured verdict; left `0020-resampler-docs` for the next
reader because a branch exists for it (Q55).

## Q55 - lumen's main checkout is on plan/0025-seek-ring-flush; manager.py steering would push there (observed 17:02)

lumen's primary checkout HEAD is `plan/0025-seek-ring-flush` (dbe87f0, 16:37), not `main` (a804f3f). Reflog shows
main -> plan/0020-resampler-docs (93676f8, 16:03) -> plan/0025-seek-ring-flush (dbe87f0, 16:37); both branches are on
origin, the store still has 0020 and 0025 pending, and no lumen run-plan/round log exists after 14:28. A person's
session appears to be working lumen rows by hand in the primary checkout. `tools/manager.py` `commit_path` commits on
HEAD and `push_trunk` pushes HEAD, so `--say lumen` now would commit a review file onto `plan/0025-seek-ring-flush`.
Manager choice: no manager.py write to lumen; no checkout or branch touched; store write only. For Kevin: confirm
whether those branches are hand work to finish/merge, and whether the checkout should be returned to main.

## Q56 - manager-loop miscounted multi-PR repositories in one JSON array (fixed 17:35)

Measured 17:29 brief: `held=1 review=1` while lumen has two open plan PRs (#1, #2), and the brief printed
`#System.Object[] System.Object[] (kevinelong/lumen)`. Cause: PowerShell 5.1 `ConvertFrom-Json` emits a JSON array as
ONE object, so `@($raw | ConvertFrom-Json)` yields a 1-element array whose single $pr is the nested Object[]; member
enumeration then returned arrays for `number`/`title` and labels/headRefName were mixed across both PRs. Fixed in
`tools/manager-loop.ps1` (`ForEach-Object { $_ }` unwrap); `tools/test-manager-loop.ps1` case 4 (two plan PRs ->
review=2) passes, 12/12 checks, 3.3 s. Brief now lists both PRs.

## Q57 - plan-loop acceptance extractor dropped a runner flag's value (fixed 18:10)

Measured 2026-12-14 18:02 (lumen preflight, base a804f3f): `cargo test -p lumen-cli and with the scan cache...` was
extracted as `cargo test -p`; cargo exited 101 with `"--package <SPEC>" requires a SPEC format value`, so
0022-scan-cache-peak and 0023-pixels-right-seek were classified unclassified instead of measuring the suite. Cause:
`Get-AcceptanceCommandAt` in plan-loop/scripts/run-plan.ps1 keeps a token only if it is a flag, path, filename, number or
known subcommand; it never kept a flag's value (the PowerShell branch has kept a flag + one value since 2026-12-03).
Fixed by keeping one value after a flag (value charset, prose stop-words, same as the PowerShell branch); two checks in
scripts/test-plan-dispatch.ps1; verified standalone against the lifted AST functions and both real lumen acceptances
(extract `cargo test -p lumen-cli`). Commit ac80b72 on plan-loop master. Full dispatch suite (350 s) not run this cycle.

## Q58 - lumen's and local-llm-lab's whole pending queues are refused/released at base (measured 18:35)

Preflight with the Q57 extractor fix at base origin/main a804f3f measured all 8 lumen pending rows refused:
`cargo test -p lumen-cli` / `scripts/gates.ps1` extract and pass at base (logs preflight-20261214-183058..183525).
All 3 local-llm-lab pending rows: a-35b-moe released (check-packs.ps1 -Path MissingArgument), the-50kb and
the-cpu-only-baseline refused (exit 0 at base d2ff2b4, logs 183540..183546). Blocked all 11 in the store (reversible;
lumen pending 0 | blocked 15 of 28, local-llm-lab pending 0 | blocked 6 of 16) so neither queue bounces; no repair row
queued (Q49/Q54: no existing command in either repo fails at base). For Kevin: lumen acceptances name whole-crate
gates that pass at base until the new test/flag exists, so these rows need either a preflight allowance for feature
rows or acceptances rewritten to name an unimplemented CLI form. Also Q57's full dispatch suite (350 s) still not run.

## Q59 - harness-lab head row bounces on an incomplete kept tree; its acceptance fails 3 of 6 (measured 19:31-19:37)

`C:/Users/kevin/harness-lab-work/the-overnight-loop-uses-the-hand-pinned-project` (branch `plan/the-overnight-loop-uses-the-hand-pinned-project`, aeaf03e)
holds `M tools/overnight.ps1` and untracked `tools/test-overnight.ps1`. Every harness-lab round since 18:50
(plan-20261214-185027/190503/192000) logs `refused: ... the kept tree ... holds uncommitted work` and passes over the
row, so `the-overnight-loop-uses-the-hand-pinned-project` (head pending row) never runs. Running its own acceptance in
the kept tree: `tools/test-overnight.ps1` reports `checks: 6; failed: 3` - `pinned project A runs ahead of longer queue
B`, `with no pin the longer queue B is picked`, `gated skip tries the pinned project`; the script prints `exit=0`
despite the failures. So the kept work is incomplete, not a finished row. Manager choice: left the kept tree untouched
(a kept tree is not the manager's to delete) and recorded it. For Kevin: clear it (`git worktree remove --force` and
`branch -D`, or commit/inspect by hand) so the row can be re-claimed. Also a clean detached leftover preflight worktree
exists at `%TEMP%/plan-preflight-the-harnesses-are-compared-on-our-tasks-f4e53356`.

## Q60 - preflight's throwaway worktree lives under %TEMP%, so iimage's index tests fail at base for the wrong reason (measured 20:32-20:35)

`run-plan.ps1 -Preflight -DryRun` on iimage row `the-press-queue-branch-lands-on-the-trunk` ran
`cargo test -- --test-threads=1` in `%TEMP%\plan-preflight-...` and reported **released**, exit 101, 7 failures
(`data::lazy_sidecar_tests::the_second_read_comes_from_the_index_and_matches`, 5 `index::tests::*`,
`lineage::tests::a_second_report_reads_no_sidecar_and_counts_the_same`), all `Index::open` returning None. Cause:
`src/index.rs` deliberately returns None for a gallery under the temp directory (`is_under_temp`), and the test
fixture `gallery()` builds its path from `CARGO_MANIFEST_DIR`, which is under `%TEMP%` in the preflight worktree.
Measured the same hour: `index::tests::a_matching_stamp...` passes in `C:/Users/kevin/iimage` (0.10 s), and the full
`cargo test -- --test-threads=1` exits 0 there at base `dd945c3` (996 tests, 94.9 s). With a non-temp tree the row's
extracted command `cargo test -- --test-threads=1` exits 0 at base -> **refused**, not released: preflight cannot tell
a landed branch from an untouched trunk. Blocked the row with that verdict and queued the repair
`the-press-queue-row-names-a-gate-that-fails-at-base` (iimage `606449d`), which names `scripts/gate-press-queue.ps1`
(fails at base: `src/press_queue.rs` absent) and carries `scripts/gate-press-queue-row.ps1` (fails at base, passes
repaired). Checker lead for plan-loop: preflight could cut its worktree outside `%TEMP%`, or a row's environment
could name a scratch root; not fixed this cycle.

**Fixed 21:00 (65dd5f1):** `Invoke-PreflightAcceptance` now cuts its throwaway worktree under
`%LOCALAPPDATA%\plan-loop\preflight` (`PLAN_PREFLIGHT_ROOT` overrides) instead of `%TEMP%`; `scripts/gate-preflight.ps1`
asserts the logged worktree path is outside TEMP (8/8 checks pass, 2.14 s). Re-ran iimage preflight: the press-queue
row is now `released` in 2.7 s (`src/press_queue.rs` absent at base), and the row was reset pending after its repair
row landed (1d2520c, 0.237.1).

## Q61 - harness-lab head row preflight is unclassified; its kept tree still blocks (measured 2026-12-14 21:30)

`run-plan.ps1 -Repo C:/Users/kevin/harness-lab -Preflight -DryRun` at base 089ea8a:
`the-overnight-loop-uses-the-hand-pinned-project unclassified - the command could not be found:
tools/test-overnight.ps1 is not at 089ea8a73f5bf50977ea099a0bc8c07f8421b446`. The head row (position 52) is also
still refused every round by its kept tree `C:/Users/kevin/harness-lab-work/the-overnight-loop-uses-the-hand-pinned-project`
(Q59: `M tools/overnight.ps1`, `?? tools/test-overnight.ps1`; the kept test reports 3 of 6 checks failing, 19:37).
Blocking the row and queueing a repair row was left undone this cycle: the queue has no second pending row and no
existing base-failing command to name. Kevin: clear the kept tree, and decide whether the kept test is completed
(or committed to trunk as the base-failing check) before re-claiming the row.

## Q62 - the harness-lab kept tree's pin implementation works; its test is broken by a PS unroll (measured 22:31)

`C:/Users/kevin/harness-lab-work/the-overnight-loop-uses-the-hand-pinned-project/tools/test-overnight.ps1` reports
3 of 6 checks failing, but the failures are in the test, not in the diff (`M tools/overnight.ps1`, +27 lines, which
reads the pin, names it in the log, deletes it only when a round starts). Each `$calls = if (...) { @(...) }` assignment
unrolls a one-element array to a scalar PSCustomObject, so `.Count` is empty and `-eq 1` is false. With `@()` outside
the if, the same implementation passes 6/6 (`tools/gate-overnight-pin.ps1` against a temp copy, measured 22:31).
Manager choice: kept the kept tree untouched (Q59 stays Kevin's); authored `tools/gate-overnight-pin.ps1` on trunk
(fails at base 4/6, passes 6/6 against the kept implementation), blocked the head row with the Q61 verdict, and queued
the repair row `the-overnight-pin-row-names-a-gate-that-fails-at-base` (preflight 22:31 `released`, log
`preflight-20261214-223159-...`). For Kevin: clearing the kept tree (`git worktree remove --force` + `branch -D`) is
still the only way the rows-id can be claimed again; the repair row only rewrites that row's acceptance.
