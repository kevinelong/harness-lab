# Evidence: market sweep 2026-12-06

Row `market-sweep-2026-12-06`. What was read, what was checked against this tree, and the commands with their
output. Nothing below is a run of third-party code, a model call or a benchmark: this row is research and filing.

## 1. Sources, fetched 2026-12-06

Each page was fetched directly by the reader (GitHub API for issues, the release page for OpenCode), not paraphrased
from `SOURCES.md`. The version and date below are fields in the fetched page, not inferred.

| source | fetched as | created | version field in the page | claim used |
|---|---|---|---|---|
| https://github.com/garrytan/g-harness-evals/issues/23 | issue 23, `github-issue` | 2026-12-05T03:06:21Z | plugin `0.0.136`, `gstack_version 1.108.0.0` | 25 of 48 "clean" control PRs held real bugs, leaving 23 of the 40 the false-alarm limits need; all three verdicts INCONCLUSIVE; "a control corpus verified by execution before it is used as a control" |
| https://github.com/garrytan/g-harness-evals/issues/21 | issue 21, `github-issue` | 2026-12-04T09:13:54Z | plugin `0.0.136`, `gstack_version 1.107.0.0` | 104 of 150 week-runs cut; 41 of 150 finished all 12 tickets; 581 of 1,760 tickets incomplete; 79 early lease stops with $3.16 to $25.66 unspent |
| https://github.com/garrytan/gstack-evals/issues/528 | issue 528, `github-issue` | 2026-12-04T06:23:39Z | `gstack_version 1.107.0.0` | plain Opus 5.5: E_behavior 0.875, local invariants 0.969, fault kills 0.906 - all three `<0.75` headroom gates failed; gstack-dtu 0.677 at 1.18x cost; shelved before funding a counted corpus |
| https://github.com/garrytan/gstack-evals/issues/475 | issue 475, `github-issue` | 2026-11-29T23:11:25Z | `gstack_version 1.105.1.0` | a resume reopened an already-opened trial, the driver refused as designed and halted both runs; Sol 421 of 1,000 planned (review note: 849 runnable); particle-1 394 of 1,245 |
| https://github.com/anomalyco/opencode/releases/tag/v2.4.5 | release page, `reader` | released 2026-12-04 23:55 | v2.4.5, commit `891bb1ba27226896e237752663fa4d9e5067ed1d` | "Queued prompts stay queued when a restart resumes a turn" (#67880); "a worktree whose start command fails is rolled back" (#68108); "a session whose creation failed is cleaned up" (#68093) |

## 2. Our surface, checked by file and line

All line numbers read from this branch on 2026-12-06.

| claim | where | check |
|---|---|---|
| the fleet's stop line names only the exit code, and never re-reads the ledger | `tools/rounds.ps1:25` (promise), `:543-561` (run loop and `round finished, exit N`), `:567` (summary) | the promise at `:25` says exit 0 only when the ledger shows no pending row left; the loop reads `$LASTEXITCODE` and appends `logs/rounds.log`, no ledger read after the round |
| a comparison's report refuses to count a refused cell as a pass, and names it | `tools/harness-compare.py:350` (`refusal_from_output`), `:1297-1305` (records `refused: prompt N > ctx M`, then `break` to the next task), `:1463` (`report_complete`) | `docs/HARNESS-COMPARE-2026-12-05b.md` shows the output: `opencode 7/12, 5 refused` and per-task `refused: prompt 33414 > ctx 32768`, `failed (no attempt)` |
| a second `--run` truncates the results file | `tools/harness-compare.py:1004` | `self.fh = open(self.path, 'w', ...)` in `Results.__init__`; no `--resume`, no dedupe key |
| the comparison has no no-harness arm | `tools/harness-compare.py:927` | `HARNESS_CLASSES = {'omp': ..., 'opencode': ..., 'codex': ..., 'claude': ...}` |
| a task that passes on a clean tree is refused as a validator, and each seed is run | `tools/check-task-set.py:57-65` (rule), `:93` (`MIN_SEEDED = 3`), `:329-389` (`seed_selftest`), `tasks/tasks-gate-missing-seed/task.json` | the docstring records the 2026-12-05 measurement: the first 12 tasks were validators |
| the reclaim of an empty plan worktree, and the failed-round/declared-files rule | `tools/rounds.ps1` reclaim block (lines 44-157), rows `the-loop-reclaims-an-empty-plan-worktree` and `a-failed-round-does-not-delete-declared-files` | both rows exist and are pending, so the worktree half of the OpenCode candidate is declared, not done |

## 3. Commands and output

Before the three rows were filed:

```
$ python tools/check-task-set.py --root .
check-task-set: 21 row(s) under ...\docs\rows
check-task-set: 12 task(s) under ...\tasks
check-task-set: ok
exit=0
```

After the three rows were filed:

```
$ python tools/check-task-set.py --root .
check-task-set: 24 row(s) under ...\docs\rows
check-task-set: 12 task(s) under ...\tasks
check-task-set: ok
exit=0
```

The acceptance's second half - 3-5 rows carrying `origin: market` with the source in the note:

```
$ python -c "import json,glob; ..."
a-resumed-comparison-skips-a-cell-it-measured | pending | link: yes
a-stopped-round-names-the-work-it-left | pending | link: yes
the-comparison-carries-a-plain-arm | pending | link: yes
the-ensemble-correction-is-a-rule | pending | link: NO
the-loop-transformer-costs-latency | pending | link: NO
the-resident-size-is-read-from-the-loader | pending | link: NO
token-saving-fine-tunes-report-two-numbers | pending | link: NO
```

The four `link: NO` rows are the 2026-12-04 transcription sweep's, whose notes cite a video id rather than a URL;
they are not this row's and were left unchanged. The three new rows are the ones above them, each with a
`https://github.com/...` link in `note`.

The acceptance's first half - the sweep file exists, names candidate, product, version, date and link, and gives each
one a verdict - has no command in the row, so its check is the reading above. The two new documents still go through
the repository's docs gate, which is the cheapest check that catches a broken table, a non-UTF8 byte or an empty
heading in a file this row added:

```
$ python tools/check-docs.py --root .
check-docs: 155 markdown file(s) under ...\harness-lab-work\market-sweep-2026-12-06
check-docs: ok
exit=0
```

## 4. What is not evidence here

- The third-party numbers (0.875, 421 of 849, 41 of 150, $3.16 to $25.66) are their published reports. We did not
  reproduce them and the sweep says so.
- No inference, no model load, no GPU, no test suite: the row's work is reading and filing, and the only executable
  check it owes is the task-set gate, which is green.

## 5. Rows filed

- `docs/rows/a-stopped-round-names-the-work-it-left.json`
- `docs/rows/a-resumed-comparison-skips-a-cell-it-measured.json`
- `docs/rows/the-comparison-carries-a-plain-arm.json`

Sweep: `docs/market/2026-12-06.md`.

## 6. Second pass, 2026-12-14

The row was reopened (queue state: pending after the 2026-12-06 merge), so the sweep was re-run today against
the current tree. Five primary pages were fetched from the GitHub API on 2026-12-14; every version is the
repository's latest published release fetched today, and the PR merge date is the page's own `merged_at`.

| source | fetched as | created | merged/released | version field | claim used |
|---|---|---|---|---|---|
| https://github.com/amd/gaia/pull/10014 | GitHub API pull | 2026-12-06T23:06:19Z | merged 2026-12-13T11:54:11Z (`f1c64883f546`) | repo latest release v0.28.0 (2026-12-10) | agent under test ran inside the checkout holding answers; now staged outside with a stop if staging would expose an answer; pre-fix baselines disclosed |
| https://github.com/kunchenguid/no-mistakes/pull/1861 | GitHub API pull | 2026-11-29T16:32:14Z | merged 2026-12-13T22:30:54Z (`355181372f24`) | repo latest release v1.106.1 (2026-10-31) | `rerun_resume` behind a same-SHA fence on head, base, config and evidence digest; mismatch falls back to step 1 and names the failed proof |
| https://github.com/EveryInc/compound-engineering-plugin/pull/2160 | GitHub API pull | 2026-12-12T00:37:47Z | merged 2026-12-13T08:31:21Z (`391045f7f733`) | repo latest release compound-engineering-v3.40.0 (2026-11-30) | compare arms only within one batch; resuming an output directory holding an earlier batch breaks it |
| https://github.com/vercel-labs/skills/releases/tag/v1.11.0 | GitHub API release | - | published 2026-12-14T05:32:03Z | v1.11.0 | release notes: `fix(update): exit 1 when a global source cannot be fetched (#3047)`; PR #3047 merged 2026-12-14T05:20:15Z (`a6ddbabd9bda`) |
| https://github.com/garrytan/gstack-evals/pull/570 | GitHub API pull | - | merged 2026-12-12T23:58:29Z (`c6c7975ac804`) | repo latest release weekly-2026-w50 (2026-12-12) | unmeasured safety after-runs no longer PASS; missing session log is null, not zero spend |

### Our surface, checked today (2026-12-14)

| claim | where | check |
|---|---|---|
| each arm's copy carries all 12 reference patches, and the plain arm's listing names them | `tools/harness-compare.py:87-88` (`SKIP_DIRS` without `tasks/`), `:142-145` (`copy_tree`), `:1798` (`copy_tree(root, copy)`), `:1041`/`:1059` (plain `LIST_LIMIT = 400`) | walked the tree with the script's own skip list: **348 files carried, 36 under `tasks/` including 12 `fix.py`, first `tasks/` path at sorted index 257** of 400 - inside the listed head |
| a resumed comparison skips on `(harness, task, seed)` and ignores the recorded `seed_sha256` and the task definition | `:1811`/`:1833`/`:1839` record `seed_sha256`; `:1789` computes it; `:1785` skips via `:1497-1509` `completed_pairs`; `:1513-1538` `resume_state` checks schema/model/ctx/tariff only | read today; no comparison of `seed_sha256` or of `acceptance`/`targets`/`statement` anywhere in `resume_state` |
| a resumed comparison pools attempts across harness versions | `:1770` writes per-harness `version`; `:1609-1611`/`:1620` last record wins as the row's version; `:1513-1538` does not compare version | read today; report has no batch/version column |
| a failed caption fetch is recorded as harvested and exits 0 | `tools/watch-later-harvest/harvest.py:200-213` (`fetch` returns None for yt failure and for no captions), `:298-300` prints `no captions`, `:321-322` writes the manifest unconditionally | read today; comments path at `:306-315` distinguishes unavailable from cached, transcript path does not |
| a missing token count is unavailable, not zero | `tools/harness-compare.py:1667-1672` (`cost_usd = None`), `:2014-2022` (`unavailable (no token counters)`), `:2314-2316` (`report_complete` refuses), selftest `:3002-3010` | read today; selftest builds `tokens_in=None, cost_usd=None` and asserts both refusal and the named line |

### Commands and output

```
$ python tools/check-task-set.py --root .
check-task-set: 54 row(s) under ...\market-sweep-2026-12-06\docs\rows
check-task-set: 12 task(s) under ...\market-sweep-2026-12-06\tasks
check-task-set: ok
exit=0
```

The acceptance's second half - the four new rows carry `origin: market` with a source link in `note`:

```
a-harvest-that-cannot-fetch-keeps-the-video-for-retry | pending | link: True
a-resumed-comparison-checks-the-task-it-measured | pending | link: True
a-resumed-comparison-refuses-a-second-batch | pending | link: True
the-comparison-copy-holds-no-reference-fix | pending | link: True
```

New in this pass:

- `docs/market/2026-12-14.md`
- `docs/rows/a-harvest-that-cannot-fetch-keeps-the-video-for-retry.json`
- `docs/rows/the-comparison-copy-holds-no-reference-fix.json`
- `docs/rows/a-resumed-comparison-checks-the-task-it-measured.json`
- `docs/rows/a-resumed-comparison-refuses-a-second-batch.json`

Not evidence here: the third-party numbers and rules are their published PR/release text; no third-party code, no
model, no benchmark ran.
