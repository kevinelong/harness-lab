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
