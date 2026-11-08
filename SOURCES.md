# Seed sources

Each entry: what it is, why it might matter to *our* harnesses, last checked, what was found. The scan appends its own entries as
it reads; a source that has been quiet for a quarter is marked dormant rather than deleted, so the record survives.

## Seeded 2026-11-06 from the skill-pack comparison video

The short ("Three AI Coding Skill Packs Compared", George Wang, 2026-11-04) lists these as starting points. **None has been read
yet** — the list is a queue, not a set of claims. Reading order: the three that are actively maintained and widely copied first,
then the two that look like experiments.

| repo | why it is on the list | read? |
|---|---|---|
| `addyosmani/agent-skills` | curated skill set with an explicit "which skill for which task" map — the shape our vendored pack uses | **yes, 2026-11-06** — it *is* our vendored pack's origin: pinned `1401c8b` (2026-10-03), upstream at `301b02b1` (2026-11-01), **803 commits** and 23 skill files (+174/−62) behind, zero local drift. See `HARNESS-NEWS-2026-11-06b.md` |
| `anthropics/skills` | first-party skill definitions and the packaging conventions around them | **yes, 2026-11-07** — **4** commits past our pin `683bc88e` (2026-10-05), latest `2c5958e` (2026-11-06T22:32Z): docx/pdf/pptx/xlsx relicensed **Apache 2.0**, which makes the "source-available only, do not redistribute" line in `AGENTS.md` false; `ca45fc4` (2026-10-28) changes `mcp-builder`. Also ships `./spec` and a `template/` whose name breaks the spec's own rule. See `HARNESS-NEWS-2026-11-07.md` §2 |
| `obra/superpowers` | vendored here already but deliberately unregistered (subagent dispatch); worth re-reading now that we run a *plan loop* | **yes, 2026-11-07** — v7.0.2 (2026-11-03) and 16 install targets; its bootstrap is an injected message re-injected `SessionStart` + after compaction, and Hermes loses it (no post-compaction hook). omp is not supported, and does not need the fix: our skills index lives in the system prompt. See `HARNESS-NEWS-2026-11-07.md` §3 |
| `mattpocock/skills` | individual-practice skills, closest to how we write task briefs | **yes, 2026-11-07** — user-invoked vs model-invoked axis with "never user-invoked → user-invoked"; `retro` edits the agent's environment after a session (sampled one-in-five); `skills/in-progress/` tier; commits to `4ae2317` (2026-10-31). See `HARNESS-NEWS-2026-11-07.md` §6 |
| `cursor/plugins` → `pstack` | plugin/hook model rather than skills: a different extension point to compare | **yes, 2026-11-08** — ~130 plugins, one directory each with `.cursor-plugin/plugin.json`; first-party developer tools include `ralph-loop`, `orchestrate`, `agent-compatibility`, `cli-for-agent`, `advisor`, and `pstack` itself. The marketplace buys distribution, not a capability omp lacks (our hooks/extensions already cover it); the idea worth taking is `advisor`'s escalation trigger. See `HARNESS-NEWS-2026-11-08.md` §7 |
| `EveryInc/compound-engineering-plugin` | workflow-shaped (spec → plan → build → review) — the same chain our `PLAN.json` driver automates | **yes, 2026-11-06, re-read 2026-11-08** — ships a native omp target (`.omp-plugin/marketplace.json`) and documents our harness in `docs/specs/omp.md`; its omp claims were re-checked against 18.16.0. `06d` §3 for the pack; **v3.37.0 (2026-11-08T06:07Z)** and PRs #2027/#2023/#2033 for the eval-cell template — pre/post arms, controls, blind grading, before/after tables, and rejected variants with their numbers. See `HARNESS-NEWS-2026-11-08.md` §6 |
| `kunchenguid/no-mistakes` | constraints/guardrails framing, which is the part of our harness that earns its keep | **yes, 2026-11-07, re-checked 2026-11-08** — a git-proxy gate in a disposable worktree with *classified* findings (auto-fix vs ask-user) and repairs published only with proven lineage; every commit opens with `test(…): reproduce`. `07` §5 for the pack; **`1cde687d` (2026-11-08T06:36Z)** adds startup repair of rows left owned by a dead process — the general form of the claim-custody bug our own driver hit on 2026-11-07 and only half-fixes. See `HARNESS-NEWS-2026-11-08.md` §5 |
| `garrytan/gstack` | opinionated stack of skills; claimed breadth, so check what is actually implemented | **yes, 2026-11-08** — v1.98.0.0 (2026-11-07), 84 skill/lane directories plus ~40 `bin/`+`lib/` tools, MIT. It **retires skills on evidence**: `/plan-eng-review` cut (plain Opus 5.5 found planted flaws 15/16; skill session cost 7.1×) and `/investigate` cut on a preregistered 18-task×20-trial eval (+2.8 pts, 95% CI −5.8..+11.4, 10-point detectable lift, ~43% more per passing fix). Also the Stop-hook completion gate (`true autoplan-published <phase>`) and the transcript-flush race fix. Its cited `gstack-evals` report is not publicly readable. See `HARNESS-NEWS-2026-11-08.md` §2–§4 |
| `multica-ai/andrej-karpathy-skills` | small, task-specific; useful as a control for "does size predict usefulness" | no — **dormant**: last commit `2c606141` (2026-04-20), a Chinese README sync; checked 2026-11-08, not read |
| `affaan-m/ECC` (was `everything-claude-code`) | the collection that grew into a bundle; interesting only for what survived | no |
| `georgewangyu/GeorgeCodingAgent` | the video's own agent; read for its loop, not its prompt library | no |

## Added by the scan

| artefact | why it is on the list | read? |
|---|---|---|
| `agentskills.io` specification (+ `skills-ref` validator) | the format every skill pack we vendor claims to implement; gives a checkable rule set instead of taste | **yes, 2026-11-07, re-read 2026-11-08 (unchanged)** — undated page (also via its `specification.md` markdown alternate), no changelog; same rules (`license` optional, body "under 500 lines" a recommendation, `name` must match the directory and must not contain consecutive hyphens — which our checker's regex does enforce). We violate it in 3 measured places: `description` **1068** chars by value (1074 was the raw span), 605-line body, `template/` name. See `HARNESS-NEWS-2026-11-07.md` §9 and `HARNESS-NEWS-2026-11-08.md` §11 |
| `dsifry/harnesseval` | a published eval of *harnesses* (vanilla prompt vs metareview vs CE vs Superpowers) with cost and hallucination rate — standing question 3, already answered by someone else | **read 2026-11-06, corrected 2026-11-07** — the 7–9x cost / 4–7x hallucination figures are the **README's August matrix**, not the current `REPORT.md` ("September 2026", corrected 2026-09-18 and 2026-10-26): harnesses raise true-gold recall in **39/42** comparisons at **10–20x tokens / 3–5x dollars**, and an open-weight GLM harness cell costs **$0.0020 per distinct true bug** against $0.272 for opus·CE·low. No commit after 2026-10-27. See `HARNESS-NEWS-2026-11-07.md` §1 |
| `inspect` (already installed in WSL) | the matrix runner `harnesseval` reused rather than rebuilt; our likely runner if we ever grade a config axis | no — **checked 2026-11-08**: active but only dependency bumps (`887f0043`, 2026-11-08T14:44Z). Nothing to read before we have cells to run |
| `ai-evals-course/evals-skills` | a skill pack *for building evals*, with a router entry point — the closest published shape to our `using-agent-skills` map | **yes, 2026-11-08** (reached through the Lenny's Newsletter post, 2026-09-22) — 9 skills, `evals-start` routes to `eval-audit` or `error-discovery`; `error-discovery` builds a dependency-free single-file review app, clusters data, and samples cluster representatives plus random picks; `validate-evaluator` calibrates judges with splits and TPR/TNR. Pushed 2026-10-24, commits to 2026-09-24. See `HARNESS-NEWS-2026-11-08.md` §9 |
| `garrytan/gstack-evals` | the eval lab behind gstack's skill retirements — a second `quorum`, if readable | **unreadable**: 404 unauthenticated on 2026-11-08, so private. The numbers in `HARNESS-NEWS-2026-11-08.md` §2 are the changelog's words about a report that cannot be checked here |
| `prime-radiant-inc/superpowers-evals` (`quorum`) | a behavioural eval lab for *workflow compliance* (skill triggering, worktree behaviour, review quality) rather than model quality — standing question 3, with the control arm spelled out | **yes, 2026-11-07** — paired treatment/`superpowers: none` arms under identical harness, model, effort and evaluator; per-run `HOME` isolation so host plugins and prior sessions cannot leak; author ≠ assessor and completion ≠ pass. Needs a Linux appliance + Docker, so design-only here. See `HARNESS-NEWS-2026-11-07.md` §4 |
| `asmartbear/asb-skills` | a PM shipping his frameworks as skills: the product-management counter-axis to the engineering packs | **yes, 2026-11-07** — CC BY 4.0, single canonical files served unchanged to site/ZIP/CLI/marketplace, dev-only skills excluded with `metadata.internal: true`; the skills *compute* (cost per free user, churn ceiling) rather than advise. Commits to `fe5c300` (2026-10-22). See `HARNESS-NEWS-2026-11-07.md` §8 |
| `prime-radiant-inc/smevals` | eval vocabulary with **harness** as a config axis and grading separate from running | no — read via Simon Willison's 2026-07-31 entry only |

## Our own surfaces, for the "does it apply here" column

These are not sources to scan; they are the things an item has to be compared against. **Reading them is allowed** (a comparison
needs the file); **writing** anything outside this repository is not. Paths are absolute on purpose — `image-models-20261020` is
under `ai_bench`, not under `~`, and an unqualified name sends the scan to a directory that does not exist (checked 2026-11-06).

| surface | what it is | where |
|---|---|---|
| OMP skills + vendored packs | `using-agent-skills`, 25 engineering skills, 19 document/design skills | `C:/Users/kevin/.omp/vendor`, `C:/Users/kevin/.omp/skills` |
| `agent-plan-loop` | the plan driver: one task per session, branch, suite gate, merge | `C:/Users/kevin/iimage/scripts/run-plan.ps1` |
| measurement gates | startup/folder/refresh budgets, the merge-equivalence gate, off-screen UI tests | `C:/Users/kevin/ai_bench/image-models-20261020` (read only) |
| evidence rules | dated claims, frozen results, no re-running to confirm | `skill://lab-evidence-discipline` |

## Standing questions the scan should keep answering

1. Is there a **hook/plugin** model we should adopt, or are skills the right extension point?
   *Answered 2026-11-08:* skills stay the extension point. `cursor/plugins` (~130 plugins, `06`-queue row) shows the
   marketplace buys distribution, and omp's own hooks/extensions already cover the lifecycle. The gap is not the
   extension point but *when* to escalate a model tier — see `advisor` in `HARNESS-NEWS-2026-11-08.md` §7.
2. Has anyone published a **worked design** for an unattended loop that survives its own worker ("stop kills the supervisor")?
   *Partly answered 2026-11-08:* gstack's Stop-hook completion gate refuses the final turn until each phase publishes a
   marker (`true autoplan-published <phase>`), after measuring that with nothing enforcing it, 23 of 23 sessions skipped
   phases. `run-plan.ps1` already treats silence as failure at the ledger level; the turn level is what we lack.
   `HARNESS-NEWS-2026-11-08.md` §3.
3. Are there **evaluation harnesses** for agent behaviour (not model quality) we could lift wholesale instead of growing ours?
   *Answered 2026-11-07/08:* the designs exist (`quorum`, `harnesseval`'s config axis, `smevals`' vocabulary) but none is
   runnable on this box; what is liftable is the **eval cell** as a repo artifact — Compound Engineering v3.37.0's
   `tests/skill-eval-cell/packs/*.md` with pre/post arms, controls, blind grading and recorded rejected variants.
   `HARNESS-NEWS-2026-11-08.md` §6.
4. Anything that would make our **task briefs** cheaper to write without making the outcomes worse. — open.
