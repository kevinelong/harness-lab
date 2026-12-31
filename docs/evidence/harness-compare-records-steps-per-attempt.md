# harness-compare records steps (assistant turns) per attempt (2026-12-31)

Row `harness-compare-records-steps-per-attempt`. Branch `plan/harness-compare-records-steps-per-attempt`. No
model was loaded; every measurement below is a stub-arm selftest or a gate run on temporary files.

## Base measurement (before this change)

Measured 2026-12-31 at the branch base (commit `6cba6a5`):

- `python tools/gate-harness-compare-records-steps.py` exited 1, naming every missing contract item:
  `python tools/harness-compare.py --selftest-steps` exited 2 (unrecognized argument), the evidence document did
  not exist, and `tools/harness-compare.py` had no `steps` field on an attempt record.
- The scoring path summed `tokens`, `seconds` (minutes) and `cost_usd` per arm; an attempt record carried no count
  of assistant turns, so a harness that takes 2.6x the steps for the same tokens could not be told from one that
  took fewer.
- Market context (HARNESS-NEWS-2026-12-31 section 2.9; Vals Harness Benchmark,
  `www.vals.ai/benchmarks/harness-benchmark`, updated 2026-12-09; readback in
  `docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md`): steps move up to **2.6x** per harness - Claude
  Opus 5.5 takes **46,166** steps in Claude Code vs **26,557** in Pi vs **17,498** in OpenCode (46,166 / 17,498 =
  2.64x; GPT-6.2 Sol 11,005 / 8,264 / 5,793; Gemini 4 Neon 14,404 / 10,967 / 7,715) - while accuracy stays within
  **6 points** for the same model: Claude Opus 5.5 scores **58.63%** (Claude Code) vs **60.75%** (OpenCode) vs
  **63.60%** (Pi), a 4.97-point spread. A report carrying no steps column reads those three harnesses as the
  same model at the same tokens when one takes 2.6 times the turns.

## What changed

- `tools/harness-compare.py`:
  - `steps_from_transcript(path)` counts assistant turns in the session transcript this tool writes for one
    session (`<transcripts>/<harness>-<task>-s<session>.txt`): each JSON line naming `role`/`type`/`message.role`
    == `assistant` (Claude stream-json events, OpenAI-style message records) is one turn, each `assistant:` line
    is one turn, and when no turn line exists a JSON result object's integer `num_turns` (Claude Code
    `--output-format json`) is the reported count. Only the output after the `--- output ---` header is read, so
    the prompt line in the header can never count as a turn. The count is a measured `0` when the transcript
    exists with no assistant turn, and `None` (null) when no transcript was recorded (an attempt refused before
    any session ran) - never `0` for a missing transcript.
  - `ATTEMPT_FIELDS` now includes `steps`; `Results.attempt` defaults it to `None` so every attempt record
    (passed, failed, refused, timed out) carries it. `run_matrix` counts `steps` from the transcript it just
    wrote and passes it into each session attempt record, and writes `steps=null` for prompt refusals where no
    transcript exists. The sum is also accumulated on the harness row (`steps` stays `None` until an attempt
    records a count).
  - `rows_from_results` rebuilds the row's `steps` total from attempt records alone (None when no attempt
    recorded a transcript), `cell` renders it as a count or `not captured` (never `0` for a missing value), and
    the Markdown report table now carries a `steps` column between `tokens/solved task` and
    `interruptions_per_task` with a paragraph defining it. `steps` is a separate field and is never folded into
    `tokens` (`tokens` stays `{in, out}`).
  - `StepsStubHarness` plus `--selftest-steps`: arm `steps-a` prints 2 `assistant:` turn lines into its session
    transcript; arm `steps-b` is given a prompt larger than the served context, so it is refused before any
    session runs and no transcript is recorded. The selftest asserts the row and attempt `steps` values, that
    `tokens` holds only `in`/`out`, that every `ATTEMPT_FIELDS` field is present, that a transcript with no
    assistant turn reads a measured `0`, that a missing transcript reads null, that header prompt lines are not
    counted, that JSON assistant records and Claude's `num_turns` are read, that the report rebuilt from the
    results file keeps `steps`, and that the repository tree is byte-identical afterwards.
  - `first_run`, `timed_out`, `bugs_left`, `ties` and `judge_approved_wrong` are unchanged in the scoring path.
- `tools/gate-harness-compare-records-steps.py`: pre-written by the claim; read and run here, unchanged.

## Fixture outcomes

`python tools/harness-compare.py --selftest-steps` (measured 2026-12-31, exit 0):

```
harness-compare: steps-a   canary ok (7 prompt token(s), 0.2 s)
harness-compare: steps-a   claims-gate-evidence-without-date first_run
harness-compare: steps-b   canary ok (7 prompt token(s), 0.2 s)
harness-compare: steps-b   claims-gate-evidence-without-date refused: prompt 100156 > ctx 100000
harness-compare: steps steps-a: steps=2
harness-compare: steps steps-b: steps=null
harness-compare: selftest-steps ok - arm steps-a steps=2 (2 assistant turns in its transcript); arm steps-b steps=null (refused before any transcript was recorded); a transcript with no assistant turn reads a measured 0
```

- Arm `steps-a`: its session transcript records 2 assistant turns -> `steps=2`; its attempt record carries
  `steps: 2` and `tokens` unchanged as `{in, out}`; it still scores `first_run=1`.
- Arm `steps-b`: refused before any session ran, no transcript file exists -> `steps=null`; the attempt record
  carries `steps: null` (never `0`).
- Transcript fixtures asserted in the same run: existing transcript with no assistant turn -> `0`; missing
  transcript -> `null`; header prompt containing `assistant:` -> not counted; two JSON assistant records plus one
  `assistant:` line -> `3`; Claude result object with `num_turns: 5` -> `5`.
- A report rebuilt from the results file alone keeps `steps` on both rows (`2` and `null`) and carries the
  `steps` column in its table.

## Checks run

- `python tools/harness-compare.py --selftest-steps` -> exit 0 (output above).
- `python tools/gate-harness-compare-records-steps.py` -> exit 0 (`gate: OK`).
- `python tools/check-docs.py --root .` -> exit 0.
- `python tools/harness-compare.py --selftest` -> exit 0 (the existing stub matrix, report header and
  attempt-field assertions still pass with `steps` in `ATTEMPT_FIELDS`).
- `python tools/harness-compare.py --selftest-timeout`, `--selftest-bugs-left`, `--selftest-judge`,
  `--selftest-served-model`, `--selftest-controls` -> exit 0 (the existing scoring fields are preserved).

## Scope and limits

- Steps are counted from the session transcript this tool writes (the captured harness output). Arms that print
  plain prose with no assistant-turn records read a measured `0`, not an inferred count; Claude Code's
  `--output-format json` result supplies `num_turns` directly.
- No real harness run was performed; a real run would populate `steps` from each arm's transcript the same way.
- Attempts from results files written before this row lack `steps`; `rows_from_results` reads them as `None`
  (`not captured`) and `Results.attempt` defaults new records to `None`.
