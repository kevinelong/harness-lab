# Evidence - arXiv 2612.44815 second-check readback (2026-12-29)

## Change

Read-only readback. No tool changes in this row. `tools/gate-2612-44815-readback.py` (already on the
base as the row's seeded gate) is proved red before this file and green after it. The finding is
read back against the two things this loop treats as proof that a row is finished: the ledger's
`verified_commit` field and the repository suite gate. One independent behavioural check is named
with the place it would run.

## Source finding - arXiv 2612.44815 "Completion Claims in Agentic Program Repair" (2026-12-28)

Quoted from `HARNESS-NEWS-2026-12-29.md` section 3.4 (scan read the primary; `SOURCES.md` row
"arXiv `2612.44815` completion claims", 2026-12-28) and shortlist item 5 of the same file:

> separates the reporting decision from patch generation; replays reporting policies on **1,296
> archived assignments**, 24 SWE-bench Verified issues, 12 agent-model configurations, 3 workflows.
> The **direct success signal retains only 263 passing patches against 261 expected under uniform
> selection** (at most 269 attainable); an independent behavioural check raises **claim precision
> from 43.5% to 54.3%** with no supported claim lost; a provenance audit of **2,341 executions**
> finds **5 official-gate claims unverified**. Applies: our `PLAN.json` `verified_commit` plus a
> test pass is the direct signal; **an independent behavioural check is what raises precision**.

Reading: a patch that passes the gate and a completion claim that can be trusted are two different
things. A direct success signal (the official test result) barely beats uniform selection on which
claims hold up (263 vs 261 retained, ceiling 269); a second check that exercises the claimed
behaviour moves claim precision 43.5% -> 54.3% without losing a supported claim. The price is one
extra check per claim; the provenance audit (5 of 2,341 official-gate claims unverified) is the
counterpart - the gate answer alone is not a provenance record.

## Our direct success signal

`PLAN.json` `verified_commit` plus the suite gate is the direct signal. Both are written by code,
not by the session that claimed the work:

| part of the signal | where it lives | what it measures |
|---|---|---|
| `verified_commit` | `docs/PLAN.json` (generated index; rows in `docs/rows/*.json`), written by the driver on merge, refused by `plan-state.ts` for `done` from a session whose row names no commit the trunk holds | the commit the trunk holds for this row id |
| the suite gate | `devloop.json` -> harness-lab `test`: `python tools/check-docs.py --root . && python tools/check-claims.py --root .`; run by `plan-loop/scripts/run-plan.ps1` in the task tree and again in the main tree after the merge (`-Test`, `run-plan.ps1` :66-67, :2624-2626) | docs readable/datable and CLAIM lines complete - repository-wide, **not** this row's behaviour |

Measured on the trunk ledger `C:\Users\kevin\harness-lab\docs\PLAN.json`, 2026-12-29:
**90** tasks, **89** `done`, **89** with `verified_commit`, **0** `done` without one, **1** `pending`
(this row). So every completion claim in this repository rests on exactly that single direct
signal: the same two-command suite gate plus the commit hash. The row's own acceptance command
(e.g. `python tools/gate-<row-id>.py`) is **not** run by the driver - only the repo-wide `-Test`
is; the prose-only-rule table in `docs/evidence/code-enforcement-readback-2026-12-29.md` records the
same gap. A row whose behaviour changed but whose gate is never run can be `done` with
`verified_commit` set and the suite gate green, which is the 263-of-261 side of the finding.

## Independent behavioural checks we can name, and where each runs

These exercise the claimed behaviour itself instead of re-reading the ledger field or the suite
gate. Each is a command with an exit code.

1. **The row's own acceptance gate, at the merged commit.** `python tools/gate-<row-id>.py`, or the
   runnable command the row's `acceptance` text names, is the behaviour check for that row.
   Where it would run: in the **task worktree** after the last edit (as this row ran
   `python tools/gate-2612-44815-readback.py`), and again in the **main tree
   `C:\Users\kevin\harness-lab` at the trunk commit after the merge** (`git -C
   C:\Users\kevin\harness-lab rev-parse HEAD` = the row's `verified_commit`) - a tree the author of
   the claim no longer holds. Today the second run is a hand step; `run-plan.ps1` has no acceptance
   step (`code-enforcement-readback` item 2), so this row names it, it does not add it.
2. **Pushed/landed claim against `git ls-remote`.** `python tools/claim-vs-git.py --repo
   C:\Users\kevin\harness-lab --branch master` (or `--commit <verified_commit>`) checks the
   "it is on the trunk/origin" claim against git itself rather than the ledger's own
   `verified_commit` field - the provenance-audit half of the paper (5 of 2,341 official-gate
   claims unverified).
   Where it would run: in `C:\Users\kevin\harness-lab` (the main tree) after a merge, or in any
   checkout; read-only, exits 1 when the branch is not on origin or has unpushed commits.
   Measured 2026-12-29: `python tools/claim-vs-git.py --selftest` -> 6 PASS, `selftest: OK`,
   exit 0.
3. **Per-task acceptance in `harness-compare.py`.** Each `tasks/<id>/task.json` carries its own
   `acceptance` argv; `harness-compare.py` runs it against the arm's throwaway copy
   (`tools/harness-compare.py` :2141-2153) and scores by its exit code, not by what the harness says.
   Where it would run: `python tools/harness-compare.py --selftest` in this tree (stub harnesses,
   no model - the cheap proof that the per-task check is the judge), or `--run --tasks <id>`
   writing `docs/HARNESS-COMPARE-<date>.results.jsonl` outside the repository copies.

Not named as independent: the suite gate (`check-docs.py` + `check-claims.py`) - it is the direct
signal, repository-wide, and green on a tree where the row's own behaviour was never exercised; nor
the session's result note or this evidence file by itself.

## Follow-up worth a row

Run the row's acceptance command beside `-Test`: the driver already stores `acceptance` in the
ledger (`plan-state.ts`), and `tools/manager.py add_row` refuses an acceptance with no runnable
command at filing time; extracting the leading `python <path> ...` / `powershell ...` from it and
running it in the task tree before the merge closes the gap that lets a row reach
`verified_commit` without its own gate ever executing. This is the same item as
`docs/evidence/code-enforcement-readback-2026-12-29.md` "Prose-only rules worth moving into a gate"
item 2, so no duplicate row is filed here.

## Verification, run 2026-12-29

At base, before this file existed:

```
$ python tools/gate-2612-44815-readback.py
gate: FAIL - docs/evidence/arxiv-2612-44815-readback.md is missing
exit=1
```

CLAIM | gate: python tools/gate-2612-44815-readback.py exits 0 | date: 2026-12-29 | evidence: docs/evidence/arxiv-2612-44815-readback.md

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-29 | evidence: docs/evidence/arxiv-2612-44815-readback.md

CLAIM | gate: python tools/check-claims.py --root . exits 0 | date: 2026-12-29 | evidence: docs/evidence/arxiv-2612-44815-readback.md

```
$ python tools/gate-2612-44815-readback.py
gate: OK - arXiv 2612.44815 readback recorded
exit=0
```

```
$ python tools/check-docs.py --root .
check-docs: ok
exit=0
```

```
$ python tools/check-claims.py --root .
check-claims: ok
exit=0
```

```
$ python tools/claim-vs-git.py --selftest
6 PASS, selftest: OK
exit=0
```

Ledger count (read from the trunk `docs/PLAN.json`, 2026-12-29): 90 tasks, 89 done, 89 with
`verified_commit`, 0 done without.

## Not measured here

- The paper itself was not fetched in this row; the numbers (263 vs 261, 43.5% -> 54.3%, 1,296
  assignments, 2,341 executions, 5 official-gate claims unverified) are quoted from
  `HARNESS-NEWS-2026-12-29.md` section 3.4 and `SOURCES.md`, which record that scan as reading the
  primary on 2026-12-28.
- The paper's rejection/modification counts for the independent check beyond precision were not
  read, so no claim is made about its cost.
- Whether the 263/261 retention ratio transfers to this repository was not measured; the readback
  is a mapping of the finding onto our signal, not a replication.
