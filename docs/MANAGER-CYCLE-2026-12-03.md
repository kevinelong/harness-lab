# Manager cycle, 2026-12-03 (cycle 1 of 1, budget 12 min)

Brief: `%TEMP%\omp-scratch\manager-brief-20261203-154302.md`. Contract: `docs/MANAGER-CYCLE.md`. Started 15:43.

## What was measured (not re-derived)

| read | result |
|---|---|
| `gh pr list` iimage, fc (open) | **0 open PRs in either repo** - nothing held, nothing to review or merge |
| `plan-status.ps1 -Repo fc` 15:44 | driver **alive** (pid 16468), round `c1-2-runtime-adapter` writing since 15:35:50; store: 3 done, **8 pending, 1 running, 0 blocked**; `awaiting review: none` |
| `plan-status.ps1 -Repo iimage` 16:04 (after queueing) | **pending 2, running 0, done 167, blocked 0 of 169**; next row named; worktree clean |
| `nvidia-smi` | answers, 2538 MiB used - no wedge |
| iimage `docs/rows` | 167 rows, max position 162; queue empty before this cycle |

## Decisions

1. **Merge nothing.** No PR existed to hold the `needs-human` question. The two PRs that carried the label earlier
   today (#14, #16) were reviewed and merged by Kevin (state note, 15:00); nothing new arrived.
2. **Fix no checker.** No block exists to prove false: fc's blocked row from the 15:00 note is gone (the store now says
   0 blocked, and its round is running), and `awaiting review: none` in both repositories. MANAGER-CYCLE step 2 needs a
   reproduction, and there is none. The fc round was **in flight**, so the contract's stop rule ("a worker round is
   writing the same tree") kept every write away from `C:\Users\kevin\fc` and from `harness-lab/tools/rounds.ps1`,
   which the keeper may call at any pass.
3. **Queued two rows in iimage** (step 3), both from the fleet's own record rather than a new idea - the queue was
   empty at 0.212.0, and the 2026-12-02 market sweep explicitly left two items it did not file:
   - position **163** `the-search-ignores-letter-case-and-a-test-names-it` (fix, small, 25 min): sweep section 3.R1
     read PhotoPrism #5947, found the case-fold handled and recorded "no test names it". Acceptance: a test that fails
     if either `to_lowercase()` (`src/view.rs:11684`, `src/data.rs:1619`) goes, asserted in both directions.
   - position **164** `the-delete-burst-is-measured` (feature, medium, 40 min): sweep section 4.6 read ImageGlass #2513
     ("freezes if you delete images too fast") and measured nothing. Acceptance: one batch of >=32 deletes through
     `trash.rs`, none lost, sweeps recorded, wall time in the row note.
   Both carry `origin: market` with the source URL in the note, per the 2026-12-02 rule.

## Commits

- iimage `4a5b50b` - "plan: queue two rows from the 2026-12-02 market sweep's own record" (2 files, `docs/rows/`),
  pushed; `git ls-remote --heads origin master` = `4a5b50b8a61c…`. Store synced (`{"added":2,"pruned":[]}`),
  `plan-status` then lists 163 as next and both as pending, 0 passed over.

## Left for Kevin

- **`rounds.ps1` can return while its driver's worker lives** - measured today 10:52 (pids 60700 and 55292 on one
  repo), still unfixed. It lives in `harness-lab/tools/`, which no plan queue covers, and this cycle's stop rule
  (a live round) ruled out editing the runner. Recorded as question 1 in `docs/QUESTIONS-2026-12-03.md`.
- The `-FrozenTests` switch-on and "every lab score carries its harness" (state note, queued items 1-2) remain
  deliberate switch-ons with the first rounds watched - not a manager decision.

## Honest limits

- The budget was 12 minutes; the fleet read and the push took ~16 measured minutes on the wall clock. The overrun was
  the store/view check after queueing, which the contract's step-3 rule needs (a row not in the store is not
  claimable), so it was kept and the cycle stopped there.
- The two queued rows' acceptance was checked for shape (command first, machine-runnable, fails at base because the
  test/bench does not exist yet), not run: `-Preflight` would run the whole suite for a row whose product is the test
  itself, and the fc round held the machine's single worker budget.

---

# Manager cycle 2, 2026-12-03 (cycle 1 of 6, budget 15 min, started 16:18)

Brief: `%TEMP%\omp-scratch\manager-brief-20261203-161848.md`. Contract: `docs/MANAGER-CYCLE.md`.

## What was measured

| read | result |
|---|---|
| `gh pr list` iimage + fc, open | **[] and []** - no held PR, nothing to review or merge |
| `plan-status.ps1 -Repo iimage` 16:22 | pending **0**, running **1** (`the-delete-burst-is-measured`, medium, owner w1), done 168 of 169, blocked 0; master at `7fc7dff` = 0.212.1 (`plan/the-search-ignores-letter-case…` merged) |
| `plan-status.ps1 -Repo fc` 16:24 | pending **7**, running 0, **blocked 1** (`c1-3-json-cli`, `node tools/checks.mjs --strict failed`); `next: nothing claimable - every pending task is held by its depends_on` - the whole queue is behind that block |
| fc `logs/plan-20261203-160336-c1-3-json-cli.log` | worker green (exit 0); gate **exit 1 after 92.2 s**: `12 passed · 0 failed · 19 skipped of 31`, last lines `class-e2e: needs apid` … `app-api-e2e: needs apid` |
| fc store line in the same log | `store: 'apid' was already in …\c1-3-json-cli\apid; this round linked nothing for it` |

## Decision 1 - merge nothing

No PR existed, so the `needs-human` question did not arise.

## Decision 2 - the fc block is a checker defect, and it is fixed in the registry

Proof that the block was not the change: the gate is green in the main checkout (devloop note, 31/31) and failed in the
worktree only by **skipping**. The cause is named in fc itself:

- `apid/` is **tracked** (`git ls-files apid` = `.env.example`, `README.md`, `apid.openrc`, `package-lock.json`,
  `package.json`, `server.js`); only `apid/node_modules` is ignored (`apid/.gitignore:1`). Declaring `apid` as a
  dependency store therefore matches a directory every worktree already has, so the linker announces "already in" and
  links nothing.
- `tools/checks.mjs:105` probes `apid/node_modules` (and `:106` `huntd/node_modules`), so both read absent and 19 checks
  skip; `--strict` turns a skip into failure (`tools/checks.mjs:95-100`).

`894718d` (16:19:29) had already replaced the two tracked names with `apid/node_modules`, `huntd/node_modules` - measured
after that change in a worktree of the same branch: **16 passed / 0 failed / 15 skipped**, the remaining skips
`needs the built wasm` x13 plus `needs huntd`. The wasm probe is
`spec/port/spike/target/wasm32-unknown-unknown/release/fc_spike.wasm` (`tools/checks.mjs:30,107`), a 4.8 MB
git-ignored build artifact (`spec/port/spike/.gitignore:/target`).

Fix, smallest commit: `devloop.json` gains `"spec/port/spike/target"`; commit **`e3c245f`**, pushed, `origin/master`
= `e3c245fb3508…`.

**Verification after the last edit** - fresh `git worktree add` of `plan/c1-3-json-cli` at `737be39` with the four
declared stores junctioned from the main checkout, then `node tools/checks.mjs --strict`:

```
27 passed · 4 failed · 0 skipped of 31        (exit 1)
```

The zero is the fix (was 15-19 skipped). The four failures are not the stores: `EADDRINUSE … 8095` / `8097` and
`401 not signed in` - a second gate run against the same `apid/data` while the driver's own round was exercising it. That
run is recorded as invalid rather than green; the store set is what it proves.

## State left behind

- fc: **pending 8, running 0, blocked 0**, next `c1-3-json-cli`. The 16:25 round archived the abandoned attempt to
  `plan-stale/c1-3-json-cli-20261203-162524`, removed its tree, and its driver exited (`logs/run-plan.pid` deleted). The
  next claim runs the gate with all four stores - no re-queue was needed.
- iimage: untouched (its round was live), queue unchanged.

## Left for Kevin

- **The driver still does not say when a declared store is present but incomplete.** `Add-DependencyStores`
  (`iimage/scripts/run-plan.ps1:1586-1601`) answers `exists = true` for any path present in the tree and reports it as
  linked. A tracked directory whose ignored `node_modules` is what the gate probes is the shape that cost this cycle.
  The durable fix - link `<store>/node_modules` when the source has one and the tree does not - is a driver change in
  iimage, whose round was resident, so it was not made. Candidate row for the next empty queue.
- **A gate run and a round cannot share a checkout.** Two `node tools/checks.mjs --strict` runs in one repo collided on
  fixed ports 8095/8097 and on `apid/data`. Recorded as question 3 in `docs/QUESTIONS-2026-12-03.md`.

## Limits

Budget was 15 minutes; the cycle took **~55**. Two full gate runs (92 s and 110 s) plus one invalidated by the driver
removing its kept tree mid-run account for most of it. The first fc proof attempt (junctions in the kept tree) was
destroyed by the 16:25 round's own `Remove-TaskTree`; the proof was redone in a worktree I owned and then removed.

---

# Manager cycle 3, 2026-12-03 (brief says "2 of 6", started 16:38, budget 15 min)

Brief: `%TEMP%\omp-scratch\manager-brief-20261203-163833.md`. Contract: `docs/MANAGER-CYCLE.md`.

## What was measured

| read | result |
|---|---|
| held PRs (brief, 16:38) | **none** - so step 1 (review and merge a held PR) had nothing to act on |
| `sh gh pr list` at cycle 2's close | `[]` for both iimage and fc; nothing new was pushed between |
| `plan-status.ps1 -Repo iimage` 16:47 | pending **0**, running 0, done 169 of 169, blocked 0; master `64024e5` = 0.213.0 (delete burst landed) |
| `plan-status.ps1 -Repo fc` 16:49 | pending **7**, running **1** (`c1-3-json-cli`, owner w1, started 16:31:55, driver pid 64348), done 4, blocked 0; `next: nothing claimable - every pending task is held by its depends_on`; worktree has 3 bookkeeping paths uncommitted |
| fc store links this round | all four stores linked from the main checkout (`node_modules`, `apid/node_modules`, `huntd/node_modules`, `spec/port/spike/target`) - cycle 2's registry fix is holding |

Cycle 2's own budget overran to ~55 minutes; this cycle started from a 15-minute brief and stopped at the write.

## Decision 1 - merge nothing

No open PR existed in either repository at 16:38; there was no `needs-human` question to answer.

## Decision 2 - fix no checker

No blocked row exists (fc blocked 0, iimage blocked 0), so MANAGER-CYCLE step 2 has no reproduction to act on. fc's
one running round is writing `C:\Users\kevin\fc`, which is a stop rule for writing that tree: its gate-port collision
(questions 3) and its rows were left alone.

## Decision 3 - queued two iimage rows (step 3)

Both come from the fleet's own record:

- position **165** `a-declared-store-present-in-the-tree-is-checked-not-assumed` (fix, medium, 40 min). Cycle 2's
  measured defect: `Add-DependencyStores` (`scripts/run-plan.ps1:1586-1601`) answers `exists = true` for any path
  present in the tree, so a tracked `apid/` read as a linked store, the log said "linked nothing for it", and the gate
  skipped 19 checks. The registry half was fixed in fc (`devloop.json`, `e3c245f`); this row fixes the driver half -
  verify against the source, link the ignored child the tree lacks (`apid/node_modules`), name it, and say when a store
  is complete. Acceptance is a named case in `scripts/test-plan-dispatch.ps1` with both directions.
- position **166** `the-next-market-sweep-files-sourced-rows` (feature, medium, 45 min). Kevin's 2026-12-02 rule: when
  the queue of our own defects runs dry the next candidates are other products' issue trackers, each with product,
  version, date, URL and a check against our surface; the sweep is itself a row. 0.213.0 landed and positions 163/164
  were the 2026-12-02 sweep's last unfiled items, so the queue had no own defect and no sweep after that one.

## Commits

- iimage `8076464` - "plan: queue the store-completeness fix and the next dated market sweep" (2 row files, pushed;
  `git ls-remote --heads origin master` = `80764640afc9e23e627a8774c153b5e9623baf04`). Store synced
  (`{"added":2,"pruned":[]}`); `plan-status` then reads **pending 2, next `a-declared-store-present-in-the-tree…`,
  0 passed over**.

## Left for Kevin

- **The fc gate-port row is not queued yet.** Question 3 (two `node tools/checks.mjs --strict` runs colliding on
  8095/8097 and `apid/data`) has a known fix shape - the same named-desk mutex the benches take, `Global\...`, cheaper
  than ephemeral ports - but writing `C:\Users\kevin\fc` while `c1-3-json-cli` is resident is forbidden by the cycle's
  stop rule. The next cycle with fc idle queues it.
- **`rounds.ps1` duplicate driver** (two pids on one repo, 10:52) stays question 1; the runner lives in a repository no
  plan queue covers.
- Nothing was published, deleted, or released; no gate was lowered.

## Limits

- The cycle's decision rests on two `plan-status` reads and the round logs; it did not re-run the fc gate while the
  round holds the checkout, because that is the collision question 3 describes.

## Cycle 3 of 6, second pass (17:05-17:35) - the installed-binary red was the guard's, not the tree's

The brief's counter and this file disagree (cycle 3 wrote at 16:40); the pass is labelled by time. Nothing was held and
nothing was blocked, so steps 1 and 2 had no queue to work on - and step 2's evidence arrived from the last landing line
instead (`logs/plan-20261203-161353-the-delete-burst-is-measured.log:23`).

### What was measured

| read | value |
|---|---|
| `gh pr list` iimage and fc, open | **none** - no held PR to review, nothing left for a person |
| `plan-status.ps1` iimage | **pending 2 | running 0 | done 169 | blocked 0 of 171**; next `a-declared-store-present-in-the-tree-is-checked-not-assumed` |
| `plan-status.ps1` fc | **pending 7 | running 0 | done 5 | blocked 0 of 12**; next `c1-4-register-the-guard`; driver not alive |
| last iimage landing (position 164, 16:22) | `rebuild: ... exit 0, built in 59 s` then `installed-binary: gate: 1 of 4 checks failed (exit 1)` |
| `gate-installed-binary.ps1` by hand | **1 of 4 failed**: `it reports the manifest version - isolated -CliOnly exited 1` |
| `isolated.ps1 -CliOnly` | `CHECK FAILED: a script under scripts/ launches the app outside a private desktop` naming `test-plan-dispatch.ps1:3377` |
| `plan-status.ps1` iimage again at 17:39 | **running 1, pending 1** - the keeper claimed a row between reads; this cycle started no round |

### The checker defect, reproduced

Line 3377 is a fixture that copies `powershell.exe` to a file named `cargo.exe` and starts it as a fake orphaned cargo
(position 152's row). It never touches the app. Two defects in `scripts/private-desktop-guard.ps1` produced the red:

1. `$launch` has **one** capture group and the app-shaped test read `Groups[2]`, so that branch never ran and every
   `Start-Process ... $exe` was an offender whatever `$exe` held - the 2026-12-01 fix for the bun false positive was
   dead code.
2. the scan collected **every** `$exe =` assignment in the file, so one app-shaped binding anywhere made every launch
   in that file an offender. The binding that governs line 3377 is the one above it.

The fix judges the **nearest assignment at or above the launch** (and does the same for the `& $exe` call operator,
which exposed `plan-dispatch.ps1:912` - `$exe = Get-PlanBun` - as a second false positive). A launch with no binding
found above it stays an offender: conservative by default.

### What it cost, and what proves it

- `scripts/gate-private-desktop-guard.ps1` (new, auto-discovered by `gates.ps1`'s `gate-*.ps1` glob) feeds the guard four
  fixture directories with known answers: a cargo fixture **must pass**, the same launch beside a distant app binding
  **must pass**, the app through `$exe` **must fail with its file:line named**, the app by literal name **must fail** -
  then runs the guard on the real `scripts/`.
- `gate-private-desktop-guard.ps1`: **all 5 checks passed**, 2.34 s.
- `private-desktop-guard.ps1` on the real tree: **all 4 checks passed**, 83 scripts checked, 8 reaching the app only
  through `private-app.ps1`.
- `gate-installed-binary.ps1`: **all 4 checks passed** (was 1 of 4 red).

### Commits

- iimage `0.213.1` = `717091551c170d868413f31da335851c69c2b76d` - `scripts/private-desktop-guard.ps1` (nearest-binding
  judgement), `scripts/gate-private-desktop-guard.ps1` (new), `Cargo.toml`/`Cargo.lock`/README version line; release
  binary rebuilt in 1m 16s so the installed-binary gate compares the new manifest against the new binary. Pushed;
  `git ls-remote --heads origin master` reads `7170915`.
- harness-lab - this note and `docs/STATE-2026-12-03.md`.

### Left for Kevin, and why

- **Nothing was merged, published or released**; no gate lowered, no branch deleted, no row status touched.
- The two queue rows (165 store completeness, 166 market sweep) are untouched and still pending - a manager fixing a
  checker does not spend the queue.
- The `rounds.ps1` duplicate-driver question stays open: the runner lives in a repository no plan queue covers, so it
  cannot be a row and it is not this cycle's to fix by hand under a time budget.

### Limits

- The guard's nearest-assignment rule is a text heuristic; a launch inside a function that shadows `$exe` from an outer
  scope the file binds app-shaped will read as app-shaped (function parameters are not modelled). That errs toward
  refusing, which is the safe direction, and the four fixtures pin both directions.

---

# Manager cycle 4, 2026-12-03 (brief says "4 of 6", started 17:05:30, budget 15 min)

Brief: `%TEMP%\omp-scratch\manager-brief-20261203-170530.md`. Contract: `docs/MANAGER-CYCLE.md`.

## What was measured

| read | result |
|---|---|
| `gh pr list` iimage and fc, open | **[] and []** - no held PR, nothing to review or merge |
| free physical / commit headroom (17:05) | **32.79 GiB / 49.67 GiB** - gates clear |
| `nvidia-smi` twice, 5 s apart | 2661 MiB then 2568 MiB of 12227 - answers, no wedge |
| `plan-status.ps1` iimage 17:05 | **pending 1 | running 1 | done 169 | blocked 0 of 171**; next `the-next-market-sweep-files-sourced-rows`; running `a-declared-store-present-in-the-tree-is-checked-not-assumed` (owner w1), log started 16:51:09 |
| iimage driver processes | `plan-status` printed two driver pids (21584, 38412); 38412 **did not exist** on the next read, and 21584's command line is the round's (`-Max 1 -Minutes 60 -Test 'cargo test -- --test-threads=1'`, created 16:51:05). Question 1 is **not** reproducing |
| `plan-status.ps1` fc 17:06 | **pending 7 | running 0 | done 5 | blocked 0 of 12**; next `c1-4-register-the-guard`; `awaiting review: none` |
| fc's last round (c1-3-json-cli) | `done at 11905b30a, the commit main carries`, gate `exit=0` - cycle 2's registry fix held through a whole round |

## Decision 1 - merge nothing

No open PR existed in either repository. The `needs-human` question had no object this cycle.

## Decision 2 - fix no checker

Both repositories read **blocked 0**: there is no block to prove false, which is the evidence step 2 requires.
fc's `c1-3-json-cli` block of 16:24 was closed by cycle 2's own registry fix (`e3c245f`) and landed in this cycle's
first read (`done at 11905b30a`), so nothing was left to fix.

## Decision 3 - queued one fc row, the handoff cycle 3 named

Position **12**, `the-gate-runs-beside-a-gate` (fix, medium, 40 min), from question 3 - the measured collision
(two `node tools/checks.mjs --strict` runs in one checkout: `EADDRINUSE` 8095 and 8097, `401 not signed in` on a shared
`apid/data`), with the port literals named by file and line so the acceptance is not prose:
`app-api-e2e.mjs:24` (8096/8095/9336), `share-e2e.mjs:20` and `a11y-check.mjs:28` (8097). Acceptance is the gate's own
shape: `node tools/gate-parallel-test.mjs` with three cases, each red at base - two concurrent gates not sharing a
listening port, a per-run `apid` data directory, and no harness binding a literal port.

Commit **`024c3af`**, pushed; `git ls-remote --heads origin main` reads `024c3af1801c…`. Store synced
(`{"added":1,"pruned":[]}`); `plan-status` then reads **pending 8, done 5, blocked 0 of 13**, next `c1-4-register-the-guard`.
Cycle 3's note said "the next cycle with fc idle queues it" - fc was idle (running 0) and the row is now in the store.

## Decision 4 - the iimage row this cycle found is recorded, not queued

At 17:05:47 the iimage main checkout held an **uncommitted** 43/11 edit to `scripts/run-plan.ps1` (a tree-cleanup fix in
`Remove-TaskTree`/`Remove-DependencyStores`); at 17:06:38 it was committed as **`f4fb05f`** with subject
`0.212.1: A task tree that git worktree remove deregisters is cleared, junction or not`, **no version bump** in the
commit (`git show f4fb05f:Cargo.toml` = `0.213.1`, the same as its parent `7170915`), and the subject naming a version
that is in **neither** commit. At 17:07:41 the working tree held a bump to `0.213.2` in `Cargo.toml`, `Cargo.lock` and
the README, uncommitted - a second landing step by whoever holds the checkout.

That is two defects the loop's own rule would have refused: a landing with no bump (`Write-MergedVersion` once, on the
trunk), and a subject naming a version the tree never carried (`AGENTS.md`: never walk a version backwards). A gate over
the newest landing commit - subject `x.y.z:` equals `Cargo.toml` at that sha and the README's `Version x.y.z` line, proved
against fixture repos with a known-bad walk-back - is queueable and cheap.

It was **not queued this cycle**: another writer was mid-landing in the same trunk during the whole window, so a row file
left uncommitted would make `test-plan-rows.ps1` red while it sat there (cycle 3's own measurement: 85 of 88) and a
committed one would race that landing's push. Recorded as question 4 with the exact shape; the next cycle with iimage
idle queues it.

Also recorded, not acted on: the running round rewrites the same two functions `f4fb05f` just landed, so its merge into
the trunk may conflict in `scripts/run-plan.ps1`. That is the safety net working (a refused merge names the paths), and
resolving it by hand would be a second writer on the round's branch.

## Left for Kevin

- **Question 4** (`docs/QUESTIONS-2026-12-03.md`): a landing's subject names a version the tree does not carry, and the
  bump arrives as a separate uncommitted step. The row is designed and named there.
- Questions 1-3 stand unchanged; question 3 now has a row in fc. Nothing was published, deleted or released; no gate was
  lowered; no row status was written.

## Limits

- Budget 15 minutes; the cycle ran to the wall clock of the note (~17:12) and stopped there. One push, one store sync.
- fc's four uncommitted `logs/` paths belong to the driver's own bookkeeping (last commit `ccad610`); not staged.
- The `f4fb05f` finding rests on `git show` of the two commits and the working tree at 17:07:41; whether the person
  intended the second step to be part of the same landing is theirs to say, which is why it is a question and not a fix.

---

# Manager cycle 5, 2026-12-03 (brief says "5 of 6", started 17:18, budget 15 min)

## What was read

- `gh pr list --state open` in **iimage** and **fc**: `[]` in both. Nothing held, so step 1 of the brief had no
  candidate; the brief's own "held pull requests: none" is confirmed by the API rather than taken on trust.
- `plan-status.ps1` with a correct `-Repo`: **iimage** `pending 1 | running 1 | done 169 | blocked 0 of 171`, next
  `the-next-market-sweep-files-sourced-rows`, running `a-declared-store-present-in-the-tree-is-checked-not-assumed`
  (owner w1, driver pid 21584); iimage's main checkout **clean** (0 uncommitted) and its trunk at `c4d6daa`
  (`0.213.2`), i.e. the mid-landing writer cycle 4 deferred to had finished.
- **fc** `pending 8 | running 0 | done 5 | blocked 0 of 13`, next `c1-4-register-the-guard`; 4 uncommitted paths, all
  the driver's own `logs/` bookkeeping.

## Step 2: no block to fix, but one checker defect measured

No row is `blocked` in either repository, so there was no false block to repair. The cycle found a checker defect that
does not block anything but misinforms every reader of it, and measured it rather than argued it:

```
plan-status.ps1 -Repo C:\Users\kevin\fc
  driver alive: True
  driver pid 21584
  driver pid 9828            <- both iimage's; fc read "running 0" and had deleted its own logs/run-plan.pid
```

`scripts/plan-status.ps1` `Section 'processes'` filters `Get-CimInstance Win32_Process` on `CommandLine -match
'run-plan'` with **no repository term**, so every fleet member's status reports the whole machine's drivers. That is the
read this manager uses to decide whether a repository is busy: one live round made every other repository look held, and
the two drivers on iimage measured at 10:52 (pids 60700, 55292) cannot be told apart by name. It is queued as a row
rather than patched in place, because the fix needs its three fixtures (foreign process / own pid file / stale pid) and
the running round holds the same trunk.

## Decisions: two rows queued, one of them the row cycle 4 designed

| position | row | shape | why now |
|---|---|---|---|
| 167 | `a-landing-names-the-version-it-carries` | fix, small, 30 min | question 4's design, queued at the first cycle with a clean iimage trunk |
| 168 | `the-status-command-names-only-its-own-repository` | fix, small, 30 min | the measurement above |

Commit **`bc043101`**, pushed; `git ls-remote --heads origin master` reads `bc043101dc6d…`. Store synced
(`{"added":2,"pruned":[]}`); `plan-status` then reads **pending 3, running 1, done 169, blocked 0 of 173**, next
`a-landing-names-the-version-it-carries` ("1 passed over" while the running row holds the claim).

Both acceptances are machine-runnable and both carry a **known-bad case**: 167 fails when the subject names a version
the tree does not carry (both fixture shapes, including the `f4fb05f` walk-back) and 168 fails when a foreign `run-plan`
process is read as the repository's own driver.

Cycle 4's stated reason not to queue 167 - another writer mid-landing on the same trunk - no longer holds: iimage's
checkout was clean at 17:19 and the trunk carried `0.213.2`. The row's files (`scripts/gate-version-claims.ps1`,
`scripts/gates.ps1`) do not overlap the running row's, so a later merge has no path to conflict on.

## Left for Kevin

- **Questions 1-3 stand unchanged.** Question 4's conservative choice is discharged: its row is queued as 167.
- Question 5 is new (`docs/QUESTIONS-2026-12-03.md`): a status read that reports another repository's driver is a
  *signal* defect, not a blocked row, so the contract's "fix a checker when a block is proven false" did not cover it;
  the manager queued it. Whether signals should be patchable in place, or always go through a row, is his call.

## Limits

- Budget 15 minutes; stopped at the wall clock (17:25) after the push and the store sync.
- Nothing was published, released or deleted; no gate lowered; no row status written; the running round's trunk was not
  touched beyond adding two row files and one push, which the driver's own trunk-merge handles.

---

# Manager cycle 6, 2026-12-03 (brief says "6 of 6", started 17:30:37, budget 15 min)

Brief: `%TEMP%\omp-scratch\manager-brief-20261203-173037.md`. Contract: `docs/MANAGER-CYCLE.md`.

## What was measured

| read | result |
|---|---|
| `gh pr list --state open` iimage and fc | **`[]` and `[]`** - nothing held, so step 1 had no candidate |
| `plan-status.ps1` iimage 17:30 | **pending 3 | running 1 | done 169 | blocked 0 of 173**; next `a-landing-names-the-version-it-carries` (167); running `a-declared-store-present-in-the-tree-is-checked-not-assumed` (medium, owner w1), started 16:51:12, elapsed 2,391 s |
| the running round's process tree | `rounds.ps1` pid 59876 (16:51:04) -> driver 21584 (16:51:05) -> worker `omp.exe` 2872 (16:51:12) -> acceptance child powershell in the worktree at **17:31:02**, ten seconds before its 40-minute budget expired
  (16:51:12 + 40 min = 17:31:12): the round was mid-acceptance, not idle |
| `plan-status.ps1` fc 17:30 | **pending 8 | running 0 | done 5 | blocked 0 of 13**; next `c1-4-register-the-guard`; 4 uncommitted paths, all `logs/` ledger writes |
| free physical / commit headroom 17:36 | **31.27 GiB / 29.10 GiB** - gates clear |
| `nvidia-smi` | 2,510 of 12,227 MiB, answers - no wedge |
| monitor / WSL | `cpu-gpu-monitor.ps1` pid 45956 alive (240 min, started 14:16); `wsl --list --running` = no running distribution |
| sim / tile-lab / model-pack-safety | 0 pending each (1, 2, 1 done) - no queue to add to without a record to justify a row |

Question 1 did **not** reproduce this pass: one `rounds.ps1`, one driver (21584), one worker (2872) on iimage. The pid
61044 `plan-status` printed at 17:30:53 did not exist on the next read - that is row 168's defect (a machine-wide
`run-plan` match reported as the repository's driver), already queued, not a new one.

## Decision 1 - merge nothing

No open pull request existed in either repository; the `needs-human` question had no object.

## Decision 2 - fix no checker

`blocked 0` in both repositories, so there is no false block to repair - the evidence step 2 requires. Today's two
checker defects are already rows (167 version claims, 168 repository-scoped status); the third artifact of the same
class (the transient pid) is 168's case (3).

## Decision 3 - queued one fc row: the driver's live ledgers are tracked content

Position **13**, `the-live-ledgers-are-not-content` (fix, small, 25 min), commit **`d8540ff`** in fc, pushed
(`git ls-remote --heads origin main` = `d8540ffd4481…`), store synced (`{"added":1,"pruned":[]}`).

Evidence, all measured today in `C:\Users\kevin\fc`:

- after the `c1-3-json-cli` round landed (16:47), `git status --porcelain` listed `M logs/plan-notify.txt`,
  `M logs/rounds.log`, `D logs/run-plan.pid`, `M logs/runs.log`; `git ls-files logs` shows all four **tracked** beside
  the real evidence (`logs/brief-*.md`, `logs/gate-*.txt`);
- fc's own `.gitignore` carries "The plan loop: status is runtime state and must not travel through a merge
  (2026-12-02)" and then ignores only `logs/plan-state.db` and `docs/PLAN.json` - the ledgers the driver rewrites every
  round were left out of that split;
- the cost is measured in this manager's own reads: every `plan-status` since shows `uncommitted: 4 path(s)`, cycle 4
  had to write "fc's four uncommitted `logs/` paths belong to the driver's own bookkeeping; not staged", and the record
  carries bookkeeping commits such as `ccad610` that exist only to carry ledger noise.

Acceptance is `node tools/plan-ledgers-test.mjs` with four cases: no live ledger tracked; all four ignored; briefs and
gate outputs still tracked; and the same assertions red on a fixture repository built to be bad. The row does not touch
`checks.mjs`, so it does not change the judge.

**The band rule puts it first**: the claim takes the earliest **small** row before any medium one
(`scripts/plan-dispatch.ps1`, "WHICH TASK, AND WHY"), so `plan-status` now reads `next: the-live-ledgers-are-not-content
(8 passed over)` and the medium `c1-4` chain resumes after it. That is the loop's designed order, not a reordering by the
manager, and it is why the row is declared small rather than forced behind the chain.

## Left for Kevin

- Questions 1-5 stand unchanged (`docs/QUESTIONS-2026-12-03.md`); no new question this cycle.
- The iimage round 165 was **mid-acceptance at its own budget line** when read (17:31:02 against a 16:51:12 + 40 min
  deadline). Whatever the verdict, it will be the driver's; the manager did not intervene, and did not write iimage's
  tree - a worker round writing the same tree is a stop rule, so the row went to idle fc instead.
- Nothing was merged, published, released or deleted; no gate lowered; no row status written; no inference started.

## Limits

- Budget 15 minutes; the row, the push and the store sync were done by ~17:43 and the note followed. Three full
  `plan-status` runs and one CIM process walk account for most of it.
- The fc row's acceptance was checked for shape and red-at-base reasoning (`git ls-files` currently lists all four
  ledgers, so case (1) fails at base), not run: `-Preflight` would run the fc gate for a row whose product is a 5 s
  script, and iimage's round held the machine's single worker.
