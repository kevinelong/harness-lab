# HARNESS-NEWS-2026-11-06d — someone else already ran the harness-vs-harness eval, and the answer was negative

**Scanned 2026-11-06, 07:47 PST.** Reading only: no clones, installs, builds, no third-party code run, no inference.
Local checks below were run against our own files and our own `omp` binary only.

Previous reports today: `06` (seed), `06b` (`addyosmani/agent-skills` is our upstream pin), `06c` (Torres: the eval we
lack). This scan reads the artefact queue's next entries and two people, and it found the thing `06c` said we would have
to grow ourselves — already built, already published, with a result that argues against the thing we were about to trust.

## 1. The one artefact that literally moved between the last report and this one

`EveryInc/compound-engineering-plugin` released **v3.35.4 (2026-11-05 12:38Z) -> v3.36.0 (2026-11-05 22:14Z) ->**
**v3.36.1 (2026-11-06 05:33Z)**, the last one inside this scan's window. Source:
https://github.com/EveryInc/compound-engineering-plugin/releases.atom (read 2026-11-06). The v3.36.1 body is one bug fix
(`ce-work: load references only on the path that needs them`, #2021); the substance is in 3.36.0:

- `ce-plan: default to one PR and split only for a concrete gate` (#2020, 2026-11-05) — a plan-granularity rule, not a
  prompt tweak.
- `ce-setup: refresh coding standards unattended and publish them as a PR` (#2018, 2026-11-05) — an unattended job whose
  output is a reviewable artefact rather than a commit.
- From 3.35.4 (2026-11-05): `skill-eval-cell: keep the operator's own instructions out of eval runs` (#2011). That is the
  confound in every "does the skill help" test, named and fixed by someone else.

## 2. The finding worth the whole scan: a published eval of *harnesses*, with a negative result

**`dsifry/harnesseval`** — https://github.com/dsifry/harnesseval (read 2026-11-06; MIT; 3 stars, i.e. nobody has amplified
it). It compares four *code-review frameworks* — a carefully engineered single prompt ("vanilla-engineered"), metareview,
Compound Engineering's `ce-code-review`, and Superpowers' `requesting-code-review` — across a (model x framework x effort)
matrix, and scores recall, precision, incremental recall and **hallucination rate**, with cost in tokens, wall-time and $.

Its history is itself the methodology lesson:

| when | what |
|---|---|
| 2026-08-26 | 384/384 pass-cell matrix, tag `v0.8.2-eval`. Now labelled **historical** by its own README |
| 2026-09-18 | current report: 50-PR campaign, verified true-golden set of **147 distinct bugs** (42 goldens + 105 test-validated), cluster-bootstrap CIs |
| 2026-09-18 | post-publication audit **withdrew 3 defect demonstrations whose tests did not support the claim** and merged 2 duplicates |

Headline numbers as reported (August matrix, quoted by the current README):

- **vanilla-engineered**: adjudicated precision **0.71**, **~$0.31/cell**, recall 0.48.
- **metareview / CE**: incremental recall **0.82–0.83**, **~3.5x more hidden gold**, at **7–9x the cost** and **4–7x more
  hallucinations** to triage; adjudicated precision **0.27–0.33**.
- The **one universal win for the heavy frameworks is hidden gold** (metareview 16/16, CE 15/16 across model x effort
  cells) — real bugs the human reviewers missed, at every model and effort setting.
- **"Cost-efficiency (H1) is refuted"** — in the authors' words. Their recommendation is to *sequence* the harnesses
  (discover with a harness -> adjudicate with a precision model -> fix -> repeat), not to pick one.

Two things about the method matter more to us than the numbers:

1. **It reuses instead of building.** Inspect AI is the matrix runner; the Martian Code Review Bench supplies the dataset
   and grader; only the framework adapters and a normalised finding schema are new. `inspect` is already installed in
   this box's WSL (`AGENTS.md`, 2026-10-06).
2. **It says out loud which part is not reproducible** — "regenerate model judgments ... **not reproducible by
   re-running** (nondeterministic by design; the stored artifacts are the record)". That is `lab-evidence-discipline`'s
   frozen-evidence rule, arrived at independently.

### Does it apply here?

Yes, and it is a warning, not an endorsement. Adopting a 37-skill review pipeline was on the table after `06b`/`06c`;
this says the measurable gain is *coverage of bugs humans missed* at 7–9x cost with 4–7x triage load, and that a single
well-engineered prompt dominates the recall-per-dollar frontier.

- **Which file would change:** nothing today. If we ever test a skill pack for effect, the runner is Inspect, and the
  eval definition would live beside `C:/Users/kevin/iimage/scripts/run-plan.ps1`, not inside the vendored pack.
- **What it would cost:** the 384-cell matrix is out of reach here (one agent, one inference workload at a time, memory
  gates). A 1-task x 2-configuration cell is not: same brief, with and without the skill, graded by a script.

## 3. `EveryInc/compound-engineering-plugin` ships a native **omp** target, and documents our harness

The queue asked whether its spec->plan->review chain beats `PLAN.json` + the driver. The more useful discovery is that it
treats `oh-my-pi` as a first-class host: `.omp-plugin/marketplace.json` (version `3.36.1`, matching the latest release)
and `docs/specs/omp.md`, "Last verified: **2026-08-05** against omp **17.2.9**".

Its omp spec makes claims about *our* harness that I checked on **18.16.0** rather than take on trust:

| their claim | what I measured on 18.16.0 (2026-11-06) | verdict |
|---|---|---|
| omp reads `.omp-plugin/marketplace.json` first, falling back to the Claude copy; skills load structurally from the package's `skills/` dir | `omp plugin --help` lists `marketplace`, `discover`, `upgrade`; `omp plugin marketplace list` -> "No marketplaces configured" | surfaces exist; nothing installed |
| default `marketplace.autoUpdate` is `notify`, which **writes availability only to the debug log** | `omp config get marketplace.autoUpdate` -> **`notify`**; `omp config list` shows `marketplace.autoUpdate = notify (off|notify|auto)` | confirmed, and we are on the silent default |
| session buckets are `-<home-relative>` again since 17.2.9; files open with a 256-byte `{"type":"title"}` slot, then a `version:3` session header | `~/.omp/agent/sessions/-harness-lab/2026-11-06T15-45-00-739Z_*.jsonl` starts `{"type":"title","v":1,...,"pad":"..."}` then `{"type":"session","version":3`; sibling buckets `-ai_bench`, `-cuiwin` | confirmed, and it holds one major version later |
| the `resources_discover` extension hook has no `AgentSession` callsites on omp, so that extension is a **no-op** | not verifiable by reading; would need a build | unverified — do not rely on it |

Names that cost us: if we install this pack, `marketplace.autoUpdate` becomes a **lab-evidence question, not a
convenience**. Default `notify` silently never updates (we would never learn we drifted); `auto` would change the worker
mid-run, which the lab forbids. The honest setting for a frozen-evidence lab is `notify` **plus a printed check on each
scan** — and there is no such check today.

What the chain does that our driver does not (`run-plan.ps1`, 377 lines, read 2026-11-06):

| CE behaviour | ours today |
|---|---|
| `/lfg` bounded **repair** loop: on exhausted budget it *finishes with leftovers* rather than failing | we have a ledger-derived budget (`Get-Budget`: p90 of finished tasks, clamped) and "a timeout says the clock ran out, not that the work failed" — but the terminal state is `blocked`, which reads as a failure |
| applies code-review findings before merging | we gate on the suite only; review findings never re-enter the loop |
| `ce-compound` writes the lesson into `docs/solutions/`, which the **next** plan reads | `PLAN.json` records status; no lesson is carried forward |
| "default to one PR, split only for a concrete gate" (2026-11-05) | no stated rule; task size is whatever the brief said |

## 4. The Agent Skills format now has a published spec, and we are out of it in three measured ways

Sources read 2026-11-06: https://agentskills.io/specification and https://agentskills.io/home (which route from
`anthropics/skills`'s README to "the Agent Skills standard"). **The spec page carries no date**, so I will not date its
publication; the dated facts are that `anthropics/skills` now ships `./spec` and `./template` at `ca45fc4` (2026-10-28)
and that a reference validator, `skills-ref validate ./my-skill`, exists.

Requirements it states: `name` <= 64 chars, lowercase/digits/hyphens, no leading/trailing/double hyphen, **must match the
parent directory name**; `description` 1–**1024** chars; `compatibility` <= 500; `SKILL.md` body "under 500 lines".

Measured on our vendored packs (45 `SKILL.md` files: 25 `agent-skills`, 20 `anthropic-skills`):

| violation | file | measurement |
|---|---|---|
| `description` over the 1024 limit | `anthropic-skills/skills/claude-api/SKILL.md` | **1074 chars** (largest of all 45) |
| body over the recommended 500 lines | same file | **605 lines** (next largest: `superpowers/skills/writing-skills` 681, not registered) |
| `name` != parent directory | `anthropic-skills/template/SKILL.md` | dir `template`, name **`template-skill`** |

Why it costs us: omp loads every skill's `name` + `description` at startup — the spec calls that the ~100-token discovery
tier. An over-long description is paid on **every** session, and a client that enforces the 1024 limit may drop the skill
entirely. The `template/` directory is not a skill at all; it is the spec's own example, shipped in the pack that we
vendor, and it is the one entry that violates the naming rule it documents.

Fix belongs upstream (a trimmed description, and excluding `template/` from the distributed pack). We may not edit the
vendored tree from this repo; the action is a task, not an edit.

## 5. Same-day: `anthropics/skills` has moved 3 commits past our pin

Our pin is `683bc88e` / "Update claude-api skill: managed-agents-onboard ..." dated **2026-10-05** (`AGENTS.md`; the pin
date 2026-10-06 is the day we took it). Commits after it, from https://github.com/anthropics/skills/commits/main (read
2026-11-06):

| commit | date | subject | why it lands on us |
|---|---|---|---|
| `dbd4588` | 2026-10-09 | Update claude-api skill: **dynamic workflows and the four workflow quickstarts** (#1995) | workflow shapes — the plan-driver question, in a skill we have |
| `9d63080` | 2026-10-09 | claude-api: Haiku 5.5 as current Haiku, Managed Agents, preserved-thinking fixes (#1991) | model-id churn; exact-fact discipline |
| `ca45fc4` | 2026-10-28 | Update **mcp-builder** skill: teach **v2 of the MCP TypeScript SDK** (#2087) | `mcp-builder` is one of the 19 we vendor; v2 SDK is a breaking-shape change |

`06`'s shortlist item 3 asked whether this pin should move. Answer: **yes, and for content, not just model ids** — but it
is 3 commits, not the 803 of `06b`. Repo stats unchanged in kind (188,060 stars; "most skills Apache-2.0, the four
document skills source-available", matching our `AGENTS.md` note).

## 6. People (two read)

**Thorsten Ball — "Feedback Loopable", ampcode.com/notes/feedback-loopable, modified 2026-02-05.** The row's question was
what an unattended loop must *not* do. His answer is specific: do not run an agent on a problem it cannot validate
against reality. The three moves he names — **a playground**, **deterministic shareable experiments** (state encoded in
the URL: `?vx=-6.31&vy=4.91`), and **a fast text inner loop** (a headless CLI that prints numbers, because "agents like
text") — are what turn a moving animation into something an agent can fix. He is explicit that this is not about
controlling what the agent sees: "It's about setting up the environment and getting out of the way."

Applies here, unevenly. We already own his third move (`ux_timing` budgets, the two-second merge-equivalence gate) and
part of his second (the seeded merge case). We do **not** own his first: there is no way to cite a bad grouping case by
URL or seed, so a task brief has to *describe* the failure in prose. That is exactly the "task briefs cheaper to write
without making outcomes worse" question in `SOURCES.md`, and it has an answer that costs one afternoon: a query
parameter that reproduces the state.

**Simon Willison — https://simonwillison.net/tags/evals/ (read 2026-11-06).** The row asks for an *instrument*. The one
that fits is `smevals` (posted **2026-07-31**, https://primeradiant.com/blog/2026/smevals.html): its vocabulary —
**eval / task / config / run / runner / grader / check / checker** — puts "**agent harnesses**" explicitly in the *config*
axis, alongside model and system prompt, and separates *running* from *grading* so re-grading never re-runs. That is the
vocabulary our gates lack: we have assertions, we have no config axis.

Also from his 2026-10-29 entry, a claim from the Spawn team worth testing rather than admiring: "When a monitor or a log
alert fires, it starts or wakes an agent that owns the incident, and **we break things on purpose to test that those
recovery paths work**." Our loop has a measured failure of exactly that class (a `Start-Process` child dies with the job
object, 2026-11-05/06) and no test that breaks it on purpose.

## 7. Ranked shortlist (7)

1. **Write the spec conformance check, then fix the three violations.** `tools/check-skills-spec.py` in this repo: name
   matches directory, description <= 1024, body < 500 lines, run over `~/.omp/vendor/*`. Cost: under an hour; the three
   hits are already measured above. Then trim `claude-api`'s description upstream and exclude `template/` from the pack.
   *Why first:* measured, small, paid on every session's startup context, and it needs no decision from anyone.
2. **Stop letting the review findings bypass the loop.** CE applies `ce-code-review` output before merging; our driver
   gates on the suite and then merges. Cost: one rule in `run-plan.ps1` (a review pass with a bounded finding budget) —
   or, cheaper first step, a "budget exhausted" terminal state distinct from `blocked`, so the ledger stops calling a
   clock-out a failure. *Why second:* it is the difference between a loop that can only build what it was told and one
   that can be told to leave the tree better.
3. **Reproducible case URLs for grouping quality** (Ball's playground + experiments). A seed/query parameter that
   re-creates a bad grouping, so a brief cites a case instead of describing one. Cost: one afternoon in
   `image-models-20261020`; no model calls. Write the task, not the code, from here.
4. **The two usage-log metrics from `06c`, now with independent support.** CE's `ce-debug: act on a 45-session usage
   audit` (#1921, v3.33.2, **2026-10-29**) is someone doing exactly this: reading their own session log and shipping
   fixes from it. Cost: an afternoon of `tools/usage_report.py`; no model calls.
5. **One eval cell for "does the skill pack change the outcome", before adopting any pack.** Run the *same* brief twice
   (with/without the skill), graded by a script, operator instructions excluded (CE #2011), runs stored separately from
   grading (`smevals`). Cost: two sessions of inference, so it needs a lab slot and the memory gates. *Why not higher:*
   `harnesseval`'s result predicts the answer for review-shaped skills, and we should not spend a slot to re-learn it.
6. **Break the loop on purpose.** Kill the supervisor mid-task and assert the loop resumes; assert a killed worker
   leaves the ledger readable. Cost: one run, no inference. This is the only item that answers standing question 2 with a
   measurement instead of a design.
7. **Make marketplace drift visible without auto-updating.** Keep `marketplace.autoUpdate = notify` (auto would change the
   worker mid-run), and add `omp plugin upgrade --dry-run` to this scan's own checklist so a release like today's
   v3.36.1 is reported rather than logged to a debug file nobody reads. Cost: one line in the scan wrapper. **Checked
   running on 18.16.0 (2026-11-06):** it prints one greppable line, `[dry-run] All marketplace plugins are up to date`,
   and `omp plugin list` prints `No plugins installed` — so the check is quiet when it should be, and today's release is
   invisible to us only because nothing reads that line.

Deferred, deliberately: installing `compound-engineering-plugin` or `dsifry/harnesseval`. Both are read-only findings
today; installing either changes the harness mid-scan and neither has an unread diff.

## 8. Checked and nothing moved

- **`addyosmani/agent-skills`** — not re-read; `06b` recorded 803 commits behind at `301b02b1` (2026-11-01). No new claim
  here, and re-reading a month of commits twice in one day buys nothing.
- **Thorsten Ball's own site** — latest post **2026-09-20** (`Joy & Curiosity #100`), a newsletter, nothing on harnesses.
  `ampcode.com/posts` returns a **sign-in wall** (read attempt 2026-11-06), so the notes index and RSS are the readable
  surface; the notes archive is unchanged since `Orbs, Explained` (2026-08-25).
- **Armin Ronacher** — not read this scan (two-people limit). His `agent-design-is-still-hard` position (2025-11-23, on
  "testing and evals being the hardest problem") is already the same argument as `harnesseval`; no need to re-read.
- **`obra/superpowers`, `mattpocock/skills`, `cursor/plugins`→`pstack`, `kunchenguid/no-mistakes`, `garrytan/gstack`,
  `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`** — still unread, queue intact.
  One incidental datapoint: `superpowers/skills/writing-skills/SKILL.md` is **681 lines**, the largest `SKILL.md` we
  vendor, which is a second reason it stays unregistered.
- **`agentskills.io` spec** — no date on the page, no changelog link found; treated as undated and quoted as such.
- **`omp` 18.16.0** — `marketplace` is a leaf config key (`marketplace.autoUpdate`), not a section; `omp config get
  marketplace` correctly errors with "Unknown setting". No marketplaces installed, so no plugin drift to report.

## 9. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `anthropics/skills` | read — 3 commits past our pin; ships `./spec` and the spec-violating `template/` |
| `EveryInc/compound-engineering-plugin` | read — native omp host; loop behaviours named in §3 |
| `agentskills.io` (specification) | read — undated spec; our three violations in §4 |
| `dsifry/harnesseval` (new, added to the queue) | read — the negative result in §2 |
| `primeradiant.com/…/smevals` (via Simon Willison) | read — eval vocabulary with harness as a config axis |

## Correction, added 2026-11-07 (original text above is unchanged)

**§2's headline came from `harnesseval`'s README, not from its report, and the report says the opposite thing.**
The numbers quoted above (precision 0.71, 7–9× cost, 4–7× hallucinations, adj. precision 0.27–0.33, "cost-efficiency (H1)
is refuted", "10–40× more expensive") are the **August 2026 0.8.2 matrix** as summarised in
https://github.com/dsifry/harnesseval's README (re-read 2026-11-07), which scores against human labels only.
`REPORT.md` — *"September 2026"*, corrected 2026-09-18 and 2026-10-26 — supersedes that experiment and reports:
harnesses raise true-gold recall over the same model's vanilla prompt in **39/42** matched comparisons (mean Δrecall
+0.135, peak ratio 1.63×) at **10–20× tokens and roughly 3–5× dollars**; precision is *"instrument-sensitive"* because the
legacy v1 instrument over-counted hallucinations by up to ~10× in some cells (opus-5 vanilla low adjP 0.50 → 0.90); and
the report's cost headline is the **open-weight inversion** — a GLM harness cell finds a distinct true bug for
**$0.0020** against **$0.272** for opus·CE·low.

Consequence for §2's verdict: "do not adopt a review harness; a single engineered prompt dominates recall-per-dollar" is
**not supported by the current report**. What the report supports is cell selection — cheap open-weight harness for
discovery, strong cell for adjudication — with harness extra passes as the only thing that finds the hidden gold.
The frozen evidence above stands as published; this note is the correction.
See `HARNESS-NEWS-2026-11-07.md` §1.
