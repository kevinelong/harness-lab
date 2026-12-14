# A manager-arbitrated score is accepted by a stated rule or refused

Row `the-ensemble-correction-is-a-rule`, 2026-12-04. Branch `plan/the-ensemble-correction-is-a-rule`.
Source: transcript `a-h8IioS_pE` via `docs/MARKET-SWEEP-2026-12-04.md` (2026-12-04).

## What changed

`tools/check-task-set.py` (new) - one gate over two things nothing else checked.

1. **Default mode validates the task set** (`docs/rows/*.json`): `id` matches the filename and is unique; the fields
   the driver reads exist; `status` is one of `pending`, `active`, `done`, `blocked`; `files` is a non-empty list of
   repo-relative paths that neither absolute nor climb out of the tree; `position`/`budget`/`size`/`origin`/`kind`
   carry the right type. Whether an acceptance line is a *good* gate is a prose judgement and is not attempted.
2. **`--score-rule` applies the scoring rule for manager-arbitrated runs** and prints it:

   > an ensemble whose answers are settled by a manager model is scored on the answers the manager settles, by the
   > same grader and under the same protocol id as a single model, with every side of the comparison declaring
   > `score_kind` `final`; the ensemble's self-aggregated accuracy (its members' votes, or its own reported number)
   > is not a score and is never compared

A score-comparison record is JSON; the accepted form and every refusal are in the tool's docstring. Refused: a
manager-arbitrated run compared with no `protocol`; a manager run whose `score_kind` is not `final`; a run with no
`manager` flag; a run stating a different `protocol` from the record; fewer than two runs; a non-numeric score.

Why a rule rather than a fix to a number: under the transcript's own account the five-model ensemble reports
**92.4 %** against **90.4 %**, and under the official protocol the manager-arbitrated ensemble scores **84.4**
against **87.4**. The swing is the scoring rule, not the models - a comparison that drops the rule reports the
ensemble winning a comparison it lost. Until now nothing in this repository refused such a comparison.

Non-vacuity is inside the run, as `tools/check-claims.py` does it: `--score-rule` seeds the published comparison
(no protocol, ensemble `score_kind: self-reported`, 92.4 vs 90.4) and the same runs scored under the rule
(84.4 vs 87.4), and exits 0 only if the second is accepted *and* the first is refused. A checker that has never
been shown a violation is green over nothing (README rule 7).

## Evidence

Acceptance, run in this worktree after the last edit:

```
$ python tools/check-task-set.py --score-rule
check-task-set: rule manager-arbitrated/v1 for manager-arbitrated runs: an ensemble whose answers are settled by a manager model is scored on the answers the manager settles, by the same grader and under the same protocol id as a single model, with every side of the comparison declaring score_kind 'final'; the ensemble's self-aggregated accuracy (its members' votes, or its own reported number) is not a score and is never compared
check-task-set: refused the built-in fixture (2 reason(s)), e.g. <fixture:refused>: run[0] 'five-27b': score_kind 'self-reported' is not "final" - a manager-arbitrated ensemble is scored on the answers the manager settles, never its own aggregate
check-task-set: score rule ok
rc=0

$ python tools/check-task-set.py
check-task-set: 10 row(s) under ...\docs\rows
check-task-set: ok
rc=0

$ python tools/check-docs.py --root .
check-docs: 109 markdown file(s) under ...
check-docs: ok
rc=0
```

The CLI refuses a real fixture file, exits 1, and names each reason (temp dir, `bad.json` = the published
comparison):

```
$ python tools/check-task-set.py --score-rule --scores "$T/bad.json"
  FAIL bad.json: run[0] 'five-27b': score_kind 'self-reported' is not "final" - a manager-arbitrated ensemble is scored on the answers the manager settles, never its own aggregate
  FAIL bad.json: a manager-arbitrated run is compared with no protocol - refused: a manager score is accepted only under a stated rule (manager-arbitrated/v1)
rc=1

$ python tools/check-task-set.py --score-rule --scores "$T/good.json"
check-task-set: score rule ok
rc=0
```

Other paths, each run the same way:

| input | result |
|---|---|
| good record (protocol + `manager: true` + `final`, 84.4 vs 87.4) | `rc=0` |
| bad record (no protocol, ensemble `self-reported`, 92.4 vs 90.4) | `rc=1`, two reasons |
| record with the ensemble's `manager` flag missing | `rc=1`, `no "manager" flag` |
| a directory of all three `*.json` | `rc=1`, naming the two bad files by name |
| default mode, seeded row with mismatched id, empty title/acceptance, `status: in-progress`, absolute `files` entry, `../` entry | `rc=1`, six reasons, one per defect |
| default mode, seeded valid row | `rc=0` |
| default mode, a root with no `docs/rows` | `rc=1`, `docs/rows: missing` |

## 2026-12-13: the rule is now enforced on every side it names

The row was dispatched as `pending` while commit `911fcf6` (2026-12-04) already carried the tool and this evidence to
the trunk. This turn re-ran the acceptance, then probed the rule instead of rebuilding it, and found one place where
the printed rule and the code disagreed:

> ... with every side of the comparison declaring `score_kind` `final` ...

`check_record` checked `score_kind` only on the run whose `manager` flag was true. A record that applied the rule to
the ensemble and left the single model's own reported number was **accepted** - the same half-applied comparison the
rule exists to refuse, one side over:

```
$ python tools/check-task-set.py --score-rule --scores mixed.json      # master's tool
check-task-set: score rule ok
rc=0
```

The fix requires `score_kind: "final"` on every run of a manager-arbitrated record, and adds the half-applied record
as a second built-in fixture that `--score-rule` must refuse before judging anything (non-vacuity, README rule 7), so
the enforcement cannot regress to one side again without the CLI going red.

Acceptance and edges, run in this worktree after the last edit:

| command | result |
|---|---|
| `python -m py_compile tools/check-task-set.py` | ok |
| `python tools/check-task-set.py --score-rule` | `rc=0`; prints `manager-arbitrated/v1` and the rule; refuses the dropped-rule fixture (2 reasons) and the half-applied fixture (1) |
| `python tools/check-docs.py --root .` | `rc=0`, 169 markdown files |
| `--scores` the acceptance's fixture: manager ensemble `self-reported` 92.4 vs single 90.4, no protocol | `rc=1`, two reasons (score_kind, no protocol) |
| `--scores` the half-applied record (`protocol`, ensemble `final` 84.4, single `self-reported` 90.4) | `rc=1`, `run[1] 'fable-5': score_kind 'self-reported' is not "final"` |
| `--scores` the corrected record (both sides `final`, 84.4 vs 87.4) | `rc=0` |
| `--scores` a list of two records, one half-applied | `rc=1`, names it |
| `--scores` an empty directory / a missing file | `rc=1` each |
| `--scores` two single models with no manager run, `self-reported` | `rc=0` - the rule is scoped to manager-arbitrated runs by its own wording, and this turn did not widen it |

Boundary kept on purpose: an ensemble declaring `manager: false` is not policed by this rule. It is a different
question (is a fixed aggregation such as majority vote a protocol or a self-report?) and answering it here would
change a row that was not asked for.

Two failures seen and **not** caused by this change: `python tools/check-task-set.py` in default mode exits 1 on
trunk (44 rows; 11 other rows are missing `status`, some have `budget`/`position` null). Master's own copy of the
tool, run against this tree, exits 1 the same way; those rows belong to other declarations. The acceptance for this
row names `--score-rule` and `check-docs`, and both exit 0.

## Limitation

Nothing calls `--score-rule` yet, and there is no score store in this repository to run it over: the rule is
enforced when a comparison is handed to the tool (`--scores`), not when a run is recorded. The rule itself is now
stated and machine-checkable, which is what this row asked; wiring it into the round runner belongs with the
first run that produces a score, so the store and the call are designed together rather than guessed here.
