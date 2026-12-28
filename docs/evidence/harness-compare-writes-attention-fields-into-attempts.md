# harness-compare writes interruptions and review_minutes into each attempt record (2026-12-28)

Row `harness-compare-writes-attention-fields-into-attempts`. Branch
`plan/harness-compare-writes-attention-fields-into-attempts`. Source:
`docs/evidence/harness-compare-reports-interruptions-and-review-time.md` (landed c45c697f8) - the report already
had the two attention columns, but its "What this does not prove" recorded that neither field was in the attempt
schema, so every real row printed `not captured`. No model was run for this row; every measurement below is a
selftest or a CLI run on temporary files.

## What changed

- **`tools/attention-fields.py`** (new, stdlib only): the two sources the attempt schema was missing.
  - `--interruptions <transcript>` counts the LINES in one attempt transcript that match the documented prompt
    markers, prints one JSON integer on stdout, and exits 0. An existing transcript with no matching line is a
    measured `0`. A missing transcript exits 2 and names the file on stderr - never 0, because nothing was counted.
  - `--review-minutes <sidecar.json> --key <harness>/<task>/s<session>` prints one JSON number from the
    hand-recorded sidecar, or prints JSON `null` (exit 0) and names the key on stderr when the key is absent -
    never an invented 0. A missing sidecar, non-JSON sidecar, non-object sidecar or non-numeric/negative value
    exits 2 naming the file.
  - The same functions (`count_interruptions`, `load_sidecar`, `review_minutes`) are what
    `tools/harness-compare.py` imports.
- **`tools/harness-compare.py`**:
  - loads `tools/attention-fields.py` alongside `tools/compare-attention-metrics.py`;
  - adds `--review-minutes <sidecar.json>` on the command line (validated before anything loads; passed through
    `run()` into `run_matrix()`);
  - writes `interruptions` and `review_minutes` into every `kind: attempt` record (via
    `attention_fields()`), for passed, failed and in-session refused attempts, and for the pre-session
    `refused: prompt N > ctx M` attempts as null interruptions (no transcript was written);
  - updates the docstring and the report footnote, which previously said the attempt schema did not record the
    two fields;
  - extends `--selftest`: every attempt record must carry `interruptions` (int >= 0) and `review_minutes`; a
    stub harness that prints two approval-prompt lines per session plus a sidecar naming its
    `<harness>/<task>/s1` key records `interruptions = 2`, `review_minutes = 2.5`, and the rebuilt row shows
    `interruptions_per_task = 2.0`, `review_minutes = 2.5`; a sidecar-less attempt records `interruptions = 0`
    and `review_minutes = null`.
- The existing `compare-attention-metrics.py` aggregation contract is unchanged: it already reads
  `interruptions` and `review_minutes` from attempt records and prints the columns once they are present.

## Prompt markers

The documented regex, used on each line of the transcript (one `re.search` per line, case-insensitive):

```
(?i)\b(approve|approval|allow this command|permission request)\b
```

The transcript is the per-session file `harness-compare.py` already writes as
`<harness>-<task>-s<session>.txt` (command line, exit/minutes line, then `--- output ---` and the harness output).
A line matches when any marker appears as a word. `0` is a measured count for an existing transcript; a missing
transcript is a named refusal.

## Review-minutes sidecar schema

A hand-recorded JSON object, given on the command line with `--review-minutes <sidecar.json>`, keyed
`<harness>/<task>/s<session>` (the same values `harness-compare` writes into the attempt record):

```json
{
  "omp/caps-gate/s1": 4.5,
  "codex/caps-gate/s2": 12
}
```

Values are non-negative numbers of minutes a person spent reviewing that attempt's diff afterwards. An absent
key yields JSON `null` (the report prints `not captured`); with no sidecar at all every attempt records
`review_minutes: null`.

## What each field measures, and what stays `not captured`

| field | source | recorded for a new run |
|---|---|---|
| `interruptions` | prompt-marker lines counted in the session transcript by `tools/attention-fields.py` | Always an int for an attempt that ran a session - including `0` for the non-interactive arms, whose approvals are bypassed by configuration, so `0` is a *measured* count of prompt lines printed in their transcripts. `null` for an attempt refused before any session ran (no transcript exists, so nothing was counted - never 0). |
| `review_minutes` | hand-recorded `--review-minutes <sidecar.json>` keyed `<harness>/<task>/s<session>` | A number only for keys the person recorded. With no sidecar or an absent key the attempt records `null` and the report prints `not captured` - post-hoc diff review is a human measurement no run can produce, and it is never invented as 0. |

What stays `not captured`:

- **Historical results files** (`docs/HARNESS-COMPARE-*.results.jsonl`) written before this row: their attempt
  records carry neither `interruptions` nor `review_minutes`, so reports regenerated from them (`--report`)
  still print `not captured` for both columns. `harness_attention()` returns `None` when any counted attempt
  lacks the field.
- **`review_minutes` for any attempt whose key is absent from the sidecar** (or when no `--review-minutes` was
  given): `None` in the attempt record, `not captured` in the row.
- **`interruptions` for a pre-session refusal** (`refused: prompt N > ctx M` before a session starts): `null` in
  the attempt record, and refused attempts are excluded from the row metric by
  `compare-attention-metrics.py` anyway.
- **A prompt that is not written to the transcript** is not counted: the count is a property of the transcript
  file the tool writes, not of an interactive UI's rendering.

## Evidence

### attention-fields selftest and CLI

```
$ python tools/attention-fields.py --selftest
attention-fields: selftest ok
interruptions=3 review_minutes=4.5
EXIT:0
```

The selftest asserts: a clean transcript counts 0; transcripts with 1 and 3 marker lines count 1 and 3; a missing
transcript raises a refusal naming the file; a present sidecar key returns 4.5; an absent key returns None; no
sidecar returns None; a malformed sidecar raises a refusal naming the file.

CLI on temporary files (2026-12-28):

```
--interruptions none.txt          -> exit 0, stdout 0
--interruptions three.txt         -> exit 0, stdout 3
--review-minutes review.json --key omp/task-a/s1     -> exit 0, stdout 4.5
--review-minutes review.json --key omp/missing/s1    -> exit 0, stdout null
  stderr: attention-fields: key 'omp/missing/s1' not in sidecar ...review.json - not captured
```

`three.txt` was `Approve x\nAllow this command? (y/n)\napproval required\nno prompt here\n`; `none.txt` had no
marker line; the sidecar was `{"omp/task-a/s1": 4.5}`.

### Gate and harness-compare selftest (2026-12-28)

```
$ python tools/gate-attention-fields.py
gate: OK - attention-fields.py counts prompts, reads the review sidecar, and harness-compare writes both
EXIT:0

$ python tools/harness-compare.py --selftest
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, ...)
EXIT:0

$ python tools/gate-compare-interruptions.py
gate: OK - harness-compare reports interruptions_per_task and review_minutes
EXIT:0

$ python tools/check-docs.py --root .
check-docs: ok
EXIT:0
```

The harness-compare selftest's attention block (stub `stub-prompts` printing `Approve running the acceptance
check? [y/N]` twice per session, sidecar `{"stub-prompts/<task>/s1": 2.5}`) asserts the attempt record carries
`interruptions == 2` and `review_minutes == 2.5`, the row rebuilt from the results file carries
`interruptions_per_task == 2.0` and `review_minutes == 2.5`, and a sidecar-less `stub-plain` attempt records
`interruptions == 0` with `review_minutes is None`.

## What this does not prove

- No real arm was run: the only non-null attention numbers here come from the stub selftest and the CLI on
  synthetic files. A real `--run` will count prompt lines in real transcripts and read recorded sidecar keys,
  but no real-run attention figure is claimed in this row.
- The stub transcripts are the tool's own format; a harness whose interactive prompt appears only outside the
  captured output (for example in a terminal UI) is not counted.
- `review_minutes` remains a human-recorded number: nothing here produces it automatically.
