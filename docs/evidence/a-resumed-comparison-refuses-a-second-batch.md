# A resumed comparison refuses to pool attempts measured by two versions of the same harness

Task `a-resumed-comparison-refuses-a-second-batch`. Measured 2026-12-14. The failure this fixes: a resumed
`tools/harness-compare.py --run --results <path>` and a later `--report` could pool attempts from an earlier batch
with attempts measured by a newer version of the same harness CLI, so host-CLI drift read as a gain or regression
neither harness caused. Source shape, one layer up: EveryInc/compound-engineering-plugin v3.40.0 (PR #2160 merged
2026-12-13T08:31:21Z, `391045f7f733`) states that eval arms must come from one batch and names resuming an output
directory that still holds earlier cells as a way to break it (docs/market/2026-12-14.md). `resume_state()` checked
schema, model, `ctx` and tariff but never compared the per-harness version record with the version the resumed run
was about to use.

## What changed, in `tools/harness-compare.py`

1. **Every attempt record carries the harness version it was measured under.** `run_matrix()` writes
   `version=<h.version()>` on all three attempt paths (session-1 refusal, session-2 refusal, ran session), beside
   `seed_sha256` and `task_sha256`.
2. **`resume_state(..., current_versions=None)`** compares each requested harness's current version with every
   version recorded for that harness in the results file (harness records and attempt records). On a mismatch it
   stops before anything loads with a message naming the harness, the recorded version, the current version and
   telling the reader to pass a new `--results` path. A matching version still yields the same skip set, so the run
   appends and skips as before.
3. **`harness_versions(names)`** asks each real arm's `version()` in a throwaway scratch without calling
   `prepare()` or starting the model server. `run()` calls it only when `--results` points at an existing non-empty
   file, before `resume_state()`.
4. **`rows_from_results()`** builds each arm row's `version` from the `version` recorded on its attempts (falling
   back to the harness record only for legacy attempts with no per-attempt field) and keeps the distinct list as
   `versions`.
5. **`report_from_results()`** refuses before rendering or writing if any harness's `versions` spans more than one
   value, with a `SystemExit` naming the harness and the versions and saying to pass a new `--results` path.
   `--report` therefore exits non-zero, prints the refusal and writes no report.

## Evidence

### The tool's own selftest

```
$ python tools/harness-compare.py --selftest
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
every attempt on disk, an oversized prompt refused, a smaller configured context named on its row and beside the
refusals while the served size is not, --report from the file alone, a resumed file skips what it measured and
retries a refusal, the plain arm driven through one session and its file blocks applied, a first prompt built only
after the copy and its seed exist, a control fixing only on its second attempt scored assisted, time and tokens per
solved task on a stub file with a first-session and a second-session solve, a tie and overlapping intervals ranking
nothing, a separated interval ranked, a correction appended after its report was first written, ...)
EXIT=0
```

New assertions, against the real `tasks/` and the stub model server:

- every attempt record written by `run_matrix()` now carries `version == 'stub (fix)'` and the report's arm row
  carries that same version;
- a same-version resume (`current_versions={'stub-resume': 'stub (fix)'}`) returns the same skip set
  (`completed_pairs()` of the resumed file) and still skips the measured cells;
- a copied results file whose harness and attempt records say `stub (old)` while the current version is
  `stub (fix)` makes `resume_state()` raise `SystemExit` whose message names `stub-resume`, `stub (old)`,
  `stub (fix)` and `--results`;
- a results file mixing one attempt at `stub (old)` with the rest at `stub (fix)`:
  `report_from_results()` raises `SystemExit` naming the harness and both versions and writes no report file, and
  the `--report` CLI exits non-zero, prints the same names and writes no output;
- a results file whose harness record says `stub (wrong)` while every attempt says `stub (fix)` yields an arm row
  with `version == 'stub (fix)'`, proving the row reports the version the attempts were measured under.

The selftest was run after the last edit. An earlier run failed with `TypeError: not enough arguments for format
string` in the new mixed-version `SystemExit` message (three placeholders, two arguments); the message was
corrected and the rerun passed `EXIT=0` in 201.92 s. The selftest fixture restores the seed and `task.json` it
mutates and verifies no file in the real tree changed.

### The real version probe

```
$ python -c ".... harness_versions(['plain'])"
{'plain': 'plain arm (one minimal session loop, no tools)'}
```

The real `HARNESS_CLASSES` arm reports its version through the same helper `run()` calls before `resume_state()`.

## What this does not prove

- **No real model was loaded.** The selftest uses its stub server and stub harnesses; the lab memory/paging gates
  and one-inference-workload rule were untouched.
- **`run()` was not driven end to end through llama-server.** Its resume decision calls
  `resume_state(..., current_versions=harness_versions(names))` before starting the server; the selftest exercises
  `resume_state()` with both matching and mismatching current versions and `run_matrix()` writing versions, and
  `harness_versions(['plain'])` was checked directly.
- **Legacy results files** whose attempts predate the per-attempt `version` field still let the report row fall
  back to the harness record's version; resume compares the recorded harness version to the current one, so a
  resumed legacy file whose CLI version changed is refused before loading.
- **A harness record without any version** (not written by this tool) counts as `'not recorded'` on resume and is
  refused against a real current version.
