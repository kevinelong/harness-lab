# A ranking is computed on the tasks both arms scored, and says how many that is

Task `a-ranking-compares-the-tasks-both-arms-scored`. Measured 2026-12-14. The failure this fixes is named in the
row: `docs/HARNESS-COMPARE-2026-12-06f.md` ranked `omp` at 12/12, `codex` at 7/9 and `opencode` at 6/12 against a
`plain` arm at 7/12 - three different denominators, with codex's three refused cells silently shrinking its set.
g-harness-evals states the rule (`counted over the tasks both scored`): a pair is compared only where both arms ran.

## What changed, in `tools/harness-compare.py`

1. **`scored_tasks(row)`** reads a row's per-task verdicts and keeps only cells the arm attempted and scored: a
   `refused: ...` verdict and a never-run cell are excluded, while `first_run`, `assisted`, `failed` and
   `failed (no attempt)` stay because the arm did run and was scored.
2. **`comparison_pair(plain, row, total_tasks)`** intersects the contender's scored set with the plain arm's and
   scores both arms on that common set only: `first_run`, `assisted`, the plain arm's numbers there, the lead, and
   `common` (the count). A pair with `common * 2 < total_tasks` (fewer than half the set) is marked
   `too few common tasks (N of T, fewer than half the set)`.
3. **`ranking()`** drops those too-few pairs before choosing the best contender or the gate. Pairs with enough
   common tasks still pass the existing `RANK_MARGIN` gate: the best pair's `first_run` on the common set must
   clear the plain arm's `first_run` on that same set by at least 1. The ranked list is ordered on the common-set
   numbers, all remaining eligible contenders stay listed as before, and `dropped` carries the pairs rejected for
   too few common tasks. If no pair has enough common tasks the decision is refused with the phrase
   `too few common tasks (N of T, ...)` in the reason.
4. **`ranking_lines()`** prints the count beside every pair (`over 9 common task(s)`) and the lead over the plain
   arm's common-set rate; a dropped pair is listed under `Not ranked:` with `too few common tasks`. A refused
   ranking prints the same phrase in the refusal line.
5. **The per-task table** renders a refused or never-attempted cell as `not scored` instead of showing the refusal
   text or `not run`. The refusal still appears in `## Refused, and why`, with its prompt/context detail. The
   per-harness summary table keeps its `attempted` denominator (`first_run 7/9` with `9/12, 3 refused` in the
   attempted column), which is the arm's own scored count and never includes refusals or unrun cells.
6. `_score_text()` is removed; it existed only to print the old per-arm denominator in the ranking.
7. **`--selftest`** gains two results-file fixtures over the real 12 tasks:
   - `plain` at 7/12 (2 first-run passes outside the common set, 5 inside it) against `stub-nine` at 7/9 sharing
     9 scored tasks, plus `stub-small` scored on only 5 tasks of 12 (one further cell refused, the rest never
     attempted). Asserts `stub-nine` is ranked with `common == 9`, `first_run == 7`, `plain_first_run == 5`, the
     `stub-small` pair is dropped with `too few common tasks`, the report says `first_run 7/9 over 9 common
     task(s)`, and the per-task table shows `not scored` for both the refused cell and a never-attempted cell.
   - `plain` against `stub-small` alone: no pair ranked, the refusal says `too few common tasks (5 of 12, fewer
     than half the set)`, the report prints `## Ranking refused` and not `## Ranking`, and `--report` reports the
     refused ranking in its problems list.

## Evidence

### The tool's own selftest

```
$ python tools/harness-compare.py --selftest
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
every attempt on disk, an oversized prompt refused, a smaller configured context named on its row and beside the
refusals while the served size is not, --report from the file alone, a resumed file skips what it measured and
retries a refusal, ...)
EXIT:0
```

Took 174.9 s. The first run failed one new fixture assertion (`any('stub-small' in row['per_task'] ...)` checked
the wrong dict); the production code was unchanged and the corrected assertion passed on the rerun.

### `--report` on the real 2026-12-06f results file

```
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06f.results.jsonl --out C:/tmp/report-06f-new.md
harness-compare: wrote C:\tmp\report-06f-new.md
EXIT:0
```

The ranking section now prints the common count beside each pair and uses the common denominator:

```
## Ranking

`omp` scores 12/12 first_run against the plain arm's 7/12 over 12 common task(s) - a lead of 5 task(s), the
margin this report requires. The plain arm is the control and is not ranked.

1. `omp` - first_run 12/12 over 12 common task(s), assisted 12/12, 24.57 min, $0.0000
2. `codex` - first_run 7/9 over 9 common task(s), assisted 8/9, 41.56 min, $0.0000
3. `opencode` - first_run 6/12 over 12 common task(s), assisted 7/12, 36.96 min, $0.0000
```

On codex's 9 common tasks the plain arm is 5/9 (two of plain's 7 first-run passes were on tasks codex refused),
so codex's lead on the common set is 2, and the report no longer compares 7/9 against 7/12 as if they shared a
denominator. The per-task table marks codex's three refused cells as `not scored`:

```
| claims-gate-undated-claim | failed | first_run | not scored | first_run |
| rows-gate-absolute-path | first_run | first_run | not scored | failed |
| rows-gate-bad-status | first_run | first_run | not scored | failed (no attempt) |
```

### `--report` on a 5-of-12 fixture through the CLI

A throwaway fixture in `C:/tmp` (12 tasks, plain scored on all 12, `stub-small` scored on 5) regenerated through
the CLI:

```
$ python tools/harness-compare.py --report C:/tmp/too-few.jsonl --out C:/tmp/too-few.md
harness-compare: wrote C:\tmp\too-few.md
  incomplete ranking refused: No harness shares enough scored tasks with the plain arm to rank: `stub-small` -
  too few common tasks (5 of 12, fewer than half the set)
EXIT:1

## Ranking refused

**No ranking is presented.** No harness shares enough scored tasks with the plain arm to rank: `stub-small` -
too few common tasks (5 of 12, fewer than half the set).
```

### Edge cases covered

- Common tasks exactly half the set are eligible (`common * 2 < total_tasks` drops only fewer-than-half); the
  selftest fixture uses 5 of 12 as the dropped case and 9 of 12 as the ranked case.
- A pair that clears the margin on its common set still lists other eligible contenders ordered on their own
  common-set scores (existing clear/tie fixtures and the 06f report); a pair with too few common tasks is dropped
  while the remaining pairs are still ranked.
- Refused cells and never-attempted cells both render `not scored` in the per-task table; refused detail remains
  in `## Refused, and why`.
- No model was loaded; every measurement above is the stub server or a results file.

## What this does not prove

- No real harness run was repeated; 06f is the historical results file regenerated through the new
  `--report` code, which is the function `--report` calls.
- The 5-of-12 fixture was built in a throwaway directory outside the repository and is not committed.
- Existing historical reports under `docs/HARNESS-COMPARE-*.md` are frozen artifacts and were not rewritten;
  only newly generated reports (and `--report` runs) use the common-task ranking and `not scored` cells.
