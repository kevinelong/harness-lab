# HARNESS-NEWS-2026-12-04 — a harness that stops a run for "no budget left" while $3.16–$25.66 is unspent censored 104 of 150 week-runs, and folding old tool output kept the pass rate and cut spend 27%

**Scanned 2026-12-04**, window = `2026-12-03T16:15Z` -> `2026-12-04T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `vercel-labs/skills`, `EveryInc/compound-engineering-plugin`,
`kunchenguid/no-mistakes`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `mattpocock/skills`,
`cursor/plugins`, `amd/gaia`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`; `curl` over four feeds and `agentskills.io/specification.md`; `omp --version`; `cd` + `git`
over the three vendor trees and `harness-lab`; `python` over the spec checker and over one read-only SQLite file;
`powershell -File tools/protocol-check.ps1` three times (against this repo, an empty `%TEMP%` dir, and a `%TEMP%`
dir with an empty `notes/`, both created and removed); `wc`; read-only `git log` / `rg` / `ls` / `python json` over
`C:/Users/kevin/iimage`. Nothing written outside this repository.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in
104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted
on its own numbers), `27` (the shootout shipped, and 14 of 29 calls turn on one classification), `28` (an eval
stopped for supply, and the stop rule was checked at launch), `29` (a refusal on HTTP 200 read as an ordinary
reply), `30` (a correct refusal with the wrong blast radius), `01` (an eval stopped because the procedure "didn't
run", and the counter missed runs that did), `02` (the routing hook went opt-in and the skill text was cut 76%),
`03` (the hook the lab kept was dropped on its own held-out numbers; plain notes beat every memory layer by 41
points).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/g-harness-evals/blob/main/docs/benchmarks/2026-11-30-context-folding/report.md ,
https://github.com/garrytan/g-harness-evals/blob/main/docs/benchmarks/2026-12-always-on-engineer/report.md ,
https://github.com/garrytan/g-harness-evals/pull/21 ,
https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-12-04-dtu-e2e-stage0-saturation-shelved.md ,
https://github.com/garrytan/gstack-evals/pull/528 ,
https://github.com/garrytan/gstack/pull/5055 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6934 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6922 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6953 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2137 ,
https://github.com/mattpocock/skills/pull/1545 ,
https://github.com/mattpocock/skills/pull/1539 ,
https://agentskills.io/specification.md , https://lucumr.pocoo.org/2026/11/28/bob/ ,
https://simonwillison.net/atom/everything/ .

**The day in one sentence: two harness bugs inside a lab's own runner censored 104 of 150 week-runs before ticket 12
while the guard that stopped them reported "$3.16 to $25.66 unspent", and on the same day the same lab's other lane
found that folding old tool output into a note the agent can reopen held the pass rate and cut spend to 0.73x —
a KEEP that our own harness, not our instruments, is the place to check.**

- `g-harness-evals` **#21** (`2026-12-04T12:32:37Z`): `always-on-engineer-2026-12` stopped at its 15-window
  half-way look, verdict **FIX-METHOD**. 1,179 of 1,760 scored-eligible tickets scored, **581 incomplete**, only
  **41 of 150** week-runs finished all 12 tickets. The two runner bugs: **79 of 150** week-runs tripped a lease
  early on *uncached worst-case* metering-proxy reservations, and **25 of 150** hit prompt-size limits on
  *untruncated failing-test lists* (24 Linux `MAX_ARG_STRLEN`, 1 HTTP 413).
- `g-harness-evals` context folding (report committed `e8ea25d`, `10:56:45Z`; PR **#22** merged
  `13:10:15Z`): fold **+0.7 points
  [-3.0, +4.5]**, spend **0.73x [0.66, 0.80]**, cost per solved **0.72x**; a `context_compact` tool on Sol
  **+7.9 [+0.7, +15.8]** at **0.48x** cost per solve, called in **136 of 142** eligible trials. As preregistered the
  run gives **no decision** (16 of 1,440 trials never ran), and the top-up is disclosed as post-data.
- `gstack-evals` **#528** (`06:46:39Z`): the `dtu-e2e` benchmark is **shelved** because plain Claude Opus 5.5
  saturated every headroom ceiling on four real repositories (combined **0.891**, all three `<0.75` gates failed)
  and the skill arm **lost** — **0.677** combined at **1.18x** cost per session.
- `gstack` **#5055** (`2026-12-03T23:26:31Z`): all **63** shipped skill descriptions capped at **160 characters**
  by a test ratchet, catalog **2,322 -> 2,176** token-equivalents (**9,288 -> 8,702 B**). Our **61** descriptions
  total **20,887 chars** with **51** over 160 and max **1,068**.
- `inspect_ai` **#6934** (`2026-12-03T16:36:23Z`), **#6922** (`20:28:50Z`), **#6953** (`2026-12-04T00:18:36Z`):
  approval answers validated against the choices offered, an unpriced model refused under a cost limit before every
  attempt, and an empty 200 event-stream retried as `NoStreamDataError` instead of failing the sample.
- `mattpocock/skills` **#1545** (`15:16:48Z`): a skill's one-line summary of each branch let the agent build from
  the summary — *"none of three UI runs read `UI.md` in full"* — and the fix was to **delete the summaries**.
- `EveryInc/compound-engineering-plugin` **#2137** (`05:01:30Z`): a review that suggested weakening a new security
  guard returned it as `gated_auto` in **3 of 6** runs, and the fix names the trap — owner `human` would *"hide it
  from the person who makes it"*.

Commit counts in the window (`since=2026-12-03T16:15:00Z`): `g-harness-evals` 21, `inspect_ai` 16, `gstack` 15,
`vercel-labs/skills` 13, `cursor/plugins` 12, `mattpocock/skills` 11, `gstack-evals` 7,
`compound-engineering-plugin` 6, `no-mistakes` 1, `amd/gaia` 43; **zero** in `anthropics/skills`,
`addyosmani/agent-skills`, `obra/superpowers`, `agent-hooks-protocol`, `harnesseval`, `asb-skills`, `evals-skills`.

## 1. Context folding: replacing old tool output with a note the agent can reopen held the pass rate and cut spend 27%

The question was whether OpenClaw's own compaction is the right way to survive a full context. 80 real SWE-rebench
issues, every request capped at **64,000 input tokens**, two models, 1,440 counted trials.

| Comparison | Pass rate | Difference (points) | Spend / trial | Cost / solved | Pairs / issues |
|---|---|---|---:|---:|---:|---:|
| Fold vs plain, both models (primary) | 44.5% vs 43.9% | **+0.7 [-3.0, +4.5]** | **0.73x [0.66, 0.80]** | 0.72x [0.63, 0.82] | 602 / 76 |
| Fold vs plain, Opus 5.5 | 49.9% vs 48.9% | +1.0 [-4.6, +6.7] | 0.79x [0.69, 0.89] | 0.78x [0.65, 0.93] | 298 / 76 |
| Fold vs plain, Sol | 39.1% vs 38.8% | +0.3 [-4.6, +5.6] | 0.67x [0.59, 0.76] | 0.67x [0.53, 0.82] | 304 / 76 |
| `context_compact` vs plain, Sol | 46.1% vs 38.2% | **+7.9 [+0.7, +15.8]** | 0.58x [0.48, 0.71] | 0.48x [0.36, 0.62] | 151 / 76 |

- **Fold** replaces finished tool output with a short labelled note (tool name, size, first and last lines) the
  agent reopens with `unfold(id)`. It fired on its own in **229 of 300** Opus and **204 of 304** Sol trials, and the
  agent reopened a note in **115** and **102** of them. Verdict **KEEP**: the pass-rate interval sits inside the
  preregistered 5-point margin, spend's whole interval is below 0.8x.
- **The context tool fired when offered**: Sol called `context_compact` in **136 of 142** trials that crossed 85% of
  the budget or saw the warning (**95.8%**, interval 91.1–98.0) against a 20% bar. On Opus it was **not tested**:
  OpenClaw `2026.11.12` gives the context engine neither the current turn nor a token budget on Opus's path, so the
  warning reached the model in **0 of 24** pilot trials.
- **OpenClaw's own compaction struggled at this budget**: across the two plain runs, **29** harness errors, **25**
  trials with at least one request over the budget, **2** failed compactions. Filed as needing an upstream report.
- **The evidence discipline is the part to copy.** Two shards' second-half spending limits ran out just before the
  end, so **12 Opus fold and 4 Sol context-tool trials never ran**. The preregistration says a run with missing
  trials gives **no decision**, so `results/analysis-as-preregistered/` reports none — and the fix is labelled
  **"The top-up (a post-data change)"**, with worst-case bounds run both ways (all 16 as fails: −0.2 and +6.6; all as
  passes: +1.8 and +9.2). Every reading gives the same three calls, and the spend calls hold **without the 16 at
  all**. The limit is stated too: *"every number here describes a deliberately squeezed 64K window"*.

**Does it apply here?** The mechanism is not ours to build — omp's compaction is the vendor's — but the *measurement*
has a direct local shape: how much tool output our own sessions push through context, and whether anything is
kept for reopening. **Files**: none (vendor runtime). **Instrument**: our sessions already spill oversized tool
output to `local://<N>.log` artifacts; counting spill files, bytes and re-reads per session is a `$0` census over
`~/.omp/agent/sessions/*/*.jsonl`. **Cost**: ~1 h, no model calls. The transferable rule for our briefs is the
preregistration's, not the fold's: a missing trial is **no decision**, never a pass.

## 2. Always-on engineer: the guard that stopped 104 runs reported the money it left unspent

`g-harness-evals` **#21** ran 12 consecutive real tickets per week-run, memory kept between tickets, codebase reset
to each ticket's base commit, 10 setups, and stopped at the 15-window half-way look.

| Configuration | Model (Harness) | Scored / 176 | Solved | Incomplete (lease stops) | Finished 12/12 | Cost / solved | vs plain |
|---|---|---:|---:|---:|---:|---:|---:|
| `cc-opus-plain` | Opus 5.5 (Claude Code) | 109 | 41 (37.6%) | 67 | 3 / 15 | $3.23 | 1.00x |
| `cc-opus-plain-told` | Opus 5.5 | 124 | 51 (41.1%) | 52 | 4 / 15 | $3.19 | 0.99x |
| `cc-opus-gbrain` | Opus 5.5 | 109 | 46 (42.2%) | 67 | 2 / 15 | **$2.75** | **0.85x** |
| `cc-opus-gstack` | Opus 5.5 | 106 | 45 (42.5%) | 70 (50) | 1 / 15 | $11.91 | 3.69x |
| `cc-opus-both` | Opus 5.5 | 126 | 53 (42.1%) | 50 | 5 / 15 | $9.82 | 3.04x |
| `cx-sol-plain` | GPT-6.2 Sol (Codex) | 148 | 57 (38.5%) | 28 | 10 / 15 | $1.68 | 1.00x |
| `cx-sol-gstack` | GPT-6.2 Sol | 88 | 37 (42.0%) | 88 (72) | 1 / 15 | $5.01 | 2.98x |
| `cx-sol-both` | GPT-6.2 Sol | 122 | 42 (34.4%) | 54 | 4 / 15 | $6.52 | 3.87x |

- Primary contrasts, `both` minus `plain`: Opus **+1.0 points [-5.9, +8.7]**, Holm p 0.810, at **3.04x** cost;
  Sol **−4.1 [-10.4, +1.4]**, t-test p 0.021 but Holm p 0.062, at **3.87x** — *"tripped the non-binding futility
  bound"*. Both trailed the better single tool.
- The one exploratory lead: **gbrain alone on Opus**, 42.2% against 37.6% (**+3.8 [-1.1, +9.9]**, p 0.098) at
  **0.85x** cost. Beside it sits the arm yesterday's `#13` predicts: **`cc-opus-plain-told` 41.1% at 0.99x** — a
  plain baseline *told* to keep notes recovers almost all of gbrain's lead for the price of plain.
- **The supply loss is a harness defect, and its numbers are the finding.** **79 of 150** week-runs *"tripped
  week-run leases early"* on **uncached worst-case** metering-proxy reservations, each with **$3.16 to $25.66
  unspent**; **25 of 150** hit prompt-size limits feeding **untruncated failing-test lists** (24 Linux
  `MAX_ARG_STRLEN` docker-exec errors, 1 QM HTTP 413). With 5 gbrain setup/sync stops that is **109 early stops**,
  *"truncated 72.7% of week-runs before ticket 12"*. The paired Opus coverage on late-week tickets 7–12 fell to
  **8 windows**.
- Activation and integrity were checked rather than assumed: every treatment activated its tool on 70.5–100% of
  graded tickets; **0** gstack/gbrain calls across **389** plain-baseline trajectories and 0 mentions in **13,257**
  captured proxy requests; summed trial spend matched ledger spend to **$0.000000** across 20 shards.

**Does it apply here?** Two ways, and the first is ours by name. **A budget guard that ends a run must report what
it left unspent** — otherwise the stop is indistinguishable from exhaustion, which is exactly our record:
**63 of 190** `iimage/logs/plan-*.log` carry `TIMEOUT:` and the driver writes `TIMEOUT: <id> after N minutes, <k>
commit(s) on the branch` (`scripts/run-plan.ps1:2144`) with no spent/unspent figure and no "did the work finish?"
answer. **Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (other repo — a row, not an edit here). **Instrument**:
parse the 190 logs for the four fields a stop must carry (minutes used, minutes refused, commits present, gate
state); today three are absent. **Cost**: ~30 min, no model calls. Second: the `plain-told` arm is the cheapest
replication of `03`'s notes result and it is on the same axis as our own `AGENTS.md` — a rule stated once, in the
file the session reads, with no tool.

## 3. `dtu-e2e` shelved: the baseline sat at the ceiling, and the skill arm lost on the same tasks

`gstack-evals` **#528** publishes a **shelving** finding, which is the stage-0 gate doing its job before a corpus
was funded.

- Plain Claude Opus 5.5, no skill pack, repository instruction files stripped, on four real multi-thousand-line
  SDK repos: **Axis 1 1.000 (24/24)**, **Axis 2 0.969 (31/32)**, **Axis 3 0.906 (29/32)**, **Axis 4 0.750
  (15/20)**, **`E_behavior` 0.875**, **combined 0.891**. All three headroom ceilings are `<0.75`, so Stage-0 is an
  official **FAIL** (exit 1, 0 infrastructure failures, 8 of 8 sessions hand-audited).
- The behaviour was unforced: **16 of 16** plain sessions wrote real loopback HTTP servers and spawned the service
  subprocess, in clean-room apps *and* in the open-source repos, with no README or `TASK.md` mentioning twins.
- The skill arm **trailed**: `gstack-dtu` scored **0.854** on `E_behavior`, **0.500** on `E_resilience`
  (**16/32** vs 29/32), **0.677** combined, while costing **1.18x** per session, running **1.17x** longer and taking
  **5.0 extra turns** (32.8 vs 27.8), with 1 session cap stop against 0. On the cleanest apples-to-apples repo
  (`real-ts-01-unleash`, zero cap stops, zero harness quirks) plain still won, **0.950 vs 0.888** at $1.87 vs $2.10.
- The companion `/review` check found both arms already catching **6 of 6** brittle-mock and twin-drift diffs and
  keeping **6 of 6** valid tests, so no review-specialist rewrite was needed either.
- Reopening conditions are recorded rather than left implicit, and the hand-audit produced **2 non-blocking harness
  and fixture defects** — one a cap stop before the manifest update, one a missing `contracts/` mount during
  transplant, plus a fault overlay that suppressed both arms equally.

**Does it apply here?** It is the missing section of the eval cell we have never written (`docs/EVAL-CELL.md` still
does not exist). The rule this run states plainly: **score the plain arm first, and if it is at the ceiling, do not
fund the comparison**. We have the opposite habit — a scan item proposes a gate or a skill, and the cheaper question
("does the runtime already do this?") is asked afterwards, if at all. **Files**: `docs/EVAL-CELL.md` (new), whose
first required row would be a Stage-0 baseline arm with a stated ceiling. **Instrument**: none runnable; the
transferable part is arithmetic. **Cost**: ~1 h to write the template.

## 4. `gstack` #5055: a 160-character description cap enforced by a test, and what our 61 measure

The description budget is now a ratchet in the product, not a style note:

- All **63** shipped skill descriptions fit **160 characters**; the catalog went **2,322 -> 2,176**
  token-equivalents (**9,288 -> 8,702 B**), Core-10 + upgrade **1,534 -> 1,469 B**, and
  `test/catalog-budget.test.ts` carries a **160-character per-skill limit** *"so future skills cannot regress
  startup catalog bloat"*. Fifteen descriptions were trimmed to get there.
- Same PR: `gstack-config set operational_learnings off` stops `~/.gstack` learning reads and writes while keeping
  explicit `/learn` entries, and fails closed when the config lookup fails — an opt-out that distinguishes
  *explicitly off* from *lookup failed*.

**Does it apply here?** The comparison is unwelcome and exact. Measured today with the checker's own frontmatter
parser (block scalars folded, `~/.omp/vendor` + `~/.omp/skills`): **61** files, **20,887** characters of
`description`, median **289**, **51 over 160**, **8 over 500**, **1 over 1024** (`claude-api`, 1,068). gstack's
entire 63-skill catalog is **8,702 B**, i.e. **42%** of our descriptions alone, with 2 more skills. **Files**:
`tools/check-skills-spec.py` (add a `--max-description` warning, never an error, so the spec gate keeps its meaning)
and one baseline line. **Instrument**: run the checker with the cap; today it must report **51**. **Cost**: ~1 h.

## 5. `inspect_ai` #6934, #6922, #6953: the choice you offer, the price you know, the answer that never came

- **#6934** (`2026-12-03T16:36:23Z`) completes #6932 from yesterday: every human approval answer is now validated
  against **the choices on the original request** before the tool call acts, and an answer the person was never
  offered blocks the call and is recorded — *"Sentinel records the request as unanswered, so the record reflects
  that the person never chose Reject."* Ten focused tests cover all three interfaces, dismissal and a stopped eval.
- **#6922** (`20:28:50Z`): under an active cost limit, a call to a model with **no cost data of its own** is refused
  before each provider attempt with `UnmeteredCallError`, naming the model and how to price it. The error is
  **not** a limit error — nothing is marked, a priced call under the same limit still runs, and it is never retried
  as a model attempt. Cache hits, cost-suspended calls (approval, review, sentinel monitors) and zero-cost models
  are not refused; role models no longer need a price at eval start, they fail per call.
- **#6953** (`2026-12-04T00:18:36Z`): an Anthropic **200 `text/event-stream` with no events** raised a bare
  `AssertionError` that was not retried, so the sample failed; it now raises `NoStreamDataError` and retries like
  the other providers. It was found by the offline provider suite (`#6950`), which marks the case a strict expected
  failure and requires whichever PR merges second to drop the marker.
- Neighbours: **#6949** adds the reported-usage check and a rejection label for cost limits, and **#6956** / **#6955**
  count the usage a Grok, Groq, Bedrock or Google stream reports **before** an error — a failed call's spend is now
  recorded rather than lost.

**Does it apply here?** #6934 is the third day of one defect: **the set of things you show and the set of things you
accept must be one list** (`03` §5's #6932, #2943's re-read, and now the approval path itself). #6922 is a different
and sharper shape for us: **a limit is only a limit over what it can price**. Our driver's budget is wall-clock, so
nothing in it is unpriced — the safe side by construction — but its gate's *time* is unpriced in the same way a
model without cost data is: `run-plan.ps1` spends a fixed 25 minutes per session with no per-task estimate, so a
task that needs 40 is censored and a task that needs 4 still pays 25. **Files**: none here; the row belongs to
`iimage`. **Instrument**: none runnable (paid providers). **Cost**: zero.

## 6. `mattpocock/skills` #1545 + #1539: a summary replaced the file, and a call in the wrong sentence never ran

Two two-line fixes, both measured, both self-limiting (*"Not yet tried on a real run"*):

- **#1545** (`15:16:48Z`): `prototype/SKILL.md` summarised each branch in one line, and *"agents built from that
  line without reading `UI.md` or `LOGIC.md`"*. Evidence: *"in #1541, none of three UI runs read `UI.md` in full,
  and only one produced the page with switchable variants."* The fix **deletes the summaries** so each branch reads
  only *"read `UI.md`"* — and deliberately leaves out the issue's extra instruction to read it in full, because
  *"with no summary to build from, it shouldn't be needed"*.
- **#1539** (`08:49:22Z`): the call to load `domain-modeling` *"sat in a later sentence about side effects, and the
  agent skipped it"*; moving it into the first step made both skills load together.

**Does it apply here?** Checked against our own carriers, and the answer differs by surface. Our `iimage` brief
carries `TITLE:` and `ACCEPTANCE:` copied out of the row and then says *"Read ... this row at `docs/rows/<id>.json`
first"* (`run-plan.ps1:1956-1989`) — a summary **plus** an instruction that the file is authoritative, which is the
inverse of #1545's defect. Our `harness-lab/notes/` has no summaries at all (**1** file, no `INDEX.md`). The
unmeasured half is drift: **190** briefs exist, each holding an `ACCEPTANCE:` copy of a row that may have moved.
**Files**: `iimage/scripts/run-plan.ps1` (other repo). **Instrument**: diff each brief's `ACCEPTANCE` line against
its row's `acceptance`; a non-zero count is #1545's shape with a citation instead of a paraphrase. **Cost**: ~30 min.

## 7. `compound-engineering-plugin` #2137: the decision routed to a person was hidden from that person

`ce-code-review` could suggest a fix that **weakens a security guard** the same change had just added, and return
it as `gated_auto` — ready for a caller to apply. Measured on both hosts, old text vs new: *"Full lite reviews on
Claude Code returned a loosening fix as `gated_auto` in 3 of 6 runs"*; the shorter routing probes had the right
class but the wrong owner, `human` in **8 of 8** lite and **5 of 7** merge runs — and because `lfg` copies only
unapplied **actionable** findings into the PR body, *"the PR reviewer would not see the decision"*. The fix makes
such a finding `manual`, owned by `downstream-resolver`, with `requires_verification: true`, and it states the
reason: *"The owner is not `human`, although a person decides ... `human` would hide it from the person who makes
it."* Fixes that **tighten** a check stay `gated_auto`; the depth gate did not reproduce (full chosen 6 of 6).

Also in the window: **#2096** adds an autonomous mode for a repository, **#2131** declares packs only under `uses:`
in `compound.yaml`, **#2125** finds Antigravity sessions and host stores, **#2136** recommends open review items
before `ce-work`.

**Does it apply here?** It is `30` §1's blast-radius question asked from the reporting side: a refusal or a decision
has a **place the person reads**, and routing it to a person is not the same as surfacing it. Checked: our three
`blocked` rows carry their reasons in `docs/PLAN.json` and `docs/RESUME.md` is one of five documents that names
"blocked" — so this is not currently an instance of the defect. Worth keeping as a rule for the gate we *don't* have:
a blocked row that only a ledger holds is a decision nobody reads. **Files**: none. **Instrument**: none. **Cost**:
zero.

## 8. Sweeps

- **`vercel-labs/skills` v1.10.1** (`2026-12-04T03:27:48Z`), 13 commits, all install-path correctness: Windows
  relative paths recognised as local sources (#2786), symlinks followed to other files of a cloned repo (#2936),
  fragment skill filters preserved on all Git URLs (#2435), bare domains routed to well-known discovery (#1432),
  missing agent dirs skipped (#2759), global readers shown their overwrites (#2788) and **the real copy destination
  shown in the installation summary** (#2487). The last two are the show-vs-do family again.
- **`garrytan/gstack`** 15 commits: v1.107.0.0 published `2026-12-03T21:05:26Z`; #5055 above; #5036 stops
  `/careful` prompting on safe scratch deletes through derived variables; #5064 fixes deterministic live-run scan
  order; #5048 keeps review temp files out of `.git`; #5046 marks browse tab-each and plain memory output as
  untrusted page content.
- **`gstack-evals`** 7 commits: #528 above; #523/#525 fix DTU Stage-0 `e2e_cmd` parsing, a proxy output cap, suite
  routing and Axis-2 oracles; #524/#527 add two Python and two TypeScript real-OSS fixtures; #526 moves CI to
  `ubuntu-latest` and cancels superseded sealed runs. Five of the seven are repairs to the harness whose benchmark
  was shelved the same morning.
- **`amd/gaia`** 43 commits, no release in window (newest v0.27.1, `2026-12-02T16:19:12Z`): memory reuse so a new
  chat's prompt stays cached (#5288), `memory forget --learned` (#9713), skill corrections saved in memory applied
  (#9801), argv-path lexing that matches `cmd` (#9845, #9841), and several guard tightenings (#9822, #9823, #9827).
  No title names a dated harness-improvement claim.
- **`cursor/plugins`** 12 commits: pstack **#1422** adds `/no-prose`, "eval playbook controls" and a `/reframe`
  recipe; the rest is catalogue churn (Scalable Capital, Capital One Shopping, BILL, Publer, Artlist). Plugin model
  unchanged; standing question 1 unchanged.
- **`kunchenguid/no-mistakes`** 1 commit: #1811 honours Git signing when rewriting agent commits.
- **`mattpocock/skills`** 11 commits: #1545/#1539 above; #1546 rewrites the PR body before marking it ready; #1547
  scopes the style guide to steering files; #1548 fetches a ticket's spec with the ticket; #1550 offers
  `GLOSSARY-MAP` by bounded context. Release still **v1.3.2** (`2026-10-29`).

## 9. People

One row read, one checked: **Simon Willison** (instruments) read; **Armin Ronacher** (checkability) checked.

**Simon Willison** — read, moved, **no instrument**. The feed's `updated` is `2026-12-03T23:59:21Z`; in-window
entries are "Creating tables and data entry in Datasette (Datasette Advent Day 3)" (`23:59:21Z`) and
`datasette-graphql 3.1a0` (`19:04:57Z`). The row's question — *any new instrument, a test or a trick that makes a
failure visible?* — is answered **no** for this window.

**Armin Ronacher** — **checked, nothing moved.** His feed's `updated` moved today at `06:09Z`, but there is no new
entry: the newest post is still *"Bob's Company"* (**2026-11-28**), which `30` read, and before it *"Abolish Lock
Poisoning"* (**2026-11-25**), read in `25`. A moved `updated` stamp is not a post — the same false positive `19`
and `20` recorded for this feed. The row's question is therefore answered as `30` left it, and the answer is worth
one line here because it bounds the day's other results: when the only check on agent output is a person reading
PRs, the loop's throughput is set by the reviewer — *"The skeleton crew that remained now spends their days
'reviewing' PRs sent by Bob and his clanker"*, *"engineers wake up to an avalanche of slop on Monday"* — and our
ledger counts model spend and wall time and **no review minutes at all**.

## 10. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | A gate must fail when it cannot see: empty repo **and** empty `notes/` both print green (`15`'s **nineteenth** day; new today: an empty `notes/` prints *nothing*, not even `ok`) | `tools/protocol-check.ps1` | `-Repo <%TEMP%>` and `-Repo<%TEMP% with empty notes/>` must exit non-zero; both exit **0** today, measured | ~1 h |
| 2 | Stop borrowing another project's interpreter: the gate runs `image-models-20261020/.venv/Scripts/python.exe` | `tools/protocol-check.ps1` | delete that venv (simulate: rename) and the gate's spec arm fails, taking the scan's own gate with it | ~10 min |
| 3 | A per-skill description cap with a ratchet (`gstack` #5055: 160 chars, 63 skills, 8,702 B) | `tools/check-skills-spec.py` (warning + `--max-description`) | run with the cap: **51** of **61** over 160, total **20,887** chars | ~1 h |
| 4 | Score the plain arm first, and do not fund a comparison at the ceiling (`gstack-evals` #528: 0.891 combined) | `docs/EVAL-CELL.md` (new) | the template's Stage-0 row is a baseline arm with a stated ceiling | ~1 h |
| 5 | A budget stop must report what it left unspent and whether the work finished (`g-harness-evals` #21: **79/150**, $3.16–$25.66 unspent) | `iimage/scripts/run-plan.ps1` (**other repo — a row**) | census of **190** `plan-*.log`, **63** with `TIMEOUT:`; today they carry minutes, commits, no spent/unspent | ~30 min |
| 6 | A missing trial is **no decision** (`g-harness-evals` context folding: 16 of 1,440 never ran) | `docs/EVAL-CELL.md` (same row as 4) | the template requires the as-preregistered reading beside any top-up | ~15 min |
| 7 | A review's own carrier can hide a decision from its owner (`CE` #2137: owner `human`, 8 of 8 runs) | `iimage/docs/CONCURRENCY.md` (**other repo**) | does every blocked row appear where a person reads, not only in the ledger? | ~20 min |

Items 1 and 2 were both measured today and both are about the same file; 3 is `03` item 4 with a number now attached
and an external ratchet to copy; 4/6 are the same unwritten file seen from two sides; 5 and 7 land in `iimage` and are
rows, not edits here.

Carried and not dropped: a malformed-frontmatter fixture for `tools/check-skills-spec.py` (`03` item 3,
`agent-skills` #812's comment-as-claim), the allowlist-expiry rule (`03` item 6), and a good/bad fixture pair
(`03` item 7).

## 11. Checked and nothing moved

- **Zero commits in the window**: `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`,
  `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
  `ai-evals-course/evals-skills`. `agent-hooks-protocol` has none since 2026-11-22, `harnesseval` since 2026-10-27,
  `asb-skills` since 2026-10-22, `evals-skills` since 2026-09-24.
- **Pins re-verified by `cd` + `git rev-parse`** (a `git -C <path>` invocation from this repo's cwd fails on these
  trees with *"cannot change to ...: No such file or directory"*, so a scan that used `-C` would silently record no
  pin at all — measured today, note it before trusting a pin column that reads empty): `agent-skills 1401c8b8`,
  `anthropic-skills 683bc88e`, `superpowers 8ca22dba`; all three trees `git status --porcelain` **empty** (zero
  local drift). Drift against upstream: **319** commits / 201 files, **7** / 137, **4** / 121.
- **`agentskills.io` specification**: re-read, unchanged — `description` *"Max 1024 characters"*, `name` 1–64,
  `compatibility` *"Max 500 characters"*, `allowed-tools` *"(Experimental)"*, no `triggers:` key. Our measured
  violations stand: 1 description over 1024, 1 name/directory mismatch, 3 bodies over 500 lines.
- **`martinfowler.com`**: feed `updated` still `2026-11-20T13:38:00-05:00` ("Fragments: November 20"). No
  in-window item.
- **`inspect_ai` releases**: newest still **0.3.294** (`2026-12-01T22:44:10Z`); 16 commits in the window are
  unreleased. `no-mistakes` still **v1.111.0**; `compound-engineering-plugin` still **v3.40.0**
  (`2026-11-30T22:58:34Z`).

## 12. Measured here today: the gate is green on nothing in a new way, and our descriptions are 2.4x gstack's whole catalog

Run in-window, on our own surfaces only. `iimage` was read, never written.

- **`tools/protocol-check.ps1` on this repository is still RED**: `FAIL note without a heading:
  2026-11-30-omp-prompt-loop-and-fleet.txt`, `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`,
  `protocol: 2 failure(s)`, exit **1**. `notes/` holds **1** file and no `INDEX.md`; the red is correct and belongs to
  whoever owns `notes/`, not to the scan.
- **`-Repo <empty %TEMP% dir>` prints three `ok` absence lines and `protocol: all checks passed`, exit 0** —
  nineteenth day of `15`'s finding, file unmoved since `4f7bed2` (2026-11-09).
- **New today: a repo with an empty `notes/` directory prints *nothing* for arm 1** — two `ok` lines (no spec
  checker, no dashboard) and `protocol: all checks passed`, exit **0**. The arm's `if ($files.Count -gt 0)` has no
  else, so its absence is silent rather than accepted. That is `15`'s disease one branch further in: three
  `Pass`-on-absence arms plus one *silent* absence.
- **The gate's interpreter is borrowed**: `$python = 'C:\Users\kevin\ai_bench\image-models-20261020\.venv\Scripts\python.exe'`
  (`tools/protocol-check.ps1:38`). `AGENTS.md` calls a `.venv` a regenerable dependency store that is never
  committed, so rebuilding that project's environment — or moving it — turns this repo's gate red with a message
  about the wrong project. Measured today: the path exists (274,712 B, mtime 2026-10-20).
- **`omp --version` is `omp/19.4.2`** (19.4.1 on `03`). `~/.omp/agent/hooks` and `~/.omp/agent/extensions` still do
  not exist — **zero** hooks, **zero** extensions.
- **Vendor tree**: **60** `SKILL.md` + **1** in `~/.omp/skills` = **61** checked by the checker. Descriptions, block
  scalars folded by the checker's own parser: **20,887** chars total, median **289**, max **1,068** (`claude-api`),
  **51** over 160, **8** over 500, **1** over 1024. **0** carry `triggers:`; one duplicate `name:`
  (`test-driven-development`).
- **A number that does not explain itself**: `~/.omp/agent/skill-descriptions.db` holds **45** rows totalling
  **3,435** chars, max **106**. Whether those are our vendored descriptions in some truncated form or a separate
  index is **not determined** — the 1,068-char `claude-api` description has no counterpart row — so this is recorded
  as a lead for the context-bill item, not as a claim.
- **Always-loaded surface unchanged**: `AGENTS.md` **478 lines / 33,237 bytes** (identical to `03`).
- **`iimage` read only**: `scripts/run-plan.ps1` head **`f4fb05f`** (2026-12-03, `0.212.1`) — *"A task tree that
  git worktree remove deregisters is cleared, junction or not"*; `docs/PLAN.json` **177** tasks, **174** `done`,
  **3** `blocked`, **46** with `verified_commit`, **82** with `minutes`; `docs/rows/` **177** files; `logs/`
  **190** `plan-*.log`, **63** with `TIMEOUT:`. The brief builder at `:1956` copies `TITLE:` and `ACCEPTANCE:` and
  then names the row file as authoritative; the timeout line is `:2144`, the non-timeout return
  `"session exited $($process.ExitCode)"` at `:2152`, and the driver still passes its prompt as `@file` (`:1993`),
  which is why `gaia` #8424's `MAX_ARG_STRLEN` failure shape does not apply to our briefs.
- **`image-models-20261020` and `local-llm-lab` were not re-read today**; no claim is made about either.

Token figures are approximate (chars/4) and are labelled as such wherever they appear; byte and char counts are exact.
