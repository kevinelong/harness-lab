# harness-compare prints the paired disagreement count beside the lead (2027-01-01)

Row `harness-compare-prints-paired-disagreements`. Branch `plan/harness-compare-prints-paired-disagreements`. No
model was loaded and no inference ran; every measurement below is a stub fixture, a gate run or check-docs.

## Base measurement (before this change)

Measured 2027-01-01 at the branch base (`e391dfaf`) with `python tools/gate-harness-compare-disagreements.py`
(exit 1, 12 failed, 1 passed):

```
FAIL  tie 5/5: disagreements is 0 (got None)
FAIL  tie 5/5: harness-only 0, plain-only 0 (got None / None)
FAIL  5/5 against 0/5: disagreements is 5 (got None)
FAIL  5/5 against 0/5: harness-only 5, plain-only 0 (got None / None)
FAIL  split pair: harness-only 4, plain-only 2, disagreements 6 (got None / None / None)
FAIL  ranked report: the lead line carries `paired disagreements: 12 (harness-only 12, plain-only 0)`
      (line ends 'ask(s) - a lead of 12 task(s), 95% CI for the difference 0.471 to 1.000. The plain arm is the
      control and is not ranked.')
FAIL  refused report: the lead line carries `paired disagreements: 5 (harness-only 5, plain-only 0)`
      (line ends 'ence -0.044 to 1.000; the interval includes zero, so they are not separated and these results
      do not rank the harnesses.')
FAIL  tie report: the pair bullet carries `paired disagreements: 0 (harness-only 0, plain-only 0)`
FAIL  tools/harness-compare.py --selftest-disagreements exits 0 (exit 2: unrecognized arguments:
      --selftest-disagreements)
FAIL  --selftest-disagreements output states 'fixture tie-5-5: disagreements=0 (harness-only 0, plain-only 0)'
FAIL  --selftest-disagreements output states 'fixture lead-5-5: disagreements=5 (harness-only 5, plain-only 0)'
FAIL  docs/evidence/harness-compare-prints-paired-disagreements.md is missing
PASS  python tools/check-docs.py --root . exits 0
gate: FAILED - 12 check(s) failed
```

At base `tools/harness-compare.py`:

- `comparison_pair` (then `:3050`) returned `harness, row, common, tasks, first_run, assisted, plain_first_run,
  plain_assisted, lead, lead_low, lead_high, separated, minutes, too_few, reason` - no per-pair disagreement
  count;
- `ranking_lines` (then `:3143`) stated the lead and the 95% CI only;
- `--selftest-disagreements` exited 2 (unrecognized argument).

Market context (HARNESS-NEWS-2027-01-01 ranked shortlist 4, arXiv 2612.50984, submitted 2026-12-31T17:42Z): 74
non-tied SWE-bench Verified pairs, 160 tasks against the 287 the same power needs from totals alone - one
disagreement count per planned pair. A lead of 5 over 10 common tasks from five harness-only wins is not the same
evidence as one from ten wins cancelled by five plain-only losses, and totals alone hide the difference.

## What changed

- `tools/harness-compare.py`:
  - `comparison_pair` adds `disagreements`, `disagree_harness_only` and `disagree_plain_only` over the common
    scored tasks where exactly one arm scored `first_run` (`harness-only` = contender passed, plain did not;
    `plain-only` = the opposite; `disagreements` = their sum). `harness`/`plain` first_run scoring is unchanged.
  - `disagreement_cell(pair)` formats `paired disagreements: N (harness-only X, plain-only Y)`.
  - `ranking()` refusal reason now carries the clause on the line that states `a lead of N task(s)`, the
    unseparated/behind pair bullets carry it (the tie bullet among them), and `ranking_lines`'s ranked header
    line carries it beside the lead. Every previous wording ('not separated', 'a lead of .. task(s)', '95% CI
    for the difference', the per-pair names and counts) is preserved as a substring, so the existing --selftest
    ranking assertions still hold.
  - `selftest_disagreements(root)` plus the `--selftest-disagreements` flag: two offline stub fixtures over five
    common tasks (no model, no server, no inference), printing one line per fixture:
    `fixture tie-5-5: disagreements=0 (harness-only 0, plain-only 0)` and
    `fixture lead-5-5: disagreements=5 (harness-only 5, plain-only 0)`. It also asserts the clause rides the
    line stating the lead, the tie bullet carries it, and a 12/12 against 0/12 fixture proves the ranked
    section's lead line carries it; the tree is byte-identical afterwards.
  - Module docstring adds item 11 (paired disagreements) and the `--selftest-disagreements` mode entry.
- `tools/gate-harness-compare-disagreements.py`: pre-written by the claim; read and run here, unchanged.
- `docs/evidence/harness-compare-prints-paired-disagreements.md`: this file.

## Checks run

- `python tools/harness-compare.py --selftest-disagreements` -> exit 0:

```
fixture tie-5-5: disagreements=0 (harness-only 0, plain-only 0)
fixture lead-5-5: disagreements=5 (harness-only 5, plain-only 0)
harness-compare: selftest-disagreements ok - tie 5/5 reads 0 disagreements and a 5/5 lead reads 5 harness-only, with the count printed on the line that states the lead
```

- `python tools/gate-harness-compare-disagreements.py` after the code change but before this evidence file
  existed: exit 1, one check failing (`docs/evidence/harness-compare-prints-paired-disagreements.md is missing`),
  all 12 other checks PASS.
- `python tools/gate-harness-compare-disagreements.py` after this file was written: recorded below.
- `python tools/check-docs.py --root .` -> recorded below.
- Regression checks on sibling gates after the change: `tools/gate-harness-compare-controls-and-per-type-cells.py`
  and `tools/gate-harness-compare-records-steps.py` both exit 0.

## Final gate result

Recorded after this document exists:

- `python tools/gate-harness-compare-disagreements.py` -> exit 0 (`gate: OK - the report states the paired
  disagreement count beside the lead`).
- `python tools/check-docs.py --root .` -> exit 0 (`check-docs: ok`).

## Scope and limits

- The disagreement count is over the tasks both arms scored (`common`), matching the lead's denominator; a task
  either arm refused or never ran cannot disagree. `assisted`-only passes are not counted as `first_run`
  disagreements, matching the lead's `first_run` basis.
- No real harness run was performed; the fixtures are stub verdict maps and the count is pure arithmetic over
  the same rows the report ranks.
