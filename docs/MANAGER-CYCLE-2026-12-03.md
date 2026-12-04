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
