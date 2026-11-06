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
| `anthropics/skills` | first-party skill definitions and the packaging conventions around them | **yes, 2026-11-06** — 3 commits past our pin `683bc88e` (2026-10-05), latest `ca45fc4` (2026-10-28); ships `./spec` and a `template/` whose name breaks the spec's own rule. See `HARNESS-NEWS-2026-11-06d.md` §5 |
| `obra/superpowers` | vendored here already but deliberately unregistered (subagent dispatch); worth re-reading now that we run a *plan loop* | no |
| `mattpocock/skills` | individual-practice skills, closest to how we write task briefs | no |
| `cursor/plugins` → `pstack` | plugin/hook model rather than skills: a different extension point to compare | no |
| `EveryInc/compound-engineering-plugin` | workflow-shaped (spec → plan → build → review) — the same chain our `PLAN.json` driver automates | **yes, 2026-11-06** — ships a native omp target (`.omp-plugin/marketplace.json`, v3.36.1) and documents our harness in `docs/specs/omp.md`; its omp claims were re-checked against 18.16.0. See `HARNESS-NEWS-2026-11-06d.md` §3 |
| `kunchenguid/no-mistakes` | constraints/guardrails framing, which is the part of our harness that earns its keep | no |
| `garrytan/gstack` | opinionated stack of skills; claimed breadth, so check what is actually implemented | no |
| `multica-ai/andrej-karpathy-skills` | small, task-specific; useful as a control for "does size predict usefulness" | no |
| `affaan-m/ECC` (was `everything-claude-code`) | the collection that grew into a bundle; interesting only for what survived | no |
| `georgewangyu/GeorgeCodingAgent` | the video's own agent; read for its loop, not its prompt library | no |

## Added by the scan

| artefact | why it is on the list | read? |
|---|---|---|
| `agentskills.io` specification (+ `skills-ref` validator) | the format every skill pack we vendor claims to implement; gives a checkable rule set instead of taste | **yes, 2026-11-06** — undated spec; we violate it in 3 measured places (`description` 1074 chars, 605-line body, `template/` name). See `HARNESS-NEWS-2026-11-06d.md` §4 |
| `dsifry/harnesseval` | a published eval of *harnesses* (vanilla prompt vs metareview vs CE vs Superpowers) with cost and hallucination rate — standing question 3, already answered by someone else | **yes, 2026-11-06** — 147 verified defects, 3 withdrawals on audit; heavy frameworks buy hidden-gold coverage at 7–9x cost and 4–7x hallucination. See `HARNESS-NEWS-2026-11-06d.md` §2 |
| `inspect` (already installed in WSL) | the matrix runner `harnesseval` reused rather than rebuilt; our likely runner if we ever grade a config axis | no |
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
2. Has anyone published a **worked design** for an unattended loop that survives its own worker ("stop kills the supervisor")?
3. Are there **evaluation harnesses** for agent behaviour (not model quality) we could lift wholesale instead of growing ours?
4. Anything that would make our **task briefs** cheaper to write without making the outcomes worse.
