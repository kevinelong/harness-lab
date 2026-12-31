# Evidence - NVIDIA/SkillEvaluator audit-rule readback: failed skill access is not activation, and lift claims need tuning-case overlap, duplicate-trace and matched-attempt audits (2026-12-31)

Task: `s6-skillevaluator-audit-rules-readback`.

## Change

Read-only readback plus the rule set we adopt; no tool change outside this row's gate.
`docs/PLAN.json` row `s6-skillevaluator-audit-rules-readback` (seeded files
`tools/gate-skillevaluator-readback.py` and this file). The row's seeded gate is proved red
before this file and green after it. The finding is read back against the upstream PRs on
`NVIDIA/SkillEvaluator` (fetched **2026-12-31** with `gh api
repos/NVIDIA/SkillEvaluator/pulls/<n>` for #1252, #1215, #1216, #1218, #1251; latest release
`gh api repos/NVIDIA/SkillEvaluator/releases/latest`) and against the scan record
(`HARNESS-NEWS-2026-12-31.md` section 2.5, section 4 table and shortlist item 6, and
`SOURCES.md` rows for `NVIDIA/SkillEvaluator`). It states what our frontmatter-only
`tools/check-skills-spec.py` lacks.

## Source finding - NVIDIA/SkillEvaluator, release still v1.5.0, 33 commits in the scan window

Repo: `NVIDIA/SkillEvaluator`, Apache-2.0, Python 3.12-3.14. The evaluator is v1.5.0 (latest
release `v1.5.0`, published **2026-12-16T03:46:58Z**, re-read 2026-12-31). The scan counted
**33 commits** in the 2026-12-30T16:15Z -> 2026-12-31T16:15Z window; a re-read on 2026-12-31
(`gh api 'repos/NVIDIA/SkillEvaluator/commits?since=2026-12-30T16:15:00Z'`) returned **34**,
so the count is a day-window count and one more commit has landed since the scan's cut. No
release since v1.5.0, so the rules below are on `main`, not in a tagged release.

### The five merged PRs (primary read 2026-12-31)

| PR | merged (UTC) | title |
|---|---|---|
| #1251 | 2026-12-31T06:15:16Z | fix(cli): check evaluation arms and local agent versions before generation |
| #1252 | 2026-12-31T06:11:01Z | fix(tier3): distinguish failed skill access from confirmed activation |
| #1218 | 2026-12-31T03:22:31Z | feat(tier3): compare recorded behavior on duplicate trace inputs |
| #1216 | 2026-12-31T03:21:49Z | feat(tier3): report repeated grader evidence and overlap with tuning cases |
| #1215 | 2026-12-31T03:21:00Z | docs(examples): audit paired lift claims against matched evidence |

### #1252 - failed skill access is not activation (merged 2026-12-31T06:11:01Z)

PR body, quoted from the fetched body:

> A failed read of the target SKILL.md could make a positive trial look matched and a baseline
> look contaminated. The collector now leaves failed, pending and unattributable target
> accesses unknown unless another call establishes invocation. A failed attempt can still
> violate a negative control. Task scores and baseline applicability remain independent.
>
> Native `Skill` calls now use the full name for activation and routing. A Claude Code
> `plugin:member` alias resolves to the member only when the workspace registered both names.
> Calling a similarly named skill no longer earns full credit, and an approved alternate keeps
> partial credit unless the primary also ran. The expected script must follow a matching skill
> invocation or read. Calling an unrelated skill first or running a later unrelated command
> cannot rescue a late invocation. Copied history alone supplies no evidence of correct
> non-use. Security and canary checks still inspect the full trace.

The rule: **a failed, pending or unattributable access to the target skill is `unknown`, not
activation; only another call that establishes invocation counts.** Copied history alone is
not evidence of correct non-use; a similar name, a wrong order, or a late invocation is not
full credit. A failed attempt still counts against a negative control, and task scores stay
independent of baseline applicability. Reported size: +15 source / +127 test lines; 3,880
tests passed with one skip on `ba9cc2979`.

### #1216 - overlap with tuning cases (merged 2026-12-31T03:21:49Z)

PR body:

> This adds an advisory `evidence_overlap` summary to `tier3 validate-grader --check-suite
> --json` and the saved report's coverage. Text output mentions overlaps when present. It
> counts repeated source tuples, exact trajectory contents and source/trajectory pairs.
> Selected assessment cases are also compared with the entire tuning split, including when
> the user filters by case ID.
>
> The counts are separate because two sources and two recordings can each appear twice with
> either two repeated pairs or none. Identical files can have independent origins.
> Reformatted copies may escape a byte comparison. **No gates, scores, denominators or exit
> codes change.**

The pilot the PR describes: raising the policy minimum to two expected passes and two
expected failures per required metric turned four cases into `insufficient_evidence`;
**copying each case under another ID gave `ready` without adding any new trajectories**;
removing the copies restored the original decision. So case-count preflight can be satisfied
by duplicated cases, and the counters are advisory (no gate, score, denominator, or exit-code
change). Reported size: +45 source / +97 test lines; 247 tests passed; an offline pairwise
reference agreed with all five counts on 12,096 three-case configurations.

### #1218 - duplicate trace inputs compared without exposing values (merged 2026-12-31T03:22:31Z)

PR body:

> Two runs in the synthetic qualification pilot both answer `14`. One searches from the
> filesystem root, the other from the calculator directory. When imported together as trace
> sessions, they have the same prompt and fixtures, so only the first becomes a candidate.
> The skipped record previously gave the reviewer no indication that the tool arguments
> differed.
>
> This adds a `comparison` to each skipped duplicate in `tier3 import-traces`, visible in dry
> runs and `candidates.json`. It compares the recorded outcome, final text, ordered tool
> calls grouped by step, result references and result payloads with the first retained
> candidate. Each field reports `same`, `different` or `unknown`. The comparison includes no
> raw values or digests.
>
> Consistently renamed call IDs preserve the links. Swapping two result references changes
> them even if all the text stays the same. A later matching record leaves the earlier
> difference visible. Export order alone cannot establish a chain of events. Differences can
> also reflect benign reordering, and missing intermediate records cannot be recovered.

The comparison leaves deduplication, candidate selection and promotion unchanged. Reported
size: +74 source / +98 test lines; 111 focused tests; exhaustive synthetic replays: 864 records
produced identical candidates/fixtures/skipped records after dropping the field, and 2,592
permutation comparisons agreed with the known transformations (of 216 matching returns, 180
had an intermediate reference change visible only when the intermediate record was retained).

### #1215 - audit paired lift claims against matched evidence (merged 2026-12-31T03:21:00Z)

PR body: *"A skill averages 60% against a 50% baseline. Did it improve by ten percentage
points on matched attempts? In this synthetic example only attempt 3 matches. It scores 40%
with the skill and 50% without, a **ten-point loss**."* The table the guide documents, holding
every score fixed and changing only the baseline attempt number:

| Baseline attempt | Difference of means | Paired delta | Matched attempts |
|---|---|---|---|
| 1 | +10 pp | +40 pp | 1 |
| 2 | +10 pp | 0 pp | 1 |
| 3 | +10 pp | -10 pp | 1 |
| 4 | +10 pp | NO SCORE | 0 |

**The only matched attempt can reverse a comparison of arm means**: the mean difference says
+10 points in all four rows, while the paired delta is +40, 0, -10, or no score depending on
which baseline attempt is matched. The importer already handles these cases (`tier3
import-metrics`), and four regression tests extend
`tests/tier3/test_external_metrics.py`, checking both means, matched counts, delta, improvement
and Markdown output. The PR reports the new tests **caught four deliberate calculation errors,
including subtraction of arm means and treating an absent match as a tie**. The documented CLI
reported `-0.1000` on one matched attempt. Reported size: 0 source / +27 test lines; an
independent replay agreed with rational arithmetic for 304 valid inputs and rejected 32
duplicate identities.

### #1251 - check evaluation arms and local agent versions before generation (merged 2026-12-31T06:15:16Z)

PR body:

> The Tier 3 shortcut could start paid dataset generation and create files before rejecting
> `--compare-to` combined with `--skip-with-skill`. The shortcut and `tier3 evaluate
> --autopilot` also resolved the agent model but omitted it from local runtime checks. An
> outdated CLI could be detected only after generation.
>
> Both paths now share evaluation-arm validation and pass the selected models into the
> existing Harbor prerequisite checks. A comparison with `--skip-baseline` remains supported.
> NeMo Gym keeps its own readiness path.

The rule: **validate the evaluation arms and the local agent version before anything is
generated or any file is created** - an incompatible arm combination becomes a real
`Inconclusive`/rejection at the boundary (not a pre-generation run that already spent money);
`--compare-to` with `--skip-baseline` remains a supported combination. Reported size: +28
source / +47 test lines; 430 focused tests passed; both the shortcut and the explicit CLI were
verified to reject incompatible arms with no new dataset on disk.

## Agreement with the scan

The scan's headings and shortlist item 6 match the fetched PRs on every attributed claim:
#1252 distinguishes failed skill access from confirmed activation and withholds credit for
copied-only and late skill use (#1252 body confirms "Copied history alone supplies no evidence
of correct non-use" and "cannot rescue a late invocation"); #1216 compares selected assessment
cases against all tuning cases "without changing qualification decisions" (body: "No gates,
scores, denominators or exit codes change"); #1218 compares duplicate trace inputs without
exposing values (body: "includes no raw values or digests"); #1215's quoted phrase "the only
matched attempt can reverse a comparison of arm means" matches the body's table exactly (row
3 is a ten-point paired loss while the mean difference stays +10); #1251 checks evaluation arms
and local agent versions before generation (body: "before generation"). No contradiction
found. The one moving number, 33 commits in the scan window against 34 on re-read, is a day
window count, not a discrepancy in the finding.

## What our frontmatter-only checker lacks

`tools/check-skills-spec.py` reads a `SKILL.md`'s YAML frontmatter and line count only. It
checks: `name` <= 64 chars matching `^[a-z0-9]+(-[a-z0-9]+)*$` and equal to the parent
directory name; `description` 1..1024 chars; a `Use when` trigger phrase inside the first 240
characters; `compatibility` <= 500 chars when present; body under 500 lines as a warning; and
it fails when a root is absent or zero files are found. Against SkillEvaluator's audit rules
it has **none** of the following:

1. **No trace or execution reading at all.** It never opens a trace, a tool call, a command
   order, or a trial result, so it cannot distinguish a failed skill access from confirmed
   activation (#1252), cannot see copied-only history, late or wrong-order invocation,
   similar-name skills, a `plugin:member` alias, or a negative-control violation. It sees
   the string `Use when` and cannot tell whether routing worked.
2. **No evaluation arms or agent-version preflight.** It has no concept of evaluation arms
   (`--compare-to`, `--skip-with-skill`, `--skip-baseline`) or a local agent runtime, so it
   cannot check them before generation (#1251).
3. **No tuning/assessment overlap audit.** It has no notion of cases, sources, trajectories,
   or a tuning split versus an assessment split, so it cannot report repeated source tuples,
   duplicate trajectory contents, or source/trajectory pairs and cannot compare selected
   assessment cases against all tuning cases (#1216).
4. **No duplicate trace-input comparison.** It never imports or compares traces, so it cannot
   report whether two inputs with the same prompt/fixtures differ in outcome, final text,
   ordered tool calls, result references or result payloads without exposing values (#1218).
5. **No paired-claim evidence check.** It computes no arm means, no matched attempts, and no
   paired delta, so it cannot catch a lift claim where the only matched attempt reverses the
   mean difference or where an absent match is treated as a tie (#1215).
6. **No harness or plugin-component check and no keyless Tier 1 / security checks.** It checks
   one file's frontmatter per skill; SkillEvaluator's HarnessCheck per plugin component per
   harness, `pytest --skillevaluator=skills/`, `watch skills/`, `report-diff --fail-on-new`,
   and the Tier 3 live-evaluation path have no counterpart in our checker.

So `tools/check-skills-spec.py` remains our frontmatter/metadata linter; it is not a skill
evaluator and cannot support any lift claim. SkillEvaluator is the instrument it lacks for
activation, overlap, duplicate inputs, paired claims and arm/version preflight. It is not
ported in this row; that is 1-2 h and a separate row, and would need the design recorded there.

## What was measured

- Base, before this file existed:
  `python tools/gate-skillevaluator-readback.py` exit **1** (`gate: FAIL -
  docs/evidence/s6-skillevaluator-audit-rules-readback.md is missing`);
  `python tools/check-docs.py --root .` exit **1** (only `notes/INDEX.md` stale, missing this
  task's driver-created turn note).
- Primary sources fetched 2026-12-31 without modifying the repo: `gh api
  repos/NVIDIA/SkillEvaluator/pulls/{1252,1215,1216,1218,1251}` (titles, merge timestamps,
  bodies); `gh api .../releases/latest` -> `v1.5.0`, `published_at 2026-12-16T03:46:58Z`;
  `gh api '.../commits?since=2026-12-30T16:15:00Z'` -> 34 commits.
- After writing this file: `python tools/gate-skillevaluator-readback.py` exit **0**;
  `python tools/check-docs.py --root .` exit **0** (after `tools/notes-index.ps1`).

## Not done, and why

- No port of the rules into a local checker and no live SkillEvaluator run: read-only row
  (`kind: none`), no clones, installs or inference; a pin/port is 1-2 h and belongs to its own
  row.
- The upstream repo was not cloned; verification is through the GitHub API (titles, merge
  timestamps, PR bodies, release tag, commit count) and the scan record, not an installed
  wheel.
- The "33 commits" figure is the scan's count for its 16:15Z -> 16:15Z window; the re-read
  returned 34 for the same window start, so the exact count moves with the cut.

## What is now fragile

- The rules are on SkillEvaluator `main` after v1.5.0, not in a tagged release; a future v1.6
  release may reword the report fields (`evidence_overlap`, `comparison`) or the `unknown`
  activation value. Re-read the PRs or the release notes before relying on the field names.
- The commit count (33 vs 34) is a day-window count and is not a property of the finding.
- Our checker's 240-character trigger rule is a string presence check; it guarantees neither
  routing nor activation and should never be cited as a lift measurement.
