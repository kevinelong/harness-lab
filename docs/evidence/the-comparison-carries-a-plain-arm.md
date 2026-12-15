# Evidence: the-comparison-carries-a-plain-arm

Date: 2026-12-06 (implemented and merged at 21df3a0 / b539592); re-verified and report wording corrected
2026-12-14. Tool under test: `tools/harness-compare.py` (Python 3.11.9, Windows 10.0.26300).
Market source: gstack-evals #528, gstack 1.107.0.0, 2026-12-04,
https://github.com/garrytan/gstack-evals/issues/528 (plain Claude Opus 5.5 at the ceiling on four repositories;
the skill arm scored 0.677 at 1.18x cost, so the comparison was shelved). The rule borrowed is the ordering:
score the plain arm first, and do not rank a comparison that does not clear it.

## What changed (2026-12-14 turn)

The plain arm and the ranking gate were already on master. This turn corrected a statement the report made
about the plain arm after row `the-control-can-pass-a-task-with-a-second-response` gave it a second attempt
(commit 7ffd841), and re-verified the whole acceptance:

- `PlainHarness`'s docstring, the module docstring, and `render_report`'s **Plain arm** line still said the
  arm got "no second session". In fact `PlainHarness.max_sessions = 2` and `run_matrix` runs the second,
  assisted session when the first response changed files and the acceptance command still failed. All three
  now describe the loop as it is: one minimal session loop of chat completions with whole-file blocks, no
  tools and no skill pack, plus the gate-output second session only when the first changed files and failed.
  The report still names the arm as "one minimal session loop" and as the control.
- `selftest` now also asserts the report contains `no second session` nowhere, so the stale claim cannot
  come back in a regenerated report.

## The behaviour under test (current tree)

- `PlainHarness` (`plain`, registered in `HARNESS_CLASSES`): drives the fixed model through one minimal session
  loop per task - a chat completion carrying the task text, the copy's file list and the seeded files, asking
  for whole-file `<file path="...">...</file>` (and `<delete path="..."/>`) blocks; the reply's blocks are
  applied verbatim, no tools, no skill pack. `Harness.max_sessions` is 2 for every arm; the plain arm's second
  session is reached only when its first response changed files and the gate still failed, and it is handed
  the gate's own output. Attempts and the harness row go to `results.jsonl` through the same
  `run_matrix`/`Results` path as every CLI harness.
- `ranking(rows)` is the gate the report renders (with the 95% difference interval added by row
  `every-score-in-the-comparison-carries-an-interval`, commit 655c324). A harness is ranked only when its
  difference interval against the plain arm excludes zero (`lead_low > 0`), which requires a positive lead;
  a tie or a lead behind the control cannot exclude zero and is refused. The refusal names the best harness,
  its `first_run` and the plain arm's `first_run` over the common scored tasks, and `not separated` when the
  interval includes zero. The interval gate is stricter than the original one-task margin: a one-task lead on
  the 12-task set is not separated and is refused too. `report_from_results` appends a `ranking refused:`
  problem when the control exists and is not cleared, so `--run`/`--report` exit 1; a results file with no
  plain arm (every pre-existing file) still reads and exits 0, with `## Ranking refused` saying why.
- Default `--harnesses` is `plain,omp,opencode,codex,claude`. Preflight allows a plain-only run on one
  installed arm, and refuses a named comparison that lacks the control plus a contender.

## Reproduce (measured 2026-12-14 on this branch)

    python tools/harness-compare.py --selftest

Exit 0 in 166.86 s over the real 12-task set; final line begins:

    harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
    every attempt on disk, an oversized prompt refused, ... the plain arm driven through one session and its
    file blocks applied, ... a control fixing only on its second attempt scored assisted, ... a tie and
    overlapping intervals ranking nothing, a separated interval ranked, ...)

Plain-only preflight (no model loaded):

    python tools/harness-compare.py --preflight --harnesses plain

Exit 0: `preflight: 12 task(s) selected, 36.7 GiB free, 29.8 GiB commit headroom, 0 plan worker(s), 0
inference process(es), 0 supervisor(s)` / `preflight: the run may start`.

Pre-plain frozen evidence still reads:

    python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-05.results.jsonl --out <tmp>

Exit 0; the report carries `## Ranking refused` ("This run has no `plain` arm, so there is no control number
to clear; add `plain` to `--harnesses` and score it first").

## Acceptance, clause by clause

| acceptance clause | proof in `--selftest` | observed |
|---|---|---|
| `--harnesses plain` drives the fixed model through one minimal session loop, named in the report as such | `PlainHarness('plain', ...)` runs over one real task through `run_matrix`; the report is generated from that results file | 1 session for the task when the reply changes nothing (canary + 1 request = 2 total); one attempt record `harness=plain, session=1`; report names "one minimal session loop" and "`plain` is the control", and no longer claims "no second session" |
| over the same tasks, its row in `results.jsonl` like any other harness | the same file is loaded by `load_results`/`rows_from_results`; the row is rendered by the same `cell()` as the CLIs | harness record for `plain`, attempt with `seed.py` and `seed_sha256`, `first_run`/`assisted`/`minutes`/`cost_usd` in the report table; `--preflight --harnesses plain` accepts the baseline |
| the report refuses a ranking when the best harness is not at least one task above the plain arm, naming both numbers | synthetic results file: stub `plain` 1/1 and `stub-best` 1/1 through `report_from_results` | `ranking refused: The best harness, stub-best, scored 1/1 first_run against the plain arm's 1/1 ... not separated` returned as a problem; report has `## Ranking refused` and no `## Ranking` |
| `--selftest` proves a comparison that clears the plain arm is still accepted | synthetic 12-task file: `plain` 0/12, `stub-best` 12/12, `stub-second` 8/12 | `ranking` is `ranked`; problems empty; report has `## Ranking`, "a lead of 12 task(s)", 95% CI for the difference, ordered `1. stub-best` then `2. stub-second`; plain is not ranked |
| the plain arm can actually change a file (and refuses escape) | purpose-built HTTP server replies with one block, then with `../outside.txt` | reply block written byte-exactly to `docs/PLAIN.md`; traversal reply logs "refused a path outside the copy", writes 0 blocks, nothing lands outside the copy |

## Limits

- No model was loaded for this row. The lab's gates (>=9 GiB free physical, >=8 GiB commit headroom, one
  inference workload) bound a real run, and the acceptance is the tool's behaviour; the mechanics were measured
  against the selftest's stub server. A real `--run --harnesses plain` is the first command to run when the box
  is free.
- The interval gate can refuse a one-task lead on a small denominator (`not separated`); that is intentional
  from the interval row and stricter than the one-task margin the acceptance describes.
- Control strength: chat completions with whole-file writes are weaker than an agent that can run commands and
  iterate. Clearing the control shows the harness did something the bare model did not; it does not by itself
  show the harness is better than a skilled human or a stronger model. The ceiling rule is what this row
  enforces: a tie with the control ranks nothing.
