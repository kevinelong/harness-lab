# Evidence - code-enforcement-readback-1229 (2026-12-29)

## Change

Read-only readback. No tool changes. `tools/gate-code-enforcement-readback.py` (already on the base
as the row's seeded gate) is proved red before this file and green after it; the evidence below
records the source finding and maps it onto the rules this loop enforces in code versus the rules it
states only in prose, naming the prose-only ones worth moving into a gate.

## Source finding - arXiv 2612.45209

Quoted from `HARNESS-NEWS-2026-12-29.md` section 5, ranked shortlist item 3 (#45209):

> **arXiv 2612.45209: enforcement in code blocks every forbidden change; instructions alone left 55
> of 480 episodes for smaller models (#45209).** Also 0/64 vs 5/32 vs 12/32 in change control; the
> 17/20 vs 20/20 baseline gap names the cost (enforcement is conservative).
> **Applies here:** our gates in `run-plan.ps1` are code; anything stated only in prose
> (`AGENTS.md`, briefs) does not enforce.

Reading: a rule the harness *checks* stops every forbidden change; the same rule told to the model in
words still left 55 of 480 episodes violating it on the smaller models, and change control measured
0/64 vs 5/32 vs 12/32 across the arms. The price is conservatism: the enforcing arm lost a little on
an already-solved baseline (17/20 vs 20/20). For us that says: count a rule as enforced only where a
script can refuse the change, and expect a new gate to sometimes refuse a legitimate edit.

## Our rules enforced in code

These refuse the change before it lands, with no model judgement in the loop.

| rule (as written in prose) | where the code refuses it |
|---|---|
| Stay inside the entry's declared `files`; an undeclared path blocks the task as "outside the declaration", naming it. `docs/PLAN.json`, `docs/rows/*` and `docs/evidence/<task-id>.md` are bookkeeping. | `plan-loop/scripts/run-plan.ps1` `Get-ScopeStrays` (:533) + `Test-ScopeBookkeeping` (:516-527), called at :3590 on `git diff --name-only <base>..HEAD`. |
| Do not edit `docs/RESUME.md` unless the entry declares it. | Same scope check: `docs/RESUME.md` is deliberately not in the bookkeeping list (:508-511), so it is a stray unless declared. |
| Do NOT state or invent the version; the driver owns the bump. | `plan-loop/scripts/plan-merge.ps1` `Find-VersionEdits` (:355) refuses a branch that changes `Cargo.toml`, `Cargo.lock`, `README.md`'s version line or `version.py` before the merge writes anything (:3858 in run-plan.ps1). |
| Leave the tree clean; commit on the branch. | The driver requires the `-Test` command to pass in the task tree and the tree to be clean, or blocks (run-plan.ps1 :66-67); `git worktree remove` (:1624) asserts the session committed. |
| Do NOT record this row done. | `plan-state.ts`'s writer refuses `done` from a session whose row names no commit the trunk holds (run-plan.ps1 :2074-2079); `scripts/plan-status.ps1 -Set <id> -Note` leaves status alone. |
| Run the repository's test command; do not edit the tests to go green. | `-Test` from `devloop.json` runs as the gate (here `python tools/check-docs.py --root . && python tools/check-claims.py --root .`); `-FrozenTests` copies branch-changed test files back to base before it runs (run-plan.ps1 :196-202). |
| A queued row carries an acceptance a machine can run. | `tools/manager.py add_row` refuses a prose acceptance with 400 naming "runnable command"; pinned by `tools/gate-row-acceptance.py` (known-bad case and control rows). |
| A gate claim in docs names its date and evidence path. | `tools/check-claims.py` (part of the harness-lab round gate in `devloop.json`). |
| Docs are UTF-8, never conflicted, never empty. | `tools/check-docs.py` (part of the round gate; also runs `tools/check-goals-doc.py` on this tree). |
| A checker must catch one known-bad case (README rule 7). | Partly in code: `tools/protocol-check.ps1` section 2 runs `check-skills-spec.py` against `tools/fixtures/bad-skills` and judges its exit code, not its last line (lines 32+). The other gate tools carry hand-written seeds (e.g. `gate-row-acceptance.py`), not a blanket check. |

The driver's own loop (claim registry `plan-claim-fields.ps1`, merge lock, `plan-state.ts check`) is
code too, and `devloop.json` lists a `sweep` per project; `harness-lab`'s `test` and `sweep` are the
same two commands.

## Rules stated only in prose

These live in the brief `run-plan.ps1` generates (lines 2114-2141), the global `AGENTS.md`, or
`README.md`; no script in `tools/` or `plan-loop/scripts/` tests them. A session that breaks one
passes the round gate if it stays inside its declared files.

| rule | source | why no code sees it |
|---|---|---|
| Write this turn's notes in **one** file, `<date>-<task-id>-<worker>.txt`; never edit `notes\README.md`, `notes\INDEX.md` or another turn's note. | brief (`run-plan.ps1` :2132-2135) | `Test-ScopeBookkeeping` (:513) allows `notes\*` wholesale. `tools/protocol-check.ps1` checks note headings and that `notes/INDEX.md` lists the files, but it is not in `devloop.json`'s `test`, and it does not tell whose note a changed file was. |
| Never touch `C:/Users/kevin/Pictures/zimage-ui`. | brief (:2139) | Zero matches in `tools/` and `briefs/`; the path is outside the worktree the scope check diffs (`git diff` in the tree). |
| Do not open a window on the person's screen. | brief (:2138) | Not checked; only the scheduled sweeps split app-driven gates. |
| Do NOT merge, rebase or push master; the driver merges and pushes. | brief (:2136) | The driver performs the merge and `Find-VersionEdits`/scope run before it, but nothing refuses a session that manually pushes; the consequence is mitigated, the action is not tested. |
| Prove it: evidence written into `docs/evidence/<task-id>.md`; claims without evidence are failures. | brief (:2120-2121) | The bookkeeping list permits the file; nothing requires it. This row's gate only exists because the row's acceptance named it by hand. |
| A row's acceptance command (`<gate> must exit 0`) is what judges the row. | `docs/rows/*.json` | The driver runs `devloop.json`'s `test`, not a command parsed from the acceptance. The acceptance is read by a person or by the row's own `tools/gate-*.py` if someone runs it. |
| Never `git add -A`; stage paths by name. | `README.md` rule 4 / `AGENTS.md` | The stray-path check catches the extra file at merge, not the command; a scan commit that staged someone else's file inside its declared paths would pass. |
| Every claim dated; quote the report, not the README; no invented sources. | `README.md` rules 2, 5, 6 | Machine-checkable only in the CLAIM form (`check-claims.py`); free prose is left alone by design. |

## Prose-only rules worth moving into a gate

Smallest first; each is a refusal a script can make with no judgement.

1. **A note edit may only touch this turn's own note file.** One clause in `run-plan.ps1`'s
   `Test-ScopeBookkeeping`: for `notes\*`, allow only
   `notes\<date>-<task-id>-<worker>.txt` (the row id must match the task), and refuse
   `notes\README.md`, `notes\INDEX.md` and any note whose name carries another task id. Cost: a few
   lines and one fixture, same shape as the existing `docs\evidence\<id>.md` exemption at :524. This
   is the two-writers-in-one-repo rule the brief repeats every round; today the scope check waves
   every note through.
2. **The row's acceptance gate is run before merge.** `run-plan.ps1` already has the acceptance text
   in the ledger; extract a leading `python <path> ...` / `powershell ... must exit 0` command and
   run it beside `-Test` in the task tree (or refuse an acceptance that names no runnable command, the
   check `manager.py` already applies at filing time). Today `harness-lab`'s round gate
   (`check-docs.py && check-claims.py`) would pass this row even if
   `tools/gate-code-enforcement-readback.py` had never existed; the row was made honest only because
   it was hand-written into the acceptance and this session ran it.
3. **Each `tools/gate-*.py` proves it can fail.** README rule 7 is enforced only for
   `check-skills-spec.py` in `tools/protocol-check.ps1`. A protocol-check loop over `tools/gate-*.py`
   requiring a `--selftest` or seeded red case (the `check-claims.py` pattern) would close the rest of
   the pack; larger, because 44 gate/check scripts would have to grow a known-bad case.

Not worth a gate: "never open a window" (already split by `devloop.json`'s `sweepAppDriven`) and the
`Pictures/zimage-ui` path (outside the tree the loop diffs; a person-level `AGENTS.md` constraint,
no filesystem guard in this repo).

## Verification, run 2026-12-29

At base, before this file existed:

```
$ python tools/gate-code-enforcement-readback.py
gate: FAIL - docs/evidence/code-enforcement-readback-2026-12-29.md is missing
exit=1
```

CLAIM | gate: python tools/gate-code-enforcement-readback.py | date: 2026-12-29 | evidence: docs/evidence/code-enforcement-readback-2026-12-29.md

CLAIM | gate: python tools/check-docs.py --root . | date: 2026-12-29 | evidence: docs/evidence/code-enforcement-readback-2026-12-29.md

```
$ python tools/gate-code-enforcement-readback.py
gate: OK - code-enforcement readback recorded
exit=0
```

```
$ python tools/check-docs.py --root .
check-docs: ok
exit=0
```

The gate checks for the three paper numbers as literal substrings ("55 of 480", "0/64"), the citation
("2612.45209") and the words code/prose/enforce plus a `run-plan` or `gate` reference, so the four
acceptance data points are machine-checked in this file rather than asserted in chat.

## Not measured here

- The paper itself was not fetched; the numbers are quoted from `HARNESS-NEWS-2026-12-29.md` §5 item
  3, which is the scan's record of #45209. No claim is made about the paper's method beyond that
  quote.
- Which prose-only rules sessions actually break was not measured; there is no log of brief-rule
  violations to count, so the list above is a readback of where each rule is (and is not) checked.
