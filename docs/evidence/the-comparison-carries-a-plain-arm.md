# Evidence: the-comparison-carries-a-plain-arm

Date: 2026-12-06. Tool under test: `tools/harness-compare.py` (Python 3.11.9, Windows 10.0.26300).
Market source: gstack-evals #528, gstack 1.107.0.0, 2026-12-04, https://github.com/garrytan/gstack-evals/issues/528
(plain Claude Opus 5.5 at the ceiling on four repositories; the skill arm scored 0.677 at 1.18x cost, so the
comparison was shelved). The rule borrowed is the ordering: score the plain arm first, and do not rank a
comparison that does not clear it.

## What changed

- `PlainHarness` (`plain`) drives the fixed model through **one minimal session loop** per task: a single chat
  completion carrying the task text and a whole-file block convention (`<file path="...">...</file>`), the reply's
  blocks applied verbatim, no tools, no skill pack, no second session. It is registered in `HARNESS_CLASSES`, so
  `--harnesses plain` selects it, and it writes attempts and a harness record to `results.jsonl` through the same
  `run_matrix`/`Results` path as every CLI harness. `Harness.max_sessions` bounds the loop (2 for CLIs, 1 for the
  plain arm) and `Harness.prompt()` lets the arm ask for blocks.
- `ranking(rows)` is the gate the report renders. The best contender is the highest `first_run` (tie: `assisted`,
  then `minutes`). A ranking is presented only when `best.first_run >= plain.first_run + RANK_MARGIN` (margin 1).
  Otherwise the report carries `## Ranking refused` and names both numbers; when the plain arm exists but is not
  cleared, `report_from_results` also returns a `ranking refused:` problem, so `--run`/`--report` exit 1.
  A run with no plain arm at all (every pre-existing results file) still reads and exits 0, with the same refusal
  section saying why it cannot rank - frozen evidence stays readable and is not retroactively ranked.
- Default `--harnesses` is now `plain,omp,opencode,codex,claude` (the control is scored first). Preflight lets a
  plain-only run start on one installed arm, but still refuses a comparison that names harnesses without the
  control plus at least one of them.

## Reproduce

    python tools/harness-compare.py --selftest

Measured 2026-12-06: exit 0 after 97.8 s over the real 12-task set (5 stub harnesses plus the plain arm), final
line:

    harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
    every attempt on disk, an oversized prompt refused, --report from the file alone, a resumed file skips what it
    measured and retries a refusal, the plain arm driven through one session and its file blocks applied, a tie
    with it ranking nothing, a one-task lead ranked)

The stale-results check, run twice on the frozen files:

    python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-05.results.jsonl --out <tmp>
    python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06.results.jsonl --out <tmp>

Both exited 0 on 2026-12-06 and both reports carry `## Ranking refused` with "This run has no `plain` arm, so
there is no control number to clear..."

## Acceptance, clause by clause

| acceptance clause | proof in `--selftest` | observed |
|---|---|---|
| `--harnesses plain` drives the fixed model through one minimal session loop, named as such in the report | `PlainHarness('plain', ...)` runs over one real task through `run_matrix`; assertions on `sessions`, model requests, the results file and the report text | 1 session for the task; 2 server requests total (canary + the one session); one attempt record `harness=plain, session=1` in `results.jsonl`; report contains "one minimal session loop" and "`plain` is the control" |
| over the same tasks, its row in `results.jsonl` like any other harness | the same run's file is loaded by `load_results`/`rows_from_results`; the row is named in the report table | harness record for `plain`, attempt with `seed.py` and `seed_sha256`, `first_run`/`assisted`/`minutes`/`cost_usd` rendered by the same `cell()` as the CLIs |
| the report refuses a ranking when the best harness is not at least one task above the plain arm, naming both numbers | a synthetic results file with stub `plain` 1/1 and `stub-best` 1/1 goes through `report_from_results` | `ranking refused: The best harness, stub-best, scored 1/1 first_run against the plain arm's 1/1...` is returned as a problem; the report has `## Ranking refused` and no `## Ranking` |
| `--selftest` proves a comparison that clears the plain arm is still accepted | a second file: `plain` 0/1, `stub-best` 1/1, `stub-second` 0/1 | `ranking` is `ranked`; problems empty; report has `## Ranking`, "a lead of 1 task(s)", ordered `1. stub-best` then `2. stub-second`; plain is not ranked |
| the plain arm can actually change a file | a purpose-built HTTP server answers with one block, then with `../outside.txt` | reply block written byte-exactly to `docs/PLAIN.md`; traversal reply logs "refused a path outside the copy", writes 0 blocks, and nothing lands outside the copy |

## Limits

- No model was loaded for this row. The gates the lab requires (>=9 GiB free physical, >=8 GiB commit headroom,
  one inference workload) bound a real run, and the acceptance is the tool's behaviour; the mechanics above were
  measured against the selftest's stub server. A real `--run --harnesses plain` is the first command to run when
  the box is free.
- The stub model replies with prose, so the plain arm's own `first_run` in the selftest is 0. Its file-block path
  is therefore proven against the purpose-built reply, not against the stub model.
- Control strength: one chat completion with whole-file writes is weaker than an agent that can run commands and
  iterate. Clearing it shows the harness did something a one-shot answer did not; it does not by itself show the
  harness is better than a skilled human or a stronger model. The ceiling rule is what this row enforces: a tie
  with the control ranks nothing.
