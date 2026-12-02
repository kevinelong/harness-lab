# HARNESS-NEWS-2026-12-02 — gstack turned its routing hook off by default and cut its own skill text by 76% on the day it published the context bill, then froze an eval for the one hook it keeps

**Scanned 2026-12-02**, window = `2026-12-01T16:15Z` -> `2026-12-02T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`, `garrytan/g-harness-evals`,
`amd/gaia`, `UKGovernmentBEIS/inspect_ai`, `EveryInc/compound-engineering-plugin`, `kunchenguid/no-mistakes`,
`vercel-labs/skills`, `mattpocock/skills`, `cursor/plugins`, `anthropics/skills`, `addyosmani/agent-skills`,
`obra/superpowers`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`, `prime-radiant-inc/*`; `curl` over two blog feeds and `agentskills.io/specification`;
`omp --version`; `git -C` over the three vendor trees; `ls` over `C:/Users/kevin/.omp/agent`; one `python` pass over
the 60 vendored `SKILL.md` frontmatters; `powershell -File tools/protocol-check.ps1` twice (once with an empty
`%TEMP%` repo, created and removed); and read-only `git log` / `grep` / `json` over `C:/Users/kevin/iimage`.
Nothing written outside this repository. The wrapper was **not** run: `SCAN-OK` reaches a real `omp` session,
which this scan's rules forbid.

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
run", and the counter missed runs that did).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack/pull/4991 , https://github.com/garrytan/gstack/pull/4995 ,
https://github.com/garrytan/gstack/pull/4992 , https://github.com/garrytan/gstack/pull/4999 ,
https://github.com/garrytan/gstack/pull/4998 , https://github.com/garrytan/gstack/pull/4996 ,
https://github.com/garrytan/gstack-evals/pull/513 ,
https://github.com/garrytan/gstack-evals/blob/main/wiki/plans/2026-12-02-core10-h124-bugfix-confirmation-prereg/README.md ,
https://github.com/garrytan/gstack-evals/pull/512 , https://github.com/garrytan/gstack-evals/pull/510 ,
https://github.com/garrytan/gstack-evals/pull/509 ,
https://github.com/vercel-labs/skills/pull/2919 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/6872 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2132 ,
https://github.com/anthropics/skills/pull/2327 ,
https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation .

**The day in one sentence: gstack made its skill-routing hook opt-in and replaced a multi-kilobyte always-loaded
preamble with a 1,389-byte stub, cut four Core-10 entry files by 76.2%, published a CI-checked per-skill token bill
— and froze a 120-bug preregistration in which the one hook it keeps is measured against a `skill_routing: off`
control, on 360 sessions, before a dollar is spent.**

- `gstack` **#4991** (merged `2026-12-02T00:44:31Z`): `skill_routing` default flips **on -> off** on Claude Code and
  Codex; `skill_contracts` and `destructive_guard` stay on. The stated reason is overhead — *"removes that
  per-prompt hook overhead from default installs"* — not a measured effect on outcomes.
- `gstack` **#4995** (`07:27:24Z`): fresh installs register **Core-10 skills plus `/gstack-upgrade`** only, and the
  always-loaded skill preamble becomes a **1,389-byte** stub (`<= 1,400 B` on Claude, 1,721–1,740 B on external
  hosts) pointing at `references/preamble-full.md`. All 61 skills stay available via `--pack`.
- `gstack` **#4999** (`15:22:47Z`): four Core-10 skills slimmed to **<= 7,986 B each (~2,000 core tokens)** via
  on-demand `sections/*.md`; the four-skill entry sum falls **133,240 B -> 31,701 B (-76.2%)** and the Core-10
  entry bill **260.9 KB (~63,641 tok) -> 161.7 KB (~39,520 tok, -37.9%)**, median `~6,223 -> ~2,744` tokens.
- `gstack` **#4992** (`01:54:25Z`): `docs/context-bill.md`, a published per-skill token table for **61** skills with
  passive frontmatter, invoked body, 10- and 25-turn cached re-read totals, and counted benchmark deltas — and
  `bin/gstack-context-bill --check docs/context-bill.md` in CI, so the page cannot go stale.
- `gstack-evals` **#513** (`13:35:42Z`): a frozen preregistration — **N = 120** held-out bugs (60 MultiLang + 60
  Python), **360 sessions**, three arms, MDD **9.6–10.5 pp** at 80% power, one interim look at N = 60, and a
  Stage-0 mechanical gate already passed: **4 of 4** unforced hook fires, **+272** turn-1 prompt tokens
  (+775 wire bytes), 167 of 168 keyless replays, 0 of 8 containment hits.
- `gstack` **#4998** (`11:17:54Z`) turns automatic model escalation **on by default** with a zero-token classifier,
  `$25–$100` per-leg caps and a 2-hop limit; `gstack-evals` **#512** (`14:04:01Z`) then makes every eval subject
  carry `GSTACK_EVAL_SUBJECT=1` and `auto_escalate: off`, refusing any other value.

Commit counts in the window: `inspect_ai` 24, `vercel-labs/skills` 23, `gstack` 16, `amd/gaia` 12,
`cursor/plugins` 8, `gstack-evals` 5, `compound-engineering-plugin` 1, `anthropics/skills` 1; **zero** in
`g-harness-evals`, `no-mistakes`, `mattpocock/skills`, `addyosmani/agent-skills`, `obra/superpowers`,
`agent-hooks-protocol`, `harnesseval`, `asb-skills`, `evals-skills`, `superpowers-evals`, `smevals`.

## 1. `gstack` #4991: the routing hook went opt-in, and the reason is the bill, not the result

This is the route `17`–`22` spent three weeks measuring, and it has now been turned off for every default user:

> *"The `skill_routing` prompt hook is now off by default on Claude Code and Codex, while `skill_contracts`,
> `destructive_guard`, and `/freeze` stay unchanged."*
> *"Running `./setup` with `skill_routing` unset removes any previously default-installed skill-routing hook without
> touching your own hooks or other gstack hooks."*

The before/after is one line of source (`lib/skill-route.ts:47`, `SWITCH_DEFAULT`), and the *Why* is explicit:

> *"The prompt-routing hook was running on every user prompt by default even when users did not opt in to automatic
> routing. Making `skill_routing` opt-in removes that per-prompt hook overhead from default installs while keeping
> explicit opt-in … working identically on Claude Code and Codex."*

Read against the queue, this is **not a reversal of the evidence**. `22` §1 measured an imperative description
loading **155 of 160** with steps followed in **85** against the hook's **61**; `20` §1 measured the hook loading
**29 of 33** when it named a skill and **0 of 20** when it did not, with **passes 46/43/45/46 across four arms** — no
arm beat doing nothing. A hook that routes and does not lift outcomes, on a default install, is pure overhead. The
PR does not cite those numbers; it cites cost. Both roads reach the same default.

Two things follow for us. First, our standing question 1's answer is now **three-part**: skills are the artefact, a
name before the turn is the route (`19` §3), and a default route must pay for itself on **every prompt**, which is a
different budget from the per-task one `22` measured. Second, the removal path is the part worth copying: an
upgrade **removes a hook it installed by default** without touching a user's own hooks, warns with the exit code and
an exact manual command when removal fails, and never echoes raw parser output from `settings.json`.

**Does it apply here?** We have no hook to turn off (`~/.omp/agent/hooks` still does not exist, re-measured today),
so the immediate reading is a *default*: if we ever add a per-prompt route, its cost per turn is the first number
and its effect on outcomes is the second. **Files**: nothing. **Instrument**: none we could run — we would need
sessions to measure, and we run none. **Cost**: zero today.

## 2. `gstack` #4995 + #4999: the harness shrank its own text, with a budget and a test

Two PRs, one axis — **what the harness costs before the task starts**.

#4995 replaces the always-loaded preamble with a stub and narrows the default install:

- The stub is **1,389 bytes on Claude** (`<= 1,400`), **1,721–1,740 bytes** on external hosts (`<= 1,800`); it
  resolves host paths and points at `references/preamble-full.md`.
- Fresh installs and upgrades with `skill_packs` unset get **10 core workflow skills + `/gstack-upgrade`**; the
  other 51 arrive through `--pack plan-extra|design|qa-extra|ops|ios|browser|release-extra|meta|full`.
- Customised skill files are backed up before removal, not deleted.

#4999 then does to four *bodies* what #4995 did to the preamble, and it prints the arithmetic:

| skill | base excl. preamble | head excl. preamble | head core tokens |
|---|---:|---:|---:|
| `office-hours` | 35,982 B (~8,996 tok) | **7,942 B** | **1,986** |
| `plan-ceo-review` | 52,012 B (~13,003 tok) | **7,795 B** | **1,949** |
| `plan-eng-review` | 22,402 B (~5,601 tok) | **7,986 B** | **1,997** |
| `qa` | 22,844 B (~5,711 tok) | **7,978 B** | **1,995** |

Four-skill sum **133,240 B -> 31,701 B (-76.2%)**; Core-10 entry bill **260.9 KB -> 161.7 KB**; median **~6,223 ->
~2,744** tokens. Twelve `plan-eng-review` size pins are dropped because the file is now genuinely smaller, and a
**body-budget test** holds the line — this is not a one-time edit but a rule with CI behind it.

The mechanism is progressive disclosure: heavy non-entry steps move to `sections/*.md`, loaded on demand. That is
the same move `agentskills.io` recommends (*"Keep your main `SKILL.md` under 500 lines"*) and the same move
`gstack` **#4996** applies to `/review` (§4).

**Does it apply here?** Directly, and it is measurable today. Our always-loaded surface, measured this scan: **60**
`SKILL.md` frontmatters totalling **20,445** description characters (**20.4 KB**), plus `AGENTS.md` at **453 lines /
31,374 bytes**. gstack's post-cut Core-10 passive surface is **8.5 KB** and its preamble **1.4 KB**. Their slimmed
entry bodies are **under 8 KB each**; we have never measured an invoked body. **Files**: `tools/context-bill.py`
(new), `tools/protocol-check.ps1` (one arm), `AGENTS.md` (other repo / other writer). **Instrument**: a script that
prints per-skill description bytes, the always-loaded total, and each skill's body size, then a `--check` mode
that fails when the total grows past a listed budget. **Cost**: ~1 hour; no model calls.

## 3. `gstack` #4992: the context bill is a published instrument, and CI keeps it honest

> *"Adds a published per-skill token cost table (`docs/context-bill.md`) and extends `gstack-context-bill` with
> `--markdown`, `--write`, and `--check` flags so contributors can inspect and verify every shipped skill's context
> cost."*

The table carries four columns ours would need: passive frontmatter, eager invoked body (plus forced preamble and
eager references), cumulative cached re-read over **10 and 25** turns, and counted public head-to-head deltas. Its
summary row is the one to imitate:

| pack | skills | passive frontmatter | invoked body sum | median invoked |
|---|---:|---:|---:|---:|
| Core | 10 | 8.5 KB (~2,194 tok) | 505.8 KB (~126,103 tok) | ~16,004 tok |
| Opt-in | 51 | 24.8 KB (~6,377 tok) | 2.1 MB (~545,961 tok) | ~10,721 tok |

Two disclosure rules make it usable rather than decorative, and both are ours already:

- The token mode states its error: *"Offline estimate (calibrated bytes/token per content class; 7.4% mean per-file
  error, <0.5% bias, up to ±40% worst single file). Run `bin/gstack-context-bill --exact --markdown` for exact
  Anthropic `count_tokens` counts. Bytes are exact."* An estimate that names its error bar, with an exact path beside
  it, is the shape `lab-evidence-discipline` asks for; a bare "~tokens" is not.
- `--check` fails CI when the doc and the tree disagree, and the generator refuses symlink escapes and fails closed
  off-machine — `gstack` #4957's "a documentation page that cannot go stale silently", now applied to a number.

**Does it apply here?** Yes, and it is the cheapest thing on today's list: we can compute bytes exactly for all 60
descriptions and for `AGENTS.md` in one pass (done above), and the only column we cannot produce is an exact token
count (`omp` exposes no `count_tokens`). **Files**: `tools/context-bill.py` (new), `tools/protocol-check.ps1`
(drift arm). **Instrument**: `tools/context-bill.py --check README.md` prints the totals and fails when they move
without the table. **Cost**: ~40 minutes on top of §2's hour.

## 4. `gstack` #4996: the stop hook was refusing correct work, and the fix is the selection rule

> *"Prevents false stop-hook blocks in `/review` while preserving structured findings on real blocks … keeps
> verified structured findings/JSON blocks when `/review` hits a legitimate Stop block; accepts valid variant
> selection announcements, small-diff and pure-docs skips, and selector Bash output while rejecting partial-skip
> overrides, past-tense recaps, and quoted instruction text."*

That is the pass/fail rules of one gate, listed as a taxonomy — eight accepted forms, and past-tense recaps and
*quoted instruction text* rejected (which is `01` §7's pasted-text problem, one layer down). Two other rules:

- large-diff specialist fan-out is **capped at four matched domains plus red-team** over 300 lines, prioritising
  blocking domains, with `--all-specialists` as the escape hatch — a cost bound on the review, not just its wording;
- the `review/SKILL.md` core budget is held at **1,989 tokens / 7,953 bytes** while the dispatch instructions stay
  byte-identical to `main` — i.e. §2's budget is enforced on the file this PR edits.

**Does it apply here?** Only as a pattern: every gate we write will be fed correct work it rejects, and the fix is to
enumerate the forms it accepts (and say so in the message) rather than to widen a regex. We have no Stop hook.
**Files**: none. **Instrument**: none runnable. **Cost**: zero.

## 5. `gstack-evals` #513: a frozen confirmation for the one hook that stayed, on 120 held-out bugs

The prereg's own question, quoted:

> *"Does `core10-h124` (`garrytan/gstack@f1f0a08…`: Core-10 plus the standalone default-on `bug-discipline-hook`,
> `skill_routing: off`) improve real bug-fix outcomes for Claude Opus 5.5 in Claude Code `2.1.325` against plain
> `none`, and how does it compare with bare Core-10 `main` (`b304bc8…`)?"*

The design is a model for a cell we could write down even without running it:

- **Three arms**, each pinned to a commit and a home-tree sha256: `core10-h124` (13 skills + 1 `UserPromptSubmit`
  hook, routing off), `core10-main` (13 skills, 0 hooks), `none` (bare CLI, `e3b0c442…` — the empty-input hash).
- **N = 120 paired units / 360 sessions**, 60 MultiLang + 60 Python, 10 reserves per stratum, at most 3 units per
  repository, **zero overlap** with four named prior inventories. *"Held-out here means disjoint from those four
  inventories and never used to tune `core10-h124`."*
- **Power stated before the spend**, including the shortfall: *"N = 120 gives 80% power at 9.6–10.5pp MDD (~60–69%
  power at the +8.33pp dev-slice point estimate)."*
- **A decision table, not a claim**: ship if `core10-h124` does not trail `core10-main` by > 3 pp *and* either beats
  `none` (final two-sided `p < 0.049` under O'Brien-Fleming spending) *or* holds parity while cutting non-test diff
  lines and regression rate without dropping `tests_added` by > 5 pp; otherwise ship `core10-main` and **drop the
  hook**; otherwise hold and run one structured why-null diagnosis (exposure, task fit, headroom, power).
- **Stage-0 is mechanical and already passed**: **4 of 4** unforced hook fires on the treatment arm, **0 of 1** on
  control, **+272** turn-1 prompt tokens (**+775** wire bytes), 99.4% keyless replay, and **0 of 8** object-level
  containment hits. Exposure is thus a gate, not a column to fill afterwards.

Two details matter more than the eval: the control arm is literally `skill_routing: off`, so this run **confirms one
hook while the other hook is being removed on cost grounds** in the same 24 hours; and the hook's measured cost is
**+272 tokens on turn one of every prompt** — a number our own briefs could not produce for any of their 60 skills.

**Does it apply here?** As a *cell template*, yes — `15`–`01`'s lesson is that an instrument that has never been
shown a violation reads green, and this one shows its Stage-0 checks passing before it spends. Not as a run: it
needs paid models, Docker and a container host. **Files**: `docs/EVAL-CELL.md` (new, a one-page template: arms,
pins, exposure gate, decision table, stop rule). **Instrument**: none runnable; the template is the artefact.
**Cost**: ~45 minutes to write, zero to keep.

## 6. `gstack` #4998 + `gstack-evals` #512: a harness that escalates itself, and an eval that refuses to let it

#4998 makes model escalation default-on: a *"zero-token classifier"* (`bin/gstack-models classify`) reading flags,
JSON or `--git-diff --base origin/<base>`, *"writes nothing to disk, makes no network or model calls"*, with
`$25-$100` per-leg caps, a **2-hop limit**, and explicit `eval_subject_immune` handling. `#512` turns that immunity
into an environment contract fourteen hours later:

> *"Evaluation subject sessions now always run with `GSTACK_EVAL_SUBJECT=1` in their environment and `auto_escalate:
> off` in their seeded config so model-under-test arms never trigger automatic model escalation or fallback … and
> refuses any caller attempt to override it to a value other than `"1"` with `TrialEnvError`."*

The reason is the sentence that makes this a rule rather than plumbing: *"Automatic model escalation or fallback can
silently swap or alter the model during an evaluation run and invalidate arm comparisons."* Non-subject roles
(judge, prep, score, grader, publish, setup) never inherit the marker.

That is the **subject-freeze** problem, and it is ours in a different form. `omp`'s `retry.fallbackChains` degrades
`slow`/`default` to `deepseek-flash`; on 2026-11-15 Amp's withdrawal of its model Dial established that a tier change
is a configuration event, not a routing detail. If we ever measure anything model-shaped through our own harness, the
first thing a result must say is which model actually answered — and nothing in our record does.

**Does it apply here?** Yes as vocabulary with one concrete consequence: any future measurement must record the model
**as served**, not as requested, and the harness must be able to freeze it. **Files**: `AGENTS.md`'s model-roles
paragraph (a line saying the served model is the one reported). **Instrument**: a run that prints
`model_requested=… model_served=…` from its own log. **Cost**: ~15 minutes to state; unmeasurable until we log it.

## 7. `vercel-labs/skills` v1.10.0: the distribution CLI grew a consent step

Released `2026-12-02T05:05:17Z` (23 commits). The one behavioural change worth taking is #2919:

> *"`add`, `update`, and `use` now share one security audit module with one flagging rule, the same enriched findings
> and review links, consistent default-No prompts when flagged, and a shared `--bypass-audit` escape hatch."*

Before it, *"Security audit logic was split across four places with diverging rules"* — two definitions of "flagged",
detail requests paid by commands that discarded the details, and **no interactive confirmation on `use --agent`**.
Add:

- **#2904** *"hold flagged updates until the user agrees"* — an update that would install flagged content waits
  instead of warning after the fact (the defect `01` §7 recorded: a notice that *"never fails an update"*);
- **#2912** *"record missing commit pins when restoring from the lock"* — a restored skill whose pin is unknown now
  records that it is unknown, rather than implying a pin;
- **#2913** filter by source, **#2911** installed-status API, **#2899** clearer agent detection.

**Does it apply here?** Our vendor tree has no lock and no audit path: three git clones pinned by a sha written in
prose, `AGENTS.md` and `SOURCES.md`. #2912 is the rule we lack — a pin that cannot be verified should be **recorded
as unverifiable**, not silently treated as verified. **Files**: `SOURCES.md` (the vendor-surface row).
**Instrument**: the three `git -C … log -1` checks I already run; add the case where the tree is missing and the
output must say `pin=unknown`, not nothing. **Cost**: ~15 minutes.

## 8. `inspect_ai` 0.3.294 and `compound-engineering-plugin` #2132: blast radius, twice

- **`inspect_ai` #6872** (`2026-12-02T14:23:21Z`) — a sample *added to a running task* whose sandbox setup failed
  *"ended the whole task attempt. Every running sample was lost"*. Now *"a failed sandbox setup for an added sample
  is that sample's error"*, retried under `retry_on_error`, counted under `fail_on_error`; and *"a config whose
  `task_init` failed is not set up again in the run"*. This is `30` §1's family — a refusal with the wrong blast
  radius — one layer below the judge, and the mirror of our own driver's new taskkill verdict (§11).
- **`inspect_ai` 0.3.293/0.3.294** add sentinel timing to the eval log (#6859, #6881: *"a sentinel inside Inspect
  records when each check ran and how long it took"*), and #6848 *"report invalid cache expiry before starting
  evaluations"* — a configuration error raised before spend rather than during it.
- **`compound-engineering-plugin` #2132** (`2026-12-01T23:20:44Z`) adds a root `compound.yaml` saying *"what work
  agents may start here"*: bug fixes/docs/CI *"anyone, with a linked issue"* (human within 7 days), dependencies
  team-only, *"Nothing auto-merges, and what is not listed is refused"* — grounded in *"Of the last 64 closed PRs
  from outside, 90% were closed within 3.6 days"*. A policy page with a measured baseline under it, addressed to
  agents rather than humans.

**Does it apply here?** §8's `compound.yaml` is the one-page version of a brief's *"what not to do"* section, and
its `uses:` field (deliberately absent: *"this repository takes no packs or stack"*) is the declaration `SOURCES.md`
makes in prose. **Files**: none now; a `compound.yaml`-shaped header is a candidate for a future brief template.
**Instrument**: none. **Cost**: zero.

## 9. People

Two rows read: **Gergely Orosz** (product: what teams actually pay for) and **Kent Beck** (checked, nothing moved).

**Gergely Orosz** — *"Inside Ramp's AI Transformation"* (**2026-12-01T16:17:11Z**, paid; the free part was read and
is what follows). Ramp — ~2,000 people, ~300 engineers — built its own router, coding agent (Inspect) and managed
harness (Laminar). The findings that bear on us:

- **Quality gates before agents**: the agents *"all run on top of a validation system built pre-AI"* — static
  analysis, unit tests, and a **3,500-test** end-to-end suite that *"runs in around five minutes"* at ~0.1%
  flakiness, achieved by recording and replaying HTTP (VCR-style). The AI layer added on top is *"nondeterministic
  and the first such layer after three deterministic"* ones.
- **The harness requirement list** is the queue's two standing questions in one paragraph: *"durable execution …
  when the node running the agent dies, the session should continue"*, *"lifecycle hooks … when the session awaits
  human input, is complete, or has failed"*, *"observability … cost and latency of each session, time-to-first-token
  … cache hit ratios"*.
- **What did not work**, stated as a list: local agents, *"every team building its own harness"*, and *"tying AI
  spend to business outcomes"* — and *"the number of product releases stayed flat while Ramp spent more on AI, even
  as engineers commit 6x as much code versus before."*
- Adoption: Inspect used by **99%** of devs (up from 75% in August), coding sessions **sixfold** since June, mostly
  from automations.

The last bullet is the reason this row is in a harness scan and not a vendor story: it is `09`'s output-vs-outcome
indictment with a company's own numbers behind it, and it says a 6× commit rate can coexist with flat releases. Our
ledger counts **142** tasks done and carries **no** outcome field. **What it would change here**: nothing today; a
`PLAN.json` row's `acceptance` is a test, never an outcome, and this is the second independent source saying that gap
matters more than task count.

**Kent Beck** — *checked, nothing moved*: the `tidyfirst`/`newsletter.kentbeck.com` feed's newest item is still
**2026-11-25T14:36:09Z**, outside the window. No claim made.

## 10. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | **Print our own context bill** — 60 description bytes, the always-loaded total, per-skill body size; `--check` fails on drift (`#4992`, `#4995`, `#4999`) | `tools/context-bill.py` (new), `tools/protocol-check.ps1` | today the numbers exist only in a chat: **20,445** chars / 60 skills, `AGENTS.md` **31,374 B**; the script prints them and a budget | ~1 h |
| 2 | The gate fails on absence and counts its arms (`15`'s **seventeenth** day; `#502`) | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; it exits **0** today | ~1 h |
| 3 | A zero states its routes and its unreadable count (`01` §1, `#504`) | census instrument, report template | the census prints `routes=3 sessions=33 readable=33`; today it counts one route | ~1 h |
| 4 | The receipt names the instrument: path, argv, sha, verdict (`#2124`, `#4991`'s removal warning) | `tools/protocol-check.ps1` | shadow the checker on `PATH` with an `exit 0` script; the gate must not go green | ~45 min |
| 5 | An allowlist entry expires; stale fails, not notes (`#506`'s `regime`; **fifth** day) | `tools/spec-baseline.txt`, gate | a third entry quoting a string the checker never prints must fail the gate | ~40 min |
| 6 | Every detector gets a good input and a bad one (`#485`'s grader pair; **second** day) | `tools/fixtures/good-skills/` (new) | the checker runs against both trees; today only `bad-skills/` exists | ~1 h |
| 7 | An unreadable value is never a pass (`#6834`; **second** day) | `tools/check-skills-spec.py` | a fixture whose `description` parses to something the checker did not measure | ~40 min |

Items 1–7 are one afternoon's work and three of them are one file's arms. Item 1 is today's addition and the only
one where the news supplies a **method** we can run with no model: gstack measured its own harness cost and put the
number in CI. Our own repo went **red today** on two housekeeping checks (§11) — the gate is not green, it is
inconsistent, which is the same disease in a different organ.

## 11. Measured here today: our own repo is red, the empty-repo gate is still green, and `iimage`'s driver learned to refuse a `done`

Run in-window, on our own surfaces only. `iimage` was read, never written.

- **`tools/protocol-check.ps1` on this repository now FAILS**: `FAIL note without a heading:
  2026-11-30-omp-prompt-loop-and-fleet.txt`, `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`, then
  `protocol: 2 failure(s)`. The working tree is clean, so this is committed state: `notes/` holds **one** file whose
  first line is `2026-11-30 - the looping fork of omp, installed, and the fleet runner` under a row of `=`, which
  the checker does not accept as a heading, and `notes/INDEX.md` does not exist. Not fixed here: the scan may commit
  only its report, the queues, the README index and `tools/*`, and `notes/` belongs to the writer who made it.
- **`-Repo <empty %TEMP% dir>` still prints** `ok no notes/ directory`, `ok no spec checker`, `ok no dashboard`,
  `protocol: all checks passed`, **exit 0** — **seventeenth** consecutive day of `15`'s finding, file unmoved since
  `4f7bed2` (2026-11-09). The two results together are the point: the gate is **green on nothing** and **red on
  us**, so neither answer is a judgement about the instruments.
- **`omp --version` is `omp/19.4.1`** (19.4.0 recorded on `01`). No `~/.omp/agent/hooks`, no
  `~/.omp/agent/extensions` — **zero** hooks, **zero** extensions.
- **Always-loaded surface**: `AGENTS.md` **453 lines / 31,374 bytes** — **+37 lines** on the **416** recorded on
  `01`; what those 37 lines say was not re-read line by line, so no claim is made about them beyond the count.
  Vendor tree: **60** `SKILL.md`, descriptions **20,445** characters, max
  **1,068** (`anthropic-skills/claude-api`), **8** over 500, **0** `triggers:`, **0** `REQUIRED`, one duplicate
  `name:`; pins `agent-skills 1401c8b`, `anthropic-skills 683bc88`, `superpowers 8ca22db`.
- **Movement against our pins, measured by `compare`**: `anthropics/skills` **7** commits / 137 files past
  `683bc88e` (6 yesterday, #2327 today — the `claude-api` skill gains Claude Fable 5.2, API version `2026-10-21`,
  and makes **Managed Agents the default** recommendation); `addyosmani/agent-skills` **267** commits past
  `1401c8b803` (210 recorded at the 2026-11-17 correction); `obra/superpowers` **4** past `8ca22db`.
- **`iimage` driver head is `a9568fa`** (2026-12-01), *"A refused stop is named and decided from the tree; a row is
  done only at a trunk commit"*, and it is the local instance of §6/§8's theme:
  > *"scripts/plan-state.ts, set: a write that leaves a row 'done' is refused unless it names a verified_commit that
  > is an ancestor of the trunk; the refusal names docs/CONCURRENCY.md rule 5 and is thrown out of the transaction,
  > so the stored status stands and nothing is half-written."*
  and, from the same commit, *"the brief records the result note, or a block - never 'done': measured 17:25, a row
  'done' with verified_commit null while master held nothing."* The taskkill half is `30` §1 in our own code: a
  kill that cannot finish is now *"a verdict with the pid in it"* rather than a discarded error string.
- **`docs/PLAN.json`**: **143** tasks, **142** `done`, **64** `claimed`; **only 14** of the 142 `done` rows name a
  `verified_commit` and **47** carry `minutes`, so the new refusal protects the **next** write and 128 existing rows
  still say done with nothing pointing at a trunk commit. `logs/` now holds **144** `plan-*.log` (was 131 recorded
  on `01`), **61** of them with a `TIMEOUT:` and **0** with `session exited`; the directory's **471** files also
  include `driver-*.log` / `driver-*.err.log`, `w<…>-*.log` and `arm-*` outputs, which no count above includes.
- **`agentskills.io`**: re-fetched, `dateModified 2026-08-04T22:53:14.470Z` unchanged; our three measured
  violations stand, two accepted in the baseline.
- **`image-models-20261020` and `local-llm-lab` were not re-read today**; no claim is made about either.

---

**Correction policy**: claims above are dated by GitHub commit or merge time, by the page's own date, or by the
local command that produced them. Anything inferred rather than observed is marked; nothing in this report was
measured by running a model, a third-party tool or a benchmark. Token counts for our own files are **estimates**
(chars/4) and are labelled as such wherever they appear; byte counts are exact.
