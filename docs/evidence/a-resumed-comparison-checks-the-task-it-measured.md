# A resumed comparison skips a measured cell only when the task it would run is the task that was measured

Task `a-resumed-comparison-checks-the-task-it-measured`. Measured 2026-12-14. The failure this fixes:
`tools/harness-compare.py --run --results <path>` skipped a `(harness, task, seed)` cell purely on its key.
`completed_pairs()` kept `(harness, task, seed)` only, and `resume_state()` checked schema, model, `ctx` and tariff
but never the recorded `seed_sha256` or the task definition, so a corrected seed or a changed acceptance was still
announced as `skipped (already measured)` from a run that measured a different task. Source shape, one layer up:
no-mistakes v1.106.1 (PR #1861 merged 2026-12-13T22:30:54Z, `355181372f24`) gates a resume on a same-SHA fence and
names the failed proof when one does not match (docs/market/2026-12-14.md section 2).

## What changed, in `tools/harness-compare.py`

1. **`task_sha256(task)`** hashes the task definition `(acceptance, targets, statement)` as canonical JSON. It sits
   beside `file_sha256()` and is written as `task_sha256` on every attempt record `--run` writes (`run_matrix`), on
   all three attempt paths: session-1 refusal, session-2 refusal, and a ran session.
2. **`completed_cells(records)`** returns each completed `(harness, task, seed)` cell with the `seed_sha256` and
   `task_sha256` its latest attempt recorded. `completed_pairs()` remains the key set over it, so refused-only cells
   are still excluded and the report's existing semantics are unchanged.
3. **`resume_state(results_path, model_path, ctx, price_in, price_out, root)`** now takes `root` and checks each
   completed cell against the current tree: the current seed file digest and `task_sha256()` of the task in
   `load_tasks(root)`. A cell is added to the skip set only when both match. Otherwise it is left out so
   `run_matrix()` re-runs it, and the failed proof is printed once, naming `seed digest differs` or `task definition
   digest differs` (both when both fail) instead of `skipped (already measured)`. A legacy attempt with no
   `task_sha256` fails the task-definition proof and is re-run rather than skipped.
4. **`run()`** passes `root` to the one `resume_state()` call it makes before loading the model; its skip count and
   the matrix call use the returned proof-checked skip set.

## Evidence

### The tool's own selftest

```
$ python tools/harness-compare.py --selftest
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
every attempt on disk, an oversized prompt refused, a smaller configured context named on its row and beside the
refusals while the served size is not, --report from the file alone, a resumed file skips what it measured and
retries a refusal, ...)
EXIT=0
```

New assertions, against the real `tasks/` and the stub model server:

- every attempt record written by `run_matrix()` now carries `task_sha256` equal to `task_sha256()` of its task,
  and changing any one of `acceptance`, `targets` or `statement` changes the digest;
- an unchanged task is still skipped: the resumed run prints `skipped (already measured)` once and creates no
  scratch directory for the kept cell (existing assertions, passed unchanged);
- a results file whose seed file changed (`# corrected after the first run` appended to `tasks/<id>/seed.py`):
  `resume_state(..., root)` leaves the changed cell out of the skip set, keeps the unchanged cell in it, prints
  `re-run: proof failed - seed digest differs`, and the resumed matrix re-runs the changed cell (its scratch
  directory exists, the unchanged cell's does not) and writes an attempt with the new seed digest;
- a results file whose task acceptance changed (`acceptance` rewritten in `tasks/<id>/task.json`): `resume_state`
  leaves the changed cell out of the skip set, prints `re-run: proof failed - task definition digest differs`, the
  resumed matrix re-runs that cell, and the unchanged cell is still skipped exactly once.

The selftest was run after the last edit. A first run after the edits failed with
`UnboundLocalError: cannot access local variable 'cell'` at the existing `cell(partial[0], ...)` assertion because a
new selftest block assigned a local named `cell`; the unused assignment was removed and the rerun passed `EXIT=0`.
The selftest fixture restores the seed and `task.json` it mutates and verifies no file in the real tree changed.

### A real legacy results file is not skipped

The published `docs/HARNESS-COMPARE-2026-12-06.results.jsonl` was read through the new `resume_state` (read-only,
no model loaded):

```
completed cells: 48 skipped: 0 re-run lines: 48
first: harness-compare: claude    claims-gate-evidence-without-date re-run: proof failed - seed digest differs
       (recorded 006667f5..., current c151ad81...)
contains task definition: 48
```

All 48 cells that the old code skipped are now re-run: the file predates `task_sha256`, and its 2026-12-06 seed
digests also no longer match the current `tasks/`.

## What this does not prove

- **No real model was loaded.** The selftest uses its stub server and stub harnesses; the lab memory/paging gates
  and one-inference-workload rule were untouched.
- **`run()` was not driven end to end through llama-server.** Its one decision call is `resume_state(..., root)` and
  its matrix receives the returned proof-checked skip set; both are what the selftest exercises.
- **Field name.** The accepted digest is stored as `task_sha256` beside `seed_sha256`; the row names the proof
  (`task definition`), not a fixed field name. Attempt records written before this change lack it and therefore
  re-run.
- **A changed seed filename** is a different `(harness, task, seed)` key, so it was already not in the recorded
  cells; the digest fence covers a changed seed file under the same recorded name. A changed `acceptance`,
  `targets` or `statement` is caught by `task_sha256`.
