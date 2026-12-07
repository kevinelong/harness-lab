# An arm refuses only at its own configured context, and the difference is recorded

Task `an-arm-runs-at-the-context-the-run-serves`. The defect is measured 2026-12-06f
(`HARNESS-COMPARE-2026-12-06f`, served `--ctx 65536`): codex-cli 0.158.0 refused three tasks with
`prompt 35119 > ctx 32768` - its own configured window, not the one the run served. codex was scored on 9 of 12
tasks while claiming a comparison against plain's 12, and nothing in the report said the arm had a smaller window
than the model. The refusal itself was already honest (`tools/harness-compare.py`, `refusal_from_output`); what was
missing is the configuration difference it proves.

## What changed, in `tools/harness-compare.py`

1. **Every adapter answers `own_ctx()`** - the context its own configuration gives its model, or `None` when it
   takes the served one. `Harness` returns `None` (plain, opencode, claude); `OmpHarness` returns the served
   `--ctx`, and its `prepare()` now writes that number into `models.yml` (`contextWindow`) instead of the fixed
   16384 it carried whatever the run served; `CodexHarness` returns its own 32768, the value the 06f refusal names.
2. **One line format, produced in one place.** `ctx_mismatch(name, own, served)` emits
   `ctx_mismatch: <arm> <n> < served <m>` when, and only when, `own < served`.
3. **`--preflight` compares before anything loads.** `ctx_comparison(names, ctx)` constructs each adapter for its
   `own_ctx()` only (no `prepare()`, no binary probe, scratch removed) and prints the line. A smaller window does
   not refuse the run - the report would then have no arm to record - it is named and the run proceeds.
4. **`--run` records it on the arm's row.** `run_matrix()` writes `ctx_config` and `ctx_mismatch` into the
   `harness` record before the arm's first task, so an arm configured below the served context records the
   difference even if no prompt happens to be refused. When a session's output names a smaller window than the
   run served (`refusal_from_output` -> `m < ctx`), the observed line replaces/augments the declared one and the
   updated `harness` record is written, so the results file carries what the arm actually refused at.
5. **The report names it beside the refusals.** The `## Refused, and why` section gains a
   `### Context: the window each arm configured for itself` list carrying the `ctx_mismatch` line, whether or not
   a refusal occurred.
6. **`--report` can derive it from an older file.** Rows rebuilt by `rows_from_results()` keep the recorded fields
   and, when a refusal verdict is present without one, `ctx_from_refusal()` turns `refused: prompt N > ctx M` with
   `M < meta.ctx` into the same line - so the existing 06f results gain the missing statement without a rerun.

## Evidence

### The selftest proves both halves

```
$ python tools/harness-compare.py --selftest
harness-compare: stub-400  canary ok (7 prompt token(s), 0.2 s)
harness-compare: stub-400  ctx_mismatch: stub-400 32768 < served 100000 - refused at its own window, not the served one
harness-compare: stub-400  claims-gate-evidence-without-date refused: prompt 35119 > ctx 32768
harness-compare: stub-400-served canary ok (7 prompt token(s), 0.1 s)
harness-compare: stub-400-served claims-gate-evidence-without-date refused: prompt 135119 > ctx 100000
harness-compare: stub-declared canary ok (7 prompt token(s), 0.2 s)
harness-compare: stub-declared ctx_mismatch: stub-declared 32768 < served 100000 - the arm is configured below the served context; its row records it
harness-compare: stub-declared claims-gate-evidence-without-date first_run
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, ... a smaller configured context named on its row and
beside the refusals while the served size is not, ...)
exit 0, 114.27 s
```

The assertions behind those lines:

- a stub whose error names 32768 while the run serves 100000 produces
  `ctx_mismatch: stub-400 32768 < served 100000` on its row **and** in the report, under the context section
  beside its `refused: prompt 35119 > ctx 32768`;
- a stub whose error names 100000, the served size, is still `refused: prompt 135119 > ctx 100000` but records
  **no** `ctx_mismatch`, and the report names none for it;
- a stub configured at 32768 that never refuses (it passes) still records
  `ctx_mismatch: stub-declared 32768 < served 100000`, and the line survives the report rebuilt from the results
  file alone;
- `ctx_comparison(['codex'], 65536) == ['ctx_mismatch: codex 32768 < served 65536']`, while
  `ctx_comparison(['codex'], 32768) == []` and `ctx_comparison(['omp'], 65536) == []` (omp writes the served size,
  so it is not named);
- `ctx_from_refusal('codex', 'refused: prompt 35119 > ctx 32768', 65536)` gives the line, and the same refusal at
  the served size gives `None`.

The full selftest remains green (12 tasks, 5 stub harnesses, silent-harness refusal, incomplete-row refusal, every
attempt on disk, resume, plain arm, ranking gate), and the tree is byte-identical afterwards - checked by the
selftest's own `snapshot(root)` comparison, which fails the run otherwise.

### `--preflight` on this machine

```
$ python tools/harness-compare.py --preflight --harnesses plain,omp,codex --ctx 65536
...
preflight: 12 task(s) selected, 32.9 GiB free, 22.9 GiB commit headroom, 0 plan worker(s) [], 0 inference process(es), 0 supervisor(s)
preflight: ctx_mismatch: codex 32768 < served 65536
preflight: that arm is not configured at the size this run serves; its refusals will name its own window, and its row records the difference
preflight: the run may start
exit=0
```

`omp` is not named because its configuration is written at the served size; `plain` has no configured window.

### `--report` on the run that found the defect

```
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06f.results.jsonl --out %TEMP%/ctx-report-06f.md
harness-compare: wrote ...\ctx-report-06f.md
$ grep -n "ctx_mismatch\|Context: the window" %TEMP%/ctx-report-06f.md
52:### Context: the window each arm configured for itself
54:- **codex**: `ctx_mismatch: codex 32768 < served 65536` - this arm's own setting is smaller than the context
    this run served, so a request larger than that window is refused before generation. The refusal records the
    arm's window, not the model's limit.
```

That is derived from the 06f refusals themselves (`ctx_from_refusal`): the older file carries no explicit field,
and the report now states the configuration difference instead of leaving the reader to infer it from
`refused: prompt 35119 > ctx 32768` beside a 65536-served header.

## What this does not prove

- **No model was loaded in this turn.** Every measurement above is the tool's stub server and stub harnesses; the
  lab's load gates and the one-inference-workload rule were left alone. The codex window is the value the 06f
  refusal named (32768), not a fresh probe of codex-cli; the code path that compares and records it is exercised
  with stubs on both sides of the boundary (below 100000 and equal to 100000).
- **codex is recorded, not raised.** This change does not pass `-c model_context_window` or any other override to
  codex; the acceptance allows either running at the served size or recording the mismatch, and recording is the
  option that does not depend on an unverified CLI key. omp is the arm that now runs at the served size, because
  its configuration is a file this tool writes.
- A `ctx_mismatch` is not a completeness failure: the run still publishes, with the arm's refusals attributed to
  its own window rather than to the model.
- Files changed by this task: `tools/harness-compare.py` and this evidence file only.
