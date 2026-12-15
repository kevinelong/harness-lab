# A rerun resumes the results file it was given; only a refused cell is retried

Task `a-resumed-comparison-skips-a-cell-it-measured`. Measured 2026-12-06. The failure this fixes: `Results.__init__`
opened the results file with mode `w`, so a second `--run` aimed at the same `--results` path truncated what the
first run measured, and a run killed at cell 40 of 48 could not continue without losing the 40 or hand-editing the
file. Source shape, one layer up: OpenCode v2.4.5 (2026-12-04) fixed a restart that reopened queued prompts, and
gstack-evals #475 halted two runs for 48 hours when a resume reopened an already-opened trial.

## What changed, in `tools/harness-compare.py`

1. **`Results(path, append=True)` opens with mode `a`.** `--run` asks `resume_state()` about the path before it
   loads a model. A path holding a run is continued - the header and every attempt on disk stay. A path with no
   file (or an empty one) is truncated and written fresh, exactly as before. The default is still truncation, so a
   stale file cannot leak into a run that never measured it.
2. **Completed cells are skipped, announced and not restarted.** `completed_pairs()` names every
   `(harness, task, seed)` whose file record includes an attempt that ran (`passed` or `failed`). `run_matrix()`
   prints `skipped (already measured)` for each and creates no repository copy, seed, transcript or attempt.
   A pair whose ONLY attempt is `refused:` is not complete - the request never reached generation, so the harness
   was never measured - and is retried. A pair with a refusal after a real attempt (session 2 refused after a
   failed session 1) is complete; that harness did fail the task.
3. **`--report` counts each retried cell once.** `latest_generation()` keeps a cell's attempts from its latest run
   (the suffix from the last session-1 attempt), so the refusal that triggered a retry does not add a second
   session, its seconds or its tokens to the row. `completed_pairs`, the skip and this dedupe are the same three
   functions `--run` uses, and `--selftest` exercises them.
4. **An `end` record vouches only for the attempts before it.** `load_results()` now reports a file as partial when
   an attempt follows the last `end`; a resumed run that is killed therefore cannot read as complete.
5. **A resume is recorded in the file** (`{"kind": "meta", "resumed_at": ..., "resumed_from_attempts": N}`), and
   the model, `ctx` and tariff are compared to the header before loading: a resume at a different model, context
   or price is refused with `SystemExit`, because one report would compare unlike runs.

### `--run --results <path>` decision table

| the path | the file says | what the run does |
|---|---|---|
| does not exist, or is empty | nothing | truncates, writes the `run` header, measures every cell |
| holds a cell with a `passed`/`failed` attempt | complete cell | announces `skipped (already measured)`, leaves the cell alone |
| holds a cell whose only attempt is `refused: ...` | no measurement | runs that cell again from session 1 |
| holds a different model, `ctx` or tariff | another run | refuses before the model loads, names every mismatch |
| was resumed and the resume died | `end` is before the new attempts | `--report` says `Partial results` |

## Evidence

### The tool's own selftest

```
$ python tools/harness-compare.py --selftest
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
every attempt on disk, an oversized prompt refused, --report from the file alone, a resumed file skips what it
measured and retries a refusal)
exit 0, 96.51 s
```

New assertions, against the real `tasks/` and a stub model server:

- a results file is truncated the way a killed run leaves one (no `end`, last attempt gone) and `load_results`
  reads it as `complete: False`;
- `resume_state()` - the function `run()` calls before loading a model - reads that file and names exactly the one
  cell it still holds; the same call at `ctx 32768` (the file says 100000) raises `SystemExit`; a path with no file
  returns `(None, [], set())`, so a fresh run truncates;
- the resumed `run_matrix()` prints `skipped (already measured)` exactly once for the one held cell, creates no
  scratch directory for it, and writes exactly one new attempt (the lost cell);
- the resumed file ends complete, the kept attempt is neither rewritten nor duplicated, and `--report` on it gives
  `first_run 2/2`, `attempted 2/2` with no problems;
- a file holding only `refused: prompt 10 > ctx 8` for a cell is excluded from `completed_pairs`; the resumed run
  retries it, the file then holds `['refused: prompt 10 > ctx 8', 'passed']`, and the report reads that cell once:
  `first_run 1`, `sessions 1`, problems `[]`;
- a fresh path holding a non-record line is truncated (no `stale line` survives) and ends complete.

The first two selftest runs **failed**, which is why these assertions have teeth: reusing one scratch for the
resumed run hit `FileExistsError` on the repository copy (a real rerun gets a new `mkdtemp`, as `run()` gives it),
and an exception before `close()` left a handle that stopped the temp tree being removed. Both were fixed in the
test's setup; the production path was not changed to accommodate the test.

### No regression in `--report` on the run that exists

The 2026-12-06 results file (51 attempts, 4 harnesses, 12 tasks) was rendered by the old code at `HEAD` and by the
new code, both to a throwaway directory:

```
$ python <HEAD>/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06.results.jsonl --out old.md
exit 0
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06.results.jsonl --out new.md
exit 0
$ diff old.md new.md
(no output: REPORT-IDENTICAL)
```

The file holds three opencode cells with two attempts (session 1 and session 2); `latest_generation()` keeps both
because the last session-1 attempt is still session 1, so existing rows are unchanged.

### A real truncated file resumes at 47 of 48

A copy of `docs/HARNESS-COMPARE-2026-12-06.results.jsonl` with the `end` record and the last finished attempt
removed - the state a killed run leaves - read through the same function `--run` calls:

```
run header: model='Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf' ctx=65536 price=0.0/0.0 harnesses=4 tasks=12
record kinds in file order: ['run', 'harness', 'attempt'] ... last: {'complete': True, 'kind': 'end'}
dropped attempt: claude tasks-gate-missing-seed session 1 failed
resume decision: attempts on disk=50, completed cells=47 of 48, to run=1
truncated file complete? False
```

Exactly the dropped cell would be measured again; the other 47 are announced and skipped.

### A refused-only cell is retried, and the report counts it once

The same real file with one attempt (`opencode / claims-gate-evidence-without-date`) rewritten as a pre-send
refusal, to exercise the rule on real data:

```
mutated pair in completed set? False | completed cells 47 of 48
report row for that cell: ['refused: prompt 65537 > ctx 65536']
```

The pair is excluded from the skip set, so a resumed run retries it; until it is retried the report names the
refusal and is incomplete by `report_complete`'s existing rule. The post-retry count-once behaviour is the one the
selftest measures above (`sessions 1`, `first_run 1`).

## What this does not prove

- **No real model was loaded.** Every measurement above uses the tool's stub server (or a file the tool's own
  parser reads). The lab gates (>=9 GiB free physical, >=8 GiB commit headroom, one inference workload) were left
  alone.
- **`run()` was not driven end to end**, because `--run` loads llama-server. Its resume decision is the single call
  `resume_state(results_path, model_path, ctx, price_in, price_out)` and its matrix call passes the returned
  `skip_pairs`; both are the functions the selftest exercises, and the append choice is `append=resumed_meta is not
  None` at the one `Results(...)` construction in `run()`.
- **A real rerun gets a new scratch directory** (`mkdtemp`), so a resumed run's transcripts are separate from the
  first run's; the results file is the shared evidence, not the scratch.
- **`seed` here is the seed file name**, as the acceptance names the pair. A task whose seed file changed while
  keeping its name is measured again as the same pair only if its earlier attempt is missing or refused; the seed
  hash an attempt already carries is not compared by the skip rule.
- **`--prune-scratch` on a resumed run** replaces the recorded `scratch` with `None` (the `meta` record's existing
  semantics). The first run's scratch is not deleted, but the file no longer names it.

## Re-verified on the current tree (2026-12-14)

The implementation is already on `master` (merged at 7a40144f3); the row was re-dispatched from the split-row queue
with status pending. Nothing in the code needed changing. The acceptance was re-run on the current tree, which has
since gained the ranking, per-solved and corrections rows:

```
$ python tools/harness-compare.py --selftest
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
every attempt on disk, an oversized prompt refused, a smaller configured context named on its row and beside the
refusals while the served size is not, --report from the file alone, a resumed file skips what it measured and
retries a refusal, ...)
EXIT=0, 178.45 s
```

The resume assertions - truncated file read as partial, `completed_pairs` naming the one kept cell, `resume_state`
refusing a different `ctx` and returning `(None, [], set())` for a fresh path, `skipped (already measured)` printed
once with no scratch copy for the skipped cell, the refused-only cell retried to `passed` and counted once
(`sessions 1`, `first_run 1`), and a fresh path truncating a stale line to a complete file - all pass unchanged.
