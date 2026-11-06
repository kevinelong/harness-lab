# HARNESS-NEWS-2026-11-06b — `addyosmani/agent-skills` is our own upstream, and the pin is a month old

**Read 2026-11-06.** https://github.com/addyosmani/agent-skills — MIT, 113,634 stars, 11,876 forks.

## The finding that matters

It is not a new pack to compare against ours. It **is** ours: `~/.omp/vendor/agent-skills` has this repo as `origin`, pinned at
`1401c8b` ("Merge #641: add a written bar for host guides, revert #616 and #617", committed **2026-10-03**).

| measurement | value |
|---|---|
| commits since our pin | **803** |
| skill files changed since the pin | **23**, +174 / −62 lines |
| local drift in the vendored copy | **0 files** (so an update is a clean fast-forward, not a merge) |
| upstream head at the time of reading | `301b02b1` (2026-11-01, "Merge #736: validate review findings against code and baseline") |

## What changed in the skills we actually use (all reading, nothing run)

| upstream commit | date | why it lands on our surfaces |
|---|---|---|
| `353ae84` docs(review): validate findings against code and baseline | 2026-10-25 | The exact discipline this session kept re-learning — a claim must be checked against the code, not against the report that describes it |
| `afcafdf` Merge #694: enforce security and accessibility quality gates | 2026-10-31 | Adds an *enforced* bar; our `constraint-driven-development` Step 6 is the same idea without a checklist to point at |
| `2b14012` docs(tdd): exercise the real boundary for crash and rollback tests | — | Directly relevant to `run-plan.ps1`'s exit-1-after-success: a test that never crosses the real boundary missed it |
| `25bc6c6` Merge #754: keep contradicting caller evidence in the review unit | — | Evidence-first review, which is what `reviewer`/`doubt-driven` expect |

## Does it apply here? Yes, and cheaply

- **Which file changes:** `C:\Users\kevin\.omp\vendor\agent-skills` (a subtree pin, not code we wrote). The record of the pin lives
  in `C:\Users\kevin\.omp\agent\AGENTS.md` ("25 engineering skills, vendored …, pinned commit 1401c8b8").
- **What it would break:** nothing structurally — zero drift means a `git pull` is a fast-forward. The risk is behavioural: the
  skills change how a session reasons, so a mid-flight update changes the *worker*, not the build. That is why it is a decision,
  not a chore.
- **Cost to decide:** the diff is 174 added lines across 23 files. Reading it is minutes; running anything is not needed.

## Instrument that would test it

`git -C ~/.omp/vendor/agent-skills diff 1401c8b..origin/HEAD -- skills` — 174 lines, reviewable in one sitting. A behavioural test
(does the newer review skill produce better findings?) would need the same task briefed twice, which is the expensive version and
not worth it before reading the diff.

## Recommendation

Update the pin **after** reading that diff, and record the new SHA in `AGENTS.md` in the same commit — the documented procedure
already says exactly this. Do it between sessions, never while the plan loop is mid-task, because it changes the worker's rules.

## Checked and nothing moved

- Star count, licence (MIT) and the 25-skill count are unchanged in kind; the pack is still the same 25 named skills.
- No additional skill directories appeared upstream (the diff touches existing skills, it does not add one).
