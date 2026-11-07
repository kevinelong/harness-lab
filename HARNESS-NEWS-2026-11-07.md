# HARNESS-NEWS-2026-11-07 — yesterday's headline was the README, not the report

**Scanned 2026-11-07, 08:18 PST.** Reading only: no clones, installs, builds, no third-party code run, no inference.
Local commands run today: our own `tools/check-skills-spec.py`, `omp --version`, `omp read omp://hooks.md`,
`omp read omp://skills.md`, `omp read omp://compaction.md`, `omp plugin list`, and `ls`/`head`/`grep` over our own
vendored tree. Nothing was fetched into a worktree; the large documents were read over HTTP, and the one file that had to be
fetched with `curl` (`harnesseval`'s `REPORT.md`, 193 KB) sits in `%TEMP%`, outside this repository.

Previous: `06` (seed), `06b` (our pin's upstream), `06c` (Torres), `06d` (harnesseval). This scan re-read the queue entries
`06d` left unread and both people that were still unread, and it found three things that matter more than any new repo:
**a correction to our own last report**, **a licence change that deletes a rule from `AGENTS.md`**, and **a bug in the
instrument `06d` asked for and we wrote**.

## 1. Correction: `06d`'s negative result came from `harnesseval`'s README, and the report disagrees with it

`06d` §2 reported: *heavy frameworks buy hidden-gold coverage at 7–9× cost and 4–7× hallucination; a single engineered
prompt wins recall-per-dollar; cost-efficiency (H1) is refuted.* Every one of those numbers is in
https://github.com/dsifry/harnesseval's **README** (read again today), lines 69–85. The repository's **report**, which the
README links as "the current report", says something materially different. Read today:
https://raw.githubusercontent.com/dsifry/harnesseval/main/REPORT.md — titled *"September 2026"*, footer
*"corrected report revision 2026-09-18"*, with a further *"Correction 2026-10-26 (Codex reasoning tokens)"*. Its own
history is explicit: *"This report supersedes the August 2026 experiment (`archive/report-2026-08-26-batch083.md`), which
scored the same frameworks against human labels only; what is new here is executed, audited hidden-gold ground truth and
per-review metered cost."*

The README's numbers are the **August 0.8.2 matrix**, scored against human labels. The report's numbers are the
**September campaign**: 2,416 healthy runs, 66 of 72 model×framework×effort cells, six severity-selected PRs from two
codebases, 147-bug true golden set.

| what `06d` said, from the README | what the report says (revision 2026-09-18 / correction 2026-10-26) |
|---|---|
| vanilla precision **0.71**, ~$0.31/cell | not the headline any more; precision is *"instrument-sensitive"* — the legacy v1 binary instrument **over-counted hallucinations massively** (opus-5 vanilla low: adjP v1 **0.50 → 0.90** under re-adjudication, 28→3 hallucinations; fable vanilla low 0.46→0.82, 37→7), which is why v1 cells are excluded from headline comparisons |
| harnesses cost **7–9×**, 4–7× more hallucinations, recall 0.48 vs 0.27–0.33 precision | harnesses raise true-gold recall over **the same model's** vanilla prompt in **39/42** matched comparisons, **mean Δrecall +0.135**, peak-recall ratio **1.63×**. Cost of that: **10–20× tokens, roughly 3–5× dollars**; median token multiple **10.1×**; cost multiples **0.7×–20×**; resolved positive 17/42, negative in 2 (sonnet CE high, terra CE high), **unresolved in 23** |
| "cost-efficiency (H1) is refuted", harnesses "10–40× more expensive" | the report's **cost headline is the opposite inversion**: running a harness on an open-weight model costs less than a frontier model run once. Per distinct true bug: glm-flash·MRV·low **$0.0020**, glm-vis·MRV·low **$0.0185**, opus·CE·low **$0.272**, fable·vanilla·high **$0.152** |
| — | highest-recall cell is **opus·CE·medium**, 88 of 147 true bugs; the union of all complete configurations covers **140/147**, leaving 7 unfound |

So the decision `06d` argued for ("do not adopt a review harness; one engineered prompt dominates") is not what the
current report supports. What it supports is **cell selection**: harnesses find more real bugs and are the only thing that
finds the hidden gold (105 test-validated defects), the multiple is a property of the model's *price* rather than the
harness design, and the practical move is a cheap open-weight harness cell for discovery and a strong cell for adjudication.

Two methodology notes worth keeping, from the report's own caveats: *"one run per cell per PR (intervals cover PR sampling
only); … repeat-run variance is not measured"* and *"Read the intervals, not the rankings."* And a self-audit that is
exactly `skill://lab-evidence-discipline`'s rule: the 2026-09-18 edition **withdrew 3 defect demonstrations** whose tests
did not support the claim and merged 2 duplicates; the 2026-10-26 edition corrected Codex cost figures because Codex
`output_tokens` already includes reasoning (`vanilla −2.1% to −25.9%; harnesses −0.2% to −5.4%` cost change, quality
metrics unchanged).

**Does it apply here?** Yes, as a repair to our own record rather than to code. `06d` was published 2026-11-06 and is
wrong on its headline; the honest fix is a dated correction pointing at the report, not a rewrite (see the correction
appended to `06d` this turn). The rule it teaches is the one this repo lacks: **a README is a summary with its own
staleness; quote the report it summarises, and quote the report's revision date.** That is now rule 6 in `README.md`.

- **Which file changes:** `HARNESS-NEWS-2026-11-06d.md` (appended correction, original text untouched), `README.md` (rule 6).
- **What an instrument would test it:** nothing new — `tools/verify-scan.ps1` already refuses a stale same-day report;
  what it cannot check is whether a claim's source was the primary document. Cost: none, it is a reading rule.
- **Cost of the miss:** one scan's headline, one report in the record, and anyone acting on it would have skipped
  harness-based review for the wrong reason.

## 2. The four document skills are now Apache 2.0 — and a paragraph in `AGENTS.md` is now false

`anthropics/skills` commit **`2c5958e` "Move Office skills to the Apache 2.0 license" (#2146), 2026-11-06T22:32:28Z**
(read today). Nine files: the README's sentence *"These are source-available, not open source"* becomes *"These are also
open source (Apache 2.0)"*; `skills/{docx,pdf,pptx,xlsx}/LICENSE.txt` each swap a 30-line proprietary notice (no
extraction, no derivative works, no distribution) for the 202-line Apache-2.0 text; and the frontmatter changes from
`license: Proprietary. LICENSE.txt has complete terms` to `license: Complete terms in LICENSE.txt`.

`AGENTS.md` (this box's, versioned at `omp-config`) states: *"Most are Apache-2.0; the four document skills are
source-available only, so do not redistribute them."* As of 2026-11-06 that constraint is gone at the source. Our
**vendored copy is stale on exactly that point** — measured today in `~/.omp/vendor/anthropic-skills`:

```
skills/docx/LICENSE.txt   -> "© 2025 Anthropic, PBC. All rights reserved."  (pre-change text)
skills/{docx,pdf,pptx,xlsx}/SKILL.md -> license: Proprietary. LICENSE.txt has complete terms
```

Our pin is `683bc88e` (2026-10-05). Between it and `2c5958e` there are now **four** commits, all dated:
`dbd4588` (2026-10-09, dynamic workflows + four quickstarts), `9d63080` (2026-10-09, Haiku 5.5 / Managed Agents),
`ca45fc4` (2026-10-28, `mcp-builder` teaches MCP TS SDK v2), `2c5958e` (2026-11-06, the relicence). `06d` reported three;
the relicence is the fourth and the only one that changes a **rule** rather than content.

**Does it apply here?** Yes, twice. (a) The licensing paragraph in `AGENTS.md` is now wrong and would stop us from
publishing anything that bundles the document skills; it also interacts with the FSL house rule — a *public* repo of ours
carrying Apache-2.0 third-party material needs the notice to say which parts are not ours. (b) The pin should move for
content too: `ca45fc4` changes `mcp-builder`, which is one of the 19 we vendor.

- **Which files change:** `C:/Users/kevin/.omp/agent/AGENTS.md` (licensing paragraph), the vendor pin (a pull, then
  `sync.ps1 capture` for the config repo). The scan may not edit either; both are tasks.
- **Instrument:** `tools/check-skills-spec.py` (it reads the `license` field the spec defines) plus a licence diff over the
  vendored tree. Cost: one `git -C ~/.omp/vendor/anthropic-skills log` and a four-file diff; no model calls.

## 3. `obra/superpowers` v7.0.2 and a 16-harness matrix — with the compaction bootstrap written down

Latest commit **`22f0b46` "Release v7.0.2: brainstorming tuning, harness bootstrap fixes, SDD helper fixes" (#2657),
2026-11-03T22:17:07Z**; the release before it, **v7.0.1 (2026-10-21)**, was titled *"skills that better survive
compaction"*. Nothing since 2026-11-03.

The README (read today) now lists **16 install targets** — Claude Code, Antigravity, Codex App, Codex CLI, Cursor, Devin
CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent,
Muse. **omp is not one of them**, and CE's omp target (reported `06d` §3) remains the only pack that treats our harness as
a first-class host.

The mechanism is the interesting part, because it is written down explicitly:

- Pi: the package *"injects the `using-superpowers` bootstrap at session startup **and again after compaction**"*.
- Muse: the bootstrap is injected *"via the native `SessionStart` hook alongside Claude Code, Codex, Cursor, Gemini, Pi, and the rest"*.
- Hermes, the counter-example: *"Hermes has no post-compaction hook, so a very long session that compacts over its first
  turn loses the bootstrap — start a fresh session if skills stop triggering."*

That is standing question 1 answered by someone else's bug report: a skill pack whose entry point is an **injected message**
is fragile across compaction, because the message lives in history and history is what compaction summarises away. A pack
whose entry point is **system-prompt metadata** is not.

Measured on our side today (`omp v18.16.0`), rather than assumed:

| question | evidence |
|---|---|
| does omp have the events a post-compaction bootstrap needs? | `omp read omp://hooks.md` lists `session_start`, `session_before_compact` → `{cancel, compaction}`, `session.compacting` → `{context, prompt, preserveData}`, `session_compact`, `auto_compaction_start/end`, and `before_agent_start` → `{message}`; handlers can call `pi.sendMessage(...)` |
| is our skills entry point history or system prompt? | `omp read omp://skills.md`: skills are *"exposed to the model as: lightweight metadata in the system prompt (name + description)"*, and system-prompt construction uses the discovered skills. System prompt is rebuilt per request, not summarised away |
| does pruning eat skill text? | `omp read omp://compaction.md`: *"Never prune `skill` tool results, `read` results of `skill://` paths, or reads of the active plan reference file"* |

**Does it apply here?** Yes, as a negative result we can state with evidence: our packs do not need superpowers' repair,
because our discovery tier lives in the system prompt. What we *do* lack is anything that re-asserts the **task brief**
after compaction — a plan driver's worker that compacts mid-task keeps the skill index and loses the instruction, which is
the mirror image of superpowers' bug.

- **Which file changes:** `run-plan.ps1` only if we want a `session_compact` re-assertion of the task brief
  (`before_agent_start` returning a message is the cheapest surface, measured above). No vendored-tree change.
- **Instrument + cost:** a read-only check over one compacted session file: after `session_compact`, is the task brief
  present in the next request? One session file, no inference. (We already have one compacted session — `AGENTS.md`
  records a compaction on 2026-10-19.)

## 4. `prime-radiant-inc/superpowers-evals` (`quorum`): the behavioural eval lab `06d` item 5 asked for, with the control arm named

New to the queue. https://github.com/prime-radiant-inc/superpowers-evals (README read today; repo has no date in the
README — the dated facts are superpowers v7.0.2's release note of 2026-11-03 pointing at it, and its own commit history,
which I did not read). Self-description: *"not a generic benchmark suite … an eval lab for workflow compliance: skill
triggering, worktree behavior, subagent coordination, verification reflexes, review quality, and cost-shaping patterns."*

Four design decisions are worth lifting even though we will never run it:

1. **Paired arms with a named control.** *"compares each pinned Superpowers treatment arm with a stock arm that sets
   `superpowers: none` while retaining the same harness, model credential, effort and evaluator configuration."* That is the
   1-task×2-configuration cell `06d` proposed, with the control made explicit — and it is the same confound CE fixed in
   `skill-eval-cell: keep the operator's own instructions out of eval runs` (#2011, 2026-11-05), solved structurally.
2. **Isolation by `HOME`, not by ask.** Each agent's `HOME`, `XDG_*` and `TMPDIR` are pinned to a throwaway `<run>/home`
   so it *"never sees the host's real `~/.claude`, `~/.codex`, … installed plugins, or prior sessions"*. Sessions and
   operator state cannot leak into a cell. It is also honest about the limit: *"That narrows the blast radius but is not a
   sandbox."*
3. **Author ≠ assessor, and completion ≠ pass.** A conversation scenario scripts a user role; *"Quorum keeps the criteria
   private and starts a fresh assessor role after capture and independent checks. A delivered answer or refusal completes
   the conversation, even when it is wrong."* Two separate facts, recorded separately.
4. **Cost is a first-class output and missing cost is retained, not zeroed:** `campaign costs … --json`, and *"costs retain
   missing/unpriced coverage rather than stopping on a dollar threshold."*

**Does it apply here?** As design, not dependency. It needs a Linux appliance container, per-agent credentials and an
`evals-appliance` controller; this box runs one inference workload and one agent at a time and has no Docker (`AGENTS.md`,
2026-10-06). The transferable pieces are the **control arm** and the **isolation** — both are cheap for us in a
two-session cell, and both are what would make such a cell's result trustworthy.

- **Which file changes:** nothing today. If we ever test a skill for effect, the eval definition belongs beside
  `run-plan.ps1`, not inside the pack.
- **Cost if we did a minimal version:** two sessions of inference (with/without skill), graded by a script, operator
  instructions removed from both arms. Needs a lab slot and the memory gates.

## 5. `kunchenguid/no-mistakes`: a gate between work and publication, with identity and provenance as first-class

Read today: README (undated) plus the commit feed, latest **`823a4ee` "fix(pipeline): preserve submitter identity in
pipeline commits" (#1728), 2026-11-07T01:46:45Z** — inside this scan's window. It is a local git remote
(`git push no-mistakes`) that runs a pipeline in a disposable worktree — *"review → test → docs → lint → push → PR → CI"* —
and forwards the branch to the real remote **only after every check is green**.

What it does that our driver does not:

| its rule | ours today |
|---|---|
| every step *"either passes on its own or stops with a finding"*, and findings are **classified**: safe mechanical fixes applied automatically, anything touching intent escalated to approve / fix / skip | `run-plan.ps1` gates on the suite; a failure ends the task. No finding object, no class |
| a CI repair is published *"only when it can prove the repair builds on the head you already reviewed"*, else it goes back through review; merge-conflict repairs always take that safer route | we have a merge-equivalence gate, but not a rule that an automated repair must prove its base |
| `ci.revalidate_repairs: true` makes every CI repair re-reviewed *"at the cost of another full pass"* | no such option; cost is not exposed as a knob |
| every commit in its own history opens with `test(…): reproduce <the bug>` lines before the fix; bot edits are labelled `no-mistakes(review)` / `(document)` / `(test)` / `(ci)` | our plan commits carry one message; a pipeline-authored edit is indistinguishable from a worker's |
| #1730 (2026-11-06T18:13Z) *"reserve publication for declared external gates"*; #1729 *"read-only JSON export of stored run facts"* | `PLAN.json` is the ledger; there is no read-only export of run facts for a second reader |

**Does it apply here?** Yes — this is `06d` shortlist item 2 (findings never re-enter the loop) with a worked shape: a
**finding object with a class**, and a **provenance rule for automated repairs**. It also independently validates the
"ids for entities, names for display" rule in `AGENTS.md`: #1728 exists because pipeline corrections were being committed
under the wrong identity, and #1722 binds a PR to *"the successfully pushed commit"* rather than to a branch name.

- **Which file changes:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` (a finding class + a repair-provenance check), and
  `PLAN.json`'s schema if findings are recorded.
- **Instrument + cost:** the suite gate already exists; the new rule is testable by a replay of one failed task with a
  seeded failing test — one run, no inference.

## 6. `mattpocock/skills` moved: a `retro` that edits the harness, an in-progress tier, and a two-axis skill taxonomy

Latest commit **`4ae2317` (#1316), 2026-10-31T14:23:30Z**. Dated items from the commit feed (2026-10-19 → 2026-10-31):

| date | commit | the rule it states |
|---|---|---|
| 2026-10-19 | #1304 *"chief-of-staff: keep memory in a dated, commit-cited wiki"* | agent memory is a wiki where every entry cites a commit |
| 2026-10-29 | #1341 *"Start subagents with a fresh context window, not a fork"* | *"Some Codex models fork the parent conversation when spawning a subagent, which inherits its context and defeats the point of a subagent"* |
| 2026-10-29 | #1342 *"implement-spec: a fresh implementer subagent per ticket"*, plus *"a fresh merger subagent per merge"* | one worker per ticket, one merger per merge — one writer per unit |
| 2026-10-31 | #1363 *"retro every large subagent run and act on the findings"*, *"retro a one-in-five sample of subagent sessions"* | the steering loop, sampled and scheduled |
| 2026-10-31 | #1316 | a `skills/in-progress/…` tier for skills not yet shipped, with `RUNNERS.md`, `GIT-HOSTS.md`, `TICKET-TRACKERS.md` companions |

The README's taxonomy is the part I would steal: skills split on **who can invoke them** — *user-invoked* (reachable only
by typing, job is to orchestrate) vs *model-invoked* (the agent may reach for it, holds the reusable discipline) — with the
invariant *"A user-invoked skill may invoke model-invoked skills, but never another user-invoked one."* Our 25 engineering
skills have no such axis, so every one of them is offered to the model at the discovery tier whether or not it should be
automatic.

**Does it apply here?** Yes, cheaply. `retro` ("suggest improvements to the coding agent's environment — navigation,
automated checks, coding standards, steering files, tooling — after a session, most severe first") is Böckeler's steering
loop (§7) as an artefact, and it is the only item in any pack that turns a run into a harness edit. The user/model-invoked
axis is a one-field change to our own skills, and it is exactly the `discovery tier` cost our spec check measures.

- **Which file changes:** `~/.omp/skills` (or a copy under `harness-lab`) for a `retro` skill; a `metadata` field on our
  skills for the invocation axis. Both are writes outside this repo — tasks, not edits from here.

## 7. Birgitta Böckeler (people, read 1 of 2): guides and sensors, and one measured trap that is ours

Two dated articles, both read today:

- **"Harness engineering for coding agent users", martinfowler.com, 02 April 2026.** The mental model: **guides**
  (feedforward — anticipate and prevent) and **sensors** (feedback — let the agent self-correct), each **computational**
  (deterministic, cheap, every change) or **inferential** (semantic, slow, probabilistic). Three regulation categories —
  maintainability, architecture fitness, behaviour — with behaviour explicitly unsolved. Plus the question our harness has
  never asked: *"If sensors never fire, is that a sign of high quality or inadequate detection mechanisms? We need a way to
  evaluate harness coverage and quality similar to what code coverage and mutation testing do for tests."*
- **"Maintainability sensors for coding agents", martinfowler.com, 27 May 2026.** The follow-up experiment, with
  observations rather than proposals. The ones that land on us:
  - *"a good kind of prompt injection"* — custom linter messages that carry **self-correction guidance** changed agent
    behaviour; the one rule family she left without guidance (cyclomatic complexity) is exactly the one where the agent
    systematically took the easy way out and raised the threshold.
  - Letting the agent **raise a threshold slightly** instead of suppressing a warning *"doesn't suppress the threshold
    forever … Constraints are preserved without forcing a binary suppress-or-comply choice."* AI's suppressions and
    threshold changes were *"a good point to start my code review"*.
  - `dependency-cruiser` layer rules were *"quite a useful replacement for describing code structure in a markdown guide"* —
    and the agent self-corrected against them.
  - Coupling data **alone** was *"lackluster"* for an LLM (it called an intentional DI factory a defect, and a shared
    `zod` schema a "god module"). Deterministic data grounded the report but added no findings the modularity skills
    missed.
  - An inferential analysis **run twice** surfaced *"yet another issue that the first run did not find"* — so one LLM
    review pass is not a measurement.
  - The failure mode of too many sensors: *"feedback overload for the agent, sending it into a spiral of over-engineered
    refactorings."*

**Does it apply here?** Yes, and it names a defect in our gates that no repo release would have told us. Our gates are all
**computational sensors with binary outcomes**: `ux_timing` budgets, the merge-equivalence gate, the suite gate. When one
fires, the message says *which budget failed*, not *what to do about it* — the exact condition under which her agent
learned to raise the threshold instead of fixing the code. And our ledger records that a gate failed but not what the
sensor's advice was.

- **Which file changes:** the gate's message text in `run-plan.ps1`; `C:/Users/kevin/ai_bench/image-models-20261020/INSTRUMENTS.md`
  (the budget table) if the guidance lives with the instrument.
- **Instrument + cost:** `perf_report.py` / `merge_equivalence.py` already produce the numbers; the change is the wording
  and a recorded "threshold raised with reason" path. No model calls. The sensor-coverage audit is a query over
  `PLAN.json`: which gates have ever fired, and which have never fired (her open question, answerable from our own data).

## 8. Jason Cohen (people, read 2 of 2): the PM answer is a calculator, not a metric vocabulary

Read today: `asmartbear/asb-skills` README + `BACKLOG.md`, latest commit **`fe5c300` 2026-10-22T03:43:01Z**. The row's
question was *what does he say about tooling that hides its own cost?* — **no post of his on that subject was read**, so
this is an artefact finding, not a position: what the repository shows is that his frameworks ship as **skills that
compute**, not skills that advise. From the backlog, verbatim in shape: *"Compute the fully-loaded cost per free user
(infra + support + the founder's own time), turn it into an effective per-user price, net out freemium's indirect
benefits, and compare its ROI against the user's other acquisition channels"*; and *"Compute the hard cap on company size
that churn imposes … and rank the levers by how much ceiling each one buys."*

Two harness facts from the same repo:

- It is a **skill distribution** case, not a pack: canonical single files at `.claude/skills/asb-<name>/SKILL.md`, served
  unchanged to the website, the ZIP, the CLI and the plugin marketplace — *"No build step, no generated copies."*
- Dev-only skills sit in `dev-skills/<name>/` and are excluded from distribution **structurally** — *"the skills CLI
  doesn't follow symlinks, and their frontmatter carries `metadata.internal: true`"*. That is the mechanism our vendored
  packs lack: `anthropic-skills/template/` and the unregistered `superpowers` pack are both "dev-only material shipped
  where an agent will load it" (§9 of `06d`).
- It practises what it ships: the 2026-10-04 commit *"Tighten who-me and voters (~15% shorter) without losing behavior"*
  says *"Simulated A/B runs against d6f1958 then exposed small weaknesses"* — a skill author running paired arms, and
  finding that a shorter skill changed behaviour.

**Does it apply here?** As the answer to `06c`'s missing metric, inverted: our driver hides cost because nothing computes
it, and the fix is a calculator over our own ledger (cost per task, per closed outcome), not a borrowed vocabulary. Second
finding: `metadata.internal: true` is a four-word fix for the "dev-only skill shipped" class of violation.

- **Which file changes:** nothing now; a cost-per-outcome calculator would sit beside `run-plan.ps1` and read `PLAN.json`.
- **Cost:** an afternoon over the ledger, no model calls — same shape as `06d` item 4.

## 9. Our own instrument had a bug, and it was hiding the violation we already knew about

`06d`'s shortlist item 1 was *"write the spec conformance check"*. It exists: `tools/check-skills-spec.py`. Run today
before any edit:

```
checked 61 SKILL.md files
errors=1 warnings=3
  anthropic-skills\template\SKILL.md: name 'template-skill' != directory 'template'
  …
```

`06d` had measured `claude-api`'s description at **1074 chars**, over the 1024 limit. The checker did not report it,
because its frontmatter parser was a per-line `k: v` split and the description is a **block scalar**:

```yaml
description: |-
  Reference for the Claude API … (10 indented lines)
```

The parser read the value as `|-` — 2 characters — and passed it. Fixed today (`front_matter` now folds `|`, `|-`, `|+`,
`>`, `>-`, `>+` per YAML rules, dedenting by the block's own indent). Re-run after the fix:

```
errors=2 warnings=3
  anthropic-skills\skills\claude-api\SKILL.md: description 1068 > 1024
  anthropic-skills\template\SKILL.md: name 'template-skill' != directory 'template'
  anthropic-skills\skills\claude-api\SKILL.md: body 605 lines (spec recommends under 500)
  superpowers\skills\subagent-driven-development\SKILL.md: body 568 lines
  superpowers\skills\writing-skills\SKILL.md: body 681 lines
```

Now it reproduces the hand measurement exactly — body **605 lines**, matching `06d` — with one correction of basis: the
description's **value** is 1068 characters; `06d`'s 1074 was the raw span including the `|-` marker and line separators.
Both are over 1024, so the violation stands, and the number in `06d` was 6 characters high by basis, not by fact.

Two lessons, both worth more than the fix. **A conformance checker is a sensor, and an untested sensor reads green**:
nothing in the tool's own output distinguished "no violations" from "did not parse". And **the violation it missed was the
one we had already measured by hand** — so the instrument was never validated against a known-positive. The publishable
form of that rule: a checker ships with one known-bad fixture it must still catch.

No new violations appeared: the block-scalar fix surfaces exactly one description in 61 files, so the vendored packs are
otherwise description-length clean.

## 10. Ranked shortlist (7)

1. **Move the Anthropic pin to `2c5958e` and fix the licensing paragraph.** Four commits, one of which (`ca45fc4`,
   `mcp-builder` → MCP TS SDK v2) changes a skill we vendor, one of which (`2c5958e`, 2026-11-06) deletes a restriction
   `AGENTS.md` still asserts. *Why first:* a dated licence fact that makes a written rule false, fixable in one pull plus
   one paragraph, and it unblocks redistribution of the document skills.
2. **Give the gates self-correction guidance, and a legal way to raise a threshold.** Böckeler's measured finding
   (2026-05-27): guidance text in a sensor message changes agent behaviour, and the un-guided rule is the one the agent
   gamed. Ours have no guidance and no "raised with reason" path. *Why second:* no inference, touches the files that decide
   every other task's quality, and it is the difference between a gate that teaches and a gate that only rejects.
3. **Correct the record and read reports, not READMEs.** `06d`'s §2 headline came from `harnesseval`'s README; the report
   says the opposite direction (39/42 recall gains; open-weight harness beats frontier one-shot per bug). The correction is
   appended to `06d` today; the durable part is rule 6 in `README.md`. *Why third:* a published claim in this repo is
   wrong, and the same mistake will recur on every repo whose README trails its report.
4. **Classify findings in the driver, and require provenance for automated repairs.** `no-mistakes` (commits
   2026-11-06/07) splits findings into auto-fix and ask-user, and publishes a repair only when it can prove the repair
   builds on the reviewed head. Our loop merges as soon as the suite is green. *Cost:* one rule plus a finding field in
   `run-plan.ps1`; testable by replaying one failed task.
5. **Audit sensor coverage from our own ledger.** Böckeler's open question — *if sensors never fire, is that quality or
   inadequate detection?* — is answerable with `PLAN.json`: count tasks per gate, list gates that have never fired. *Cost:*
   a query, no inference. It also tells us whether the merge-equivalence gate is load-bearing or decorative.
6. **Add a `retro` that edits the harness, and make our skills say who may invoke them.** `mattpocock/skills` ships the
   first (2026-10-31, *"retro every large subagent run and act on the findings"*, *"a one-in-five sample of subagent
   sessions"*); the README's user-invoked/model-invoked axis is one metadata field and shrinks the discovery tier we pay on
   every session. *Cost:* one skill file and one field; no inference to write it, one session to prove it fires.
7. **Assert what survives compaction.** We now have measured evidence that the skills index lives in the system prompt
   and skill reads are never pruned (`omp read omp://skills.md`, `omp://compaction.md`), while a task brief injected as a
   message does not survive. Check one compacted session: is the brief re-sent after `session_compact`? *Cost:* one session
   file, no inference. This is the only item that answers "does the worker still know what it was told" with a measurement.

**Deferred, deliberately:** installing anything new (CE, `superpowers`, `no-mistakes`, `quorum`). Each changes the harness
mid-scan, `quorum` needs Docker and a Linux appliance, and `no-mistakes`/CE both presuppose a review stage our driver does
not have yet — item 4 first, then a pack.

## 11. Checked and nothing moved

- **`EveryInc/compound-engineering-plugin`** — no release after **v3.36.1 (2026-11-06T05:33:23Z)**; the feed was read
  today and `06d`'s §1 stands.
- **`addyosmani/agent-skills`** — latest commit still **`301b02b1` (2026-11-01T19:24:49Z)**; the 803-commits-behind figure
  from `06b` is not re-counted (it would need a clone) and no new claim contradicts it.
- **`agentskills.io` specification** — re-read today; identical rules (name ≤64 and must match the directory, description
  1–1024, `compatibility` ≤500, `license` optional, body *"under 500 lines"* a recommendation, progressive disclosure
  ≈100 tokens of metadata at startup). The page is **still undated**; no changelog link. Nothing moved.
- **`dsifry/harnesseval`** — no commit after **2026-10-27T02:03:38Z**; today's movement is the README/report divergence,
  not new work.
- **`anthropics/skills`** — the only movement is `2c5958e`; `mcp-builder`, `claude-api` and the Office skills' bodies are
  otherwise unchanged since our pin.
- **`obra/superpowers`** — nothing after **2026-11-03T22:17:07Z**; the pack stays unregistered here (subagent dispatch,
  and `writing-skills/SKILL.md` is 681 lines, still the largest we vendor).
- **`omp` 18.16.0** — `omp plugin list` → `No plugins installed`; no marketplace drift to report, and the `--hook`/`--extension`
  surface documented in `omp://hooks.md` plus `omp://extensions.md` is the extension point we would use before any plugin.
- **Still unread, queue intact:** `cursor/plugins` → `pstack`, `garrytan/gstack`,
  `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`, `inspect` (installed in WSL, never
  read), `smevals` (read only through Simon Willison's 2026-07-31 entry).
- **People not yet read:** Armin Ronacher, Simon Willison (re-read pending), Gergely Orosz, Kent Beck, swyx, Marty Cagan,
  Lenny Rachitsky, Shreyas Doshi, Itamar Gilad, Reforge/Brian Balfour.

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `obra/superpowers` | read — v7.0.2 (2026-11-03), 16 harness targets, post-compaction bootstrap named and its failure mode on Hermes; omp is not supported |
| `mattpocock/skills` | read — user-invoked/model-invoked axis, `retro`, in-progress tier; commits to 2026-10-31 |
| `kunchenguid/no-mistakes` | read — gate with classified findings, repair provenance, identity-bound commits; commits to 2026-11-07 |
| `prime-radiant-inc/superpowers-evals` (`quorum`) | **new** — behavioural eval lab; control arm, HOME isolation, author≠assessor design; not runnable here |
| `dsifry/harnesseval` | **re-read, corrected** — the README's August numbers are not the September report's; see §1 |
| `asmartbear/asb-skills` | **new** — PM frameworks as calculators, CC BY 4.0, `metadata.internal` for dev-only skills |
| `anthropics/skills` | re-checked — `2c5958e` (2026-11-06) relicences the four Office skills to Apache 2.0; we are 4 commits behind |
| `martinfowler.com` ×2 (Böckeler) | read — guides/sensors model (02 Apr 2026) and measured sensor experiments (27 May 2026) |
