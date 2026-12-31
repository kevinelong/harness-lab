# Evidence - the evidence behind lift claims: SkillEvaluator #1252/#1251/#1216/#1218/#1215 and the paired-lift consequence for our lab-evidence discipline (2026-12-31)

Task: `evaluator-audits-evidence-behind-lift-claims-readback`.

## Change

Read-only readback plus the consequence this lab records; no tool change outside this row's
gate (`tools/gate-evaluator-audits-evidence-behind-lift-claims-readback.py`, seeded red at base
and green with this file). It does not touch `tools/check-skills-spec.py`, `SOURCES.md`,
`docs/PLAN.json`, or `lab-evidence-discipline` (the row is `kind: none` and read-only).

Source: `HARNESS-NEWS-2026-12-31.md` section 2.5 (outside the seven-item shortlist), the
sibling readback `docs/evidence/s6-skillevaluator-audit-rules-readback.md`, and a re-read of
the upstream PRs on **2026-12-31** with `gh api repos/NVIDIA/SkillEvaluator/pulls/<n>` for
#1252, #1251, #1216, #1218, #1215, `gh api repos/NVIDIA/SkillEvaluator/releases/latest`, and
`gh api 'repos/NVIDIA/SkillEvaluator/commits?since=2026-12-30T16:15:00Z&per_page=100'`.

## Source finding - NVIDIA/SkillEvaluator: 33 commits in the window, release still v1.5.0

`NVIDIA/SkillEvaluator` is the evaluator our frontmatter-only `tools/check-skills-spec.py`
lacks (the gaps are enumerated in `docs/evidence/s6-skillevaluator-audit-rules-readback.md`).
The scan counted **33 commits** in its 2026-12-30T16:15Z -> 2026-12-31T16:15Z window; the
re-read on 2026-12-31 returned **34** for the same window start, so the count is a day-window
count and one more commit has landed since the scan's cut. The latest release is still
**v1.5.0** (`published_at 2026-12-16T03:46:58Z`), so all five PRs below are merged to `main`,
not shipped in a tag.

| PR | merged (UTC) | title (fetched 2026-12-31) |
|---|---|---|
| #1252 | 06:11Z (2026-12-31T06:11:01Z) | fix(tier3): distinguish failed skill access from confirmed activation |
| #1251 | 06:15Z (2026-12-31T06:15:16Z) | fix(cli): check evaluation arms and local agent versions before generation |
| #1216 | 03:21Z (2026-12-31T03:21:49Z) | feat(tier3): report repeated grader evidence and overlap with tuning cases |
| #1218 | 03:22Z (2026-12-31T03:22:31Z) | feat(tier3): compare recorded behavior on duplicate trace inputs |
| #1215 | 03:20Z (2026-12-31T03:21:00Z) | docs(examples): audit paired lift claims against matched evidence |

### #1252 (06:11Z) - failed skill access is not activation

A failed read of the target `SKILL.md` could make a positive trial look matched and a
baseline look contaminated. The collector now leaves failed, pending and unattributable target
accesses unknown unless another call establishes invocation; a failed attempt can still
violate a negative control. Task scores and baseline applicability remain independent. Native
`Skill` calls use the full name for activation and routing; it recognises registered plugin skill aliases (a Claude Code
`plugin:member` alias) and resolves to the member only when the workspace registered both
names. Calling a similarly named skill no longer earns full credit, and an approved alternate
keeps partial credit unless the primary also ran. The expected script must follow a matching
skill invocation or read; an unrelated skill first or a later unrelated command cannot rescue
late skill use. Copied-only traces (copied history alone) supply no evidence of correct
non-use. Security and canary checks still inspect the full trace. Nested skill results,
command order and current-trial evidence (not history) are what count.

**Rule: the exposure distinction is between failed skill access and confirmed activation.**
This is the same distinction `gstack-evals` #443/#444 measured when a helper's symlink
refusal was scored as "not exercised" - the refusal was an exposure that happened, not an
absence of the skill being exercised, and scoring it as not exercised credited the harness
with an exposure it did not avoid. A copy of a trace, a late use, a similar name, an
unregistered alias or an unattributable access is not activation.

### #1251 (06:15Z) - check evaluation arms and local agent versions before generation

The Tier 3 shortcut could start paid dataset generation and create files before rejecting
`--compare-to` combined with `--skip-with-skill`; the shortcut and `tier3 evaluate --autopilot`
also resolved the agent model but omitted it from local runtime checks, so an outdated CLI was
detected only after generation. Both paths now share evaluation-arm validation and pass the
selected models into the existing Harbor prerequisite checks; `--compare-to` with
`--skip-baseline` remains supported. **Rule: check evaluation arms and the local agent
versions before generation** - an incompatible arm combination is a rejection at the
boundary, not a paid run that discovers the mismatch afterwards.

### #1216 (03:21Z) - report repeated source identifiers and tuning-case overlap

Adds an advisory `evidence_overlap` summary to `tier3 validate-grader --check-suite --json`
and the saved report's coverage. It reports repeated source identifiers (source tuples),
exact trajectory contents and source/trajectory pairs; selected assessment cases are compared
against **all tuning cases**, including when the user filters by case ID. The counts are
separate because two sources and two recordings can each appear twice with either two repeated
pairs or none; identical files can have independent origins, and reformatted copies may escape
a byte comparison. **No gates, scores, denominators or exit codes change** ("without changing
qualification decisions"). The pilot it describes: raising the policy minimum to two expected
passes and two expected failures per required metric turned four cases into
`insufficient_evidence`; copying each case under another ID gave `ready` without adding any
new trajectories; removing the copies restored the decision. So a case-count preflight can be
satisfied by duplicated cases even when no new trajectories exist.

### #1218 (03:22Z) - compare recorded behaviour on duplicate trace inputs without exposing values

Two runs in the synthetic qualification pilot both answer `14`, one searching from the
filesystem root and the other from the calculator directory; imported together as trace
sessions they share prompt and fixtures, so only the first becomes a candidate and the
skipped record previously gave no indication the tool arguments differed. Adds a `comparison`
to each skipped duplicate in `tier3 import-traces` (dry runs and `candidates.json`): it
compares recorded outcome, final text, ordered tool calls grouped by step, result references
and result payloads with the first retained candidate, each field reporting `same`,
`different` or `unknown`, with no raw values or digests. Consistently renamed call IDs
preserve the links; swapping two result references changes them even if all text stays the
same; a later matching record leaves the earlier difference visible; export order alone
cannot establish a chain of events. **Deduplication, candidate selection and promotion are
unchanged.** **Rule: compare recorded behaviour on duplicate trace inputs without exposing
values** - report `same`/`different`/`unknown`, not the payloads.

### #1215 (03:20Z) - audit paired lift claims against matched evidence

A skill averages 60% against a 50% baseline. The synthetic example: only baseline attempt 3
matches; it scores 40% with the skill and 50% without - a ten-point loss. Holding every score
fixed and changing only the baseline attempt number:

| Baseline attempt | Difference of means | Paired delta | Matched attempts |
|---|---|---|---|
| 1 | +10 pp | +40 pp | 1 |
| 2 | +10 pp | 0 pp | 1 |
| 3 | +10 pp | -10 pp | 1 |
| 4 | +10 pp | NO SCORE | 0 |

**The only matched attempt can reverse a comparison of arm means**: the mean difference says
+10 points in all four rows while the paired delta is +40, 0, -10, or no score depending on
which baseline attempt is matched. The importer already handles these cases
(`tier3 import-metrics`); four regression tests in `tests/tier3/test_external_metrics.py`
cover means, matched counts, delta, improvement and Markdown output, and the PR reports the
tests caught four deliberate calculation errors, **including subtraction of arm means and
treating an absent match as a tie**. **Rule: audit paired lift claims against matched
evidence** - a difference of arm means is not a paired lift unless the matched attempts are
the same attempts, and an absent match is no score, not a tie.

## Caveat - evaluator-side audits, qualification decisions declared unchanged

These five PRs are the evaluator author's own audits of the evidence behind lift claims:
#1215 documents the paired audit and adds regression tests, #1216 adds an advisory overlap
summary, and #1218 adds an advisory comparison field. Their author declares the effect on
qualification decisions **unchanged**: #1216 states "No gates, scores, denominators or exit
codes change"; #1218 states deduplication, candidate selection and promotion are unchanged;
#1252 keeps task scores and baseline applicability independent and only refuses to credit
non-activation. So reading them back does not mean a previous SkillEvaluator decision was
wrong or would flip - the audits surface evidence (overlap, duplicate inputs, unmatched
means, unconfirmed activation) that a person must read. The only claim tested by the
regression tests is that the arithmetic and activation bookkeeping report correctly.

## Consequence for our lab-evidence-discipline skill and harness-compare reports

Read-only: the skill and `tools/harness-compare.py` are unchanged in this row; this is the
rule the lab carries from it.

- **`lab-evidence-discipline` Rule 1 (n, outcome vector, rate) is not enough without the
  matched set.** Reporting `8/9` against `4/9` is a comparison of arm means. SkillEvaluator
  #1215 shows that if only one attempt is matched, the paired delta can reverse the mean
  difference (+10 pp of means, -10 pp paired, or no score). A comparison must state the
  **matched attempts** - how many tasks both arms actually ran with the same configuration -
  and quote the paired delta alongside the arm means, or say there is no matched pair. An
  absent match is no score, never a tie.
- **Rule 2 (pin versions) gains a preflight timing:** check the evaluation arms and the
  local agent/harness versions **before generation** (#1251), not after the run. A mismatched
  arm combination or an outdated harness binary should be refused at the boundary; our
  harness-compare runs already record model/build/server/port - the same rule means the arm
  compatibility check happens before any session starts.
- **Rule 4 (separate a harness failure from a model failure) gains "failed access is not
  activation"** (#1252): a skill or tool that could not be read, a late or copied-only use,
  a similar name or an unregistered alias is **unknown**, not evidence the harness did not
  exercise it. On the gstack-evals #443/#444 pattern, a helper refusal scored as "not
  exercised" credits an exposure that happened. Never score a failed skill access as a clean
  non-use.
- **Rule 6 (rank evidence by how circular it is) gains the duplicate/overlap audit**
  (#1216/#1218): report repeated source identifiers and compare selected assessment cases
  against all tuning cases without changing qualification decisions, and compare recorded
  behaviour on duplicate trace inputs `same`/`different`/`unknown` without exposing values.
  Our `tasks/` set is frozen and unique; a harness-compare run over duplicate task IDs or
  repeated traces should say so before a rate is quoted.
- **For harness-compare reports specifically:** the report's `first_run`/`assisted` table is
  a difference of proportions over the same 9 seeded tasks, and its "ranking refused when the
  difference interval includes zero" rule is the right guard, but it does not by itself
  check that the arms' attempts are matched one-to-one. Before any lead is claimed, list the
  matched task attempts and the paired delta, verify the task IDs are unique and no trace
  inputs repeat, and confirm the arm/harness versions were checked before generation. The
  per-task table in the report is the matched evidence; the aggregate means are not.

## What was measured

- Base, before this evidence file existed:
  `python tools/gate-evaluator-audits-evidence-behind-lift-claims-readback.py` exit **1**
  (`gate: FAIL - docs/evidence/evaluator-audits-evidence-behind-lift-claims-readback.md is
  missing`).
- Primary sources re-read 2026-12-31 without modifying the repo: `gh api
  repos/NVIDIA/SkillEvaluator/pulls/{1252,1251,1216,1218,1215}` (titles merged and timestamps
  above); `gh api .../releases/latest` -> `v1.5.0` (2026-12-16T03:46:58Z); `gh api
  '.../commits?since=2026-12-30T16:15:00Z&per_page=100'` -> **34** (the scan recorded 33 in its
  day window).
- After writing this file: `python
  tools/gate-evaluator-audits-evidence-behind-lift-claims-readback.py` exit **0**, and
  `python tools/check-docs.py --root .` exit **0** (with `tools/notes-index.ps1` regenerated).
- `tools/check-skills-spec.py` and `lab-evidence-discipline` were not modified
  (read-only row); the consequence above is recorded, not applied.

## Not done, and why

- No change to `lab-evidence-discipline` or `tools/harness-compare.py` and no live
  SkillEvaluator run: read-only `kind: none` row; the rule is recorded here for the skill and
  the compare reports, and a port or a paired-delta field is a separate row.
- The upstream repo was not cloned; verification is via the GitHub API and the scan record.

## What is now fragile

- The five PRs are on SkillEvaluator `main` after v1.5.0; a future release may rename
  `evidence_overlap`, `comparison` or the `unknown` activation state. Re-read the PRs or
  release notes before relying on field names.
- The commit count (33 scan vs 34 re-read) is a day-window artifact, not a property of the
  finding.
- The paired-lift rule depends on the matched set; if our harness-compare attempts are not
  recorded per task, the matched count can only be inferred and should be labelled as such.
