# harness-compare records the served model, the fallback flag and cached input tokens (2026-12-29)

Row `harness-compare-records-the-served-model`. Branch `plan/harness-compare-records-the-served-model`. No model
was loaded; every measurement below is a stub-arm selftest or a gate run.

## Base measurement (before this change)

Measured 2026-12-29 20:31 at base commit `3a52f54`:

- `python tools/gate-harness-compare-served-model.py` exited 1, naming every missing contract item:
  `--selftest-served-model` was an unrecognized argument (argparse exited 2); none of `requested_model`,
  `served_model`, `model_fallback` or `cached_input_tokens` existed in `tools/harness-compare.py`; and
  `docs/evidence/harness-compare-served-model.md` did not exist.
- `git show HEAD:tools/harness-compare.py | grep -nE 'served_model|requested_model|model_fallback|cached_input_tokens|selftest-served-model'`
  printed `NO_MATCHES_IN_TOOL_AT_HEAD`.
- HARNESS-NEWS-2026-12-29 section 7 measured the same gap: `tools/harness-compare.py` has no `cached_input_tokens`
  or `served_model` column. Our `config.yml` `retry.fallbackChains` degrades `slow`, `default` and the vision-exp
  model to `deepseek-flash`, so a recorded arm can have been served by a different model than the one it names,
  and nothing in the attempt record shows it. inspect_ai #7582 reports Mistral cached prompt tokens under
  `input_tokens_cache_read` (a key name our transcript reader did not understand).
- The base scoring path carried `first_run`, `timed_out` and `bugs_left`; the row had to keep all three.

## What changed

- `tools/harness-compare.py`:
  - `Server.metrics()` reads `llamacpp:prompt_tokens_cached_total` into `cached_prompt_tokens` (checked before the
    broader `llamacpp:prompt_tokens` match so the cached counter is not folded into prompt tokens). The stub server
    now exposes that counter (`+2` cached tokens per request) and accepts a `model` name for the selftest fixtures.
  - Transcript readers: `model_from_transcript()` reads the model a session transcript names (a `model:` /
    `served-model:` line or a JSON `"model": "..."` field; the last match wins);
    `cached_tokens_from_transcript()` sums occurrences per known key (`cached_input_tokens`,
    `input_tokens_cache_read` from inspect_ai #7582, `cache_read_input_tokens`, `cached_tokens`) and takes the
    highest key total so alias spellings of one value are not double-counted.
  - `attempt_model_fields(harness, server, transcript, before, after)` builds the four fields:
    `requested_model` = the harness's `model_id`; `served_model` = the model the transcript names, else
    `server.model`, else the requested model; `model_fallback` = true when `requested_model` and `served_model`
    differ (a provider prefix like `local/` is treated as the same model); `cached_input_tokens` = the server
    cached-counter delta over the session, else the transcript count, else `0` (never folded into `tokens['in']`).
    An attempt refused before any session ran records `served_model: null`, `model_fallback: false`,
    `cached_input_tokens: 0`.
  - `ATTEMPT_FIELDS` now includes `requested_model`, `served_model`, `model_fallback` and `cached_input_tokens`;
    `Results.attempt` defaults them so every attempt record carries all four, and `run_matrix` writes the measured
    values into passed, failed, refused and timed-out attempts.
  - Rows (live and rebuilt from the results file) carry `requested_model`, `served_model`, `model_fallback` and
    the summed `cached_input_tokens`; the Markdown report table gains the four columns and a paragraph stating the
    fallback and cached-token meanings.
  - `--selftest-served-model` runs two stub arms (`ServedModelStubHarness`, mode `fix`) over one seeded task
    against the stub model, with the stub script printing a `model: <served>` line that becomes the session
    transcript: arm A requests `stub-requested` and names `stub-requested`; arm B requests `stub-requested` and
    names `stub-fallback`. It asserts the row and attempt values, the report rebuilt from the results file, the
    direct transcript parser (including the #7582 `input_tokens_cache_read` key), and that the repository tree is
    byte-identical afterwards.
- `tools/gate-harness-compare-served-model.py`: pre-written by the claim; read and run here, unchanged.
- `notes/INDEX.md`: regenerated with `powershell -NoProfile -File tools/notes-index.ps1 -Repo .` because the
  claim commit added this turn's worker note and `tools/check-docs.py` fails a stale index (the gate runs
  check-docs on this tree).

## Fixture outcomes

`python tools/harness-compare.py --selftest-served-model` (measured 2026-12-29, exit 0):

```
harness-compare: arm-a     canary ok (7 prompt token(s), 0.2 s)
harness-compare: arm-a     claims-gate-evidence-without-date first_run
harness-compare: arm-b     canary ok (7 prompt token(s), 0.2 s)
harness-compare: arm-b     claims-gate-evidence-without-date first_run
harness-compare: served-model arm-a: requested_model=stub-requested served_model=stub-requested model_fallback=false cached_input_tokens=2
harness-compare: served-model arm-b: requested_model=stub-requested served_model=stub-fallback model_fallback=true cached_input_tokens=2
harness-compare: selftest-served-model ok - arm A requested_model=stub-requested served_model=stub-requested model_fallback=false; arm B requested_model=stub-requested served_model=stub-fallback model_fallback=true; both cached_input_tokens=2
```

- Arm A (requested `stub-requested`, transcript names `stub-requested`): `requested_model=stub-requested`,
  `served_model=stub-requested`, `model_fallback=false`, `cached_input_tokens=2`, outcome `first_run` (1/1).
- Arm B (requested `stub-requested`, transcript names `stub-fallback`): `requested_model=stub-requested`,
  `served_model=stub-fallback`, `model_fallback=true`, `cached_input_tokens=2`, outcome `first_run` (1/1).
- Both results attempt records carry all four fields with those values, and a report rebuilt from the results file
  alone keeps them. The transcript parser directly read `model: named-model` and
  `{"usage": {"input_tokens_cache_read": 9}}` as served model `named-model` and 9 cached tokens.
- The cached value is the stub server's `llamacpp:prompt_tokens_cached_total` delta (2 per request), proving the
  count is measured rather than defaulted to 0 and is not added to `tokens['in']` (still the 7 prompt tokens).

## Checks run

- `python tools/harness-compare.py --selftest-served-model` -> exit 0 (output above).
- `python tools/harness-compare.py --selftest-timeout` -> exit 0 (the timeout path still scores a killed session
  as `timed_out`, not a pass).
- `python tools/harness-compare.py --selftest-bugs-left` -> exit 0 (`bugs_left` and `reported_vs_verified` still
  record and rebuild from the results file).
- `python tools/harness-compare.py --selftest` -> exit 0 (the existing stub matrix, report header and
  attempt-field assertions still pass).
- `python tools/gate-harness-compare-served-model.py` -> exit 0, printing
  `gate: OK - harness-compare records the served model, the fallback flag and cached input tokens`.
- `python tools/check-docs.py --root .` -> exit 0, `check-docs: ok`.

## Scope and limits

- No real arm was run: the served-model values in this evidence come from stub transcripts and the stub server's
  cached counter. A real run records `served_model` from the session transcript's `model:`/`served-model:` line or
  JSON `"model"` field, else the model server's own model name; an arm whose fallback is invisible in its
  transcript and to the local server (e.g. an internal redirect that names nothing) still records the server's
  model and cannot be distinguished - the contract is "the model the transcript or server actually names".
- `cached_input_tokens` reads llama.cpp's `llamacpp:prompt_tokens_cached_total` metric or the transcript keys
  above; a provider that reports cached tokens under another key contributes `0` and is never invented. Legacy
  results files without the four fields read as `requested_model: null`, `served_model: null`,
  `model_fallback: false`, `cached_input_tokens: 0` when rebuilt by `--report`.
