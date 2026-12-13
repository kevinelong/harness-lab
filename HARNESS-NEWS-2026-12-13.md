# HARNESS-NEWS-2026-12-13 — the stacked harness cost 51% more and added no solves, and our own comparison hands every arm the answer key

**Scanned 2026-12-13**, window = `2026-12-12T16:15Z` -> `2026-12-13T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `EveryInc/compound-engineering-plugin`,
`mattpocock/skills`, `kunchenguid/no-mistakes`, `cursor/plugins` and eight quiet rows in §12; `curl` over
`simonwillison.net/atom/everything/` plus one entry page, `martinfowler.com/feed.atom`, `producttalk.org`,
`svpg.com`, `ampcode.com`, `itamargilad.com`, `newsletter.kentbeck.com`, `latent.space/feed`,
`newsletter.pragmaticengineer.com/feed`, and `agentskills.io/specification`; `curl` (raw) over two published
result documents in `g-harness-evals` and `gstack-evals`; `omp --version`, `omp read omp://changelog.md`;
`cd` + `git rev-parse`/`git status` on the three vendor trees; `python` walking the vendor tree's
`marketplace.json` files and reading `C:/Users/kevin/iimage/docs/PLAN.json`, `docs/rows/`, `logs/`,
`docs/RESUME.md`; `python` walking **this** repository to size the tree `tools/harness-compare.py` copies;
`powershell -File tools/protocol-check.ps1` twice (this repo, exit code captured, and `-Repo <empty dir>`);
`ls`/`wc`/`grep` here. Nothing outside this repository was modified; the fetch files this scan wrote here were
deleted before committing.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran
in 104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was
deleted on its own numbers), `27` (the shootout shipped), `28` (an eval stopped for supply), `29` (a refusal on
HTTP 200 read as an ordinary reply), `30` (a correct refusal with the wrong blast radius), `01` (an eval stopped
because the procedure "didn't run"), `02` (the routing hook went opt-in), `03` (the kept hook was dropped; notes
beat memory by 41 points), `04` (a budget guard censored 104 of 150 runs), `05` (the control corpus, not the
judge, withheld the verdict), `06` (a deterministic grader on a matched plain arm turned INCONCLUSIVE into KEEP),
`07` (one completion gate needed five false-block repairs), `08` (a safety hook never read its input), `10` (the
enforcement point went default-off), `11` (a diff guard published its corpus), `12` (an all-skipped run counted as
a pass; the control arm loaded `AGENTS.md`).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/g-harness-evals/pull/74 , https://github.com/garrytan/gstack-evals/pull/569 ,
https://github.com/garrytan/gstack/pull/5339 , https://github.com/garrytan/gstack/pull/5334 ,
https://github.com/garrytan/g-harness-evals/pull/77 , https://github.com/garrytan/gstack-evals/pull/570 ,
https://github.com/garrytan/gstack-evals/pull/580 , https://github.com/garrytan/gstack-evals/pull/579 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7238 , https://github.com/garrytan/gstack/pull/5350 ,
https://github.com/garrytan/gstack/pull/5359 , https://github.com/garrytan/gstack/pull/5340 ,
https://github.com/garrytan/gstack/pull/5369 , https://github.com/garrytan/gstack/pull/5355 ,
https://github.com/garrytan/gstack/pull/5337 , https://github.com/amd/gaia/pull/10014 ,
https://github.com/amd/gaia/pull/10436 , https://github.com/amd/gaia/pull/10475 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2160 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2159 ,
https://github.com/garrytan/g-harness-evals/blob/main/docs/benchmarks/2026-12-ideal-harness-v2/report.md ,
https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-12-12-astra63-coding-and-review-results.md ,
https://simonwillison.net/2026/Dec/12/sign-in-with-bluesky/ .

**The day in one sentence: the lab that has spent three months testing whether a harness earns its keep published the
answer for a four-layer stack — 288 counted trials on two models, no layer distinguishable from plain, and the full
stack 51% more expensive per solve than the best single layer — while `amd/gaia` found its eval had been running the
agent inside the checkout that holds the answers, which is the same defect this scan measured in our own
`tools/harness-compare.py` today: the copy every arm works in carries all 12 `fix.py` reference patches.**

- `g-harness-evals` **#74** (`2026-12-13T01:41:47Z`) — the counted **Ideal Harness v2** result: 18 locked
  Terminal-Bench 2.1 tasks × 2 attempts × 4 setups × 2 models = **288 trials**, prereg `b34c4f885cd7`, zero
  spending-cap stops, zero exclusions, zero plan amendments. Every `vs plain` pair is **`can't tell apart`**
  (Holm p ≥ **0.3729**); `opus-ideal-full` vs `opus-stop-gate` is **`worse on cost`** at **1.51x [1.21x, 1.91x]**
  per solved task (Holm p = **0.0020**) with one fewer solve (25 vs 26) and **397.2 s** median wall time against
  **206.9 s**. Verdict: **KEEP plain Pi 1.5.0** on both models.
- `amd/gaia` **#10014** (`2026-12-13T11:54:11Z`) — *"in the non-`gaia_*` eval lanes the agent under test worked
  inside the GAIA checkout, so it could open the scenario files and the corpus manifest that hold every expected
  answer. In one run it read the manifest and quoted the expected behaviour back."* Every lane now gets a scratch
  folder **outside** the checkout holding only the corpus documents, and the run **stops** if the folder cannot be
  staged or would expose an answer; baselines captured before the fix are disclosed as *"slightly optimistic"* for
  nine categories.
- `garrytan/gstack` **#5339** (`2026-12-12T22:57:59Z`) — three more local-readiness holes, each a check that ran
  and compared nothing: a **counted test failure behind an exit-0 teardown** reported `PASS`; a **renamed**
  generated-file input fell out of test selection into the docs-only shortcut; and a selected test file the
  declared runner **cannot execute** reported `PASS` with `notCovered=[]`. Now `FAIL`/`NOT_READY`/`INCOMPLETE` plus
  `NOT_COVERED`, and `VERDICT_BASIS_VERSION` **3** invalidates stale same-tree `PASS` records.
- `gstack-evals` **#569** (`2026-12-12T20:05:02Z`) — a published result that is the queue's cleanest
  model-calibration finding: GPT-6.3 Astra in Codex solves **45.30%** `pass@1` (53/117) against plain's
  **43.59%**, paired **+1.71 pp** `[-4.67, +8.09]` (**NO_CHANGE**), while **active `/review`** moved
  `Recall@minP>=0.5` from **26.7%** to **6.7%** (**−20.0 pp**, 1 win / 7 losses) and **failed the false-blocker
  guardrail by 8x** (**5.27/PR** against 1.20/PR, **+4.07/PR**, p = 0.00001, limit `<= +0.50`) at **1.56x** cost.

Commit counts in the window (`since=2026-12-12T16:15:00Z`): `amd/gaia` **66**, `gstack` **30**,
`g-harness-evals` **16**, `inspect_ai` **14**, `gstack-evals` **13**, `cursor/plugins` **4**,
`EveryInc/compound-engineering-plugin` **3**, `mattpocock/skills` **1**, `kunchenguid/no-mistakes` **1**; **zero**
in `vercel-labs/skills`, `addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers`,
`dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`,
`agenthooksprotocol/agent-hooks-protocol`.

## 1. The four-layer harness did not earn its keep, and the layer that fired least is the one to distrust

`g-harness-evals` **#74** is the first counted result in this queue that tests a **stack** of harness layers rather
than one route, and it reports the mechanism telemetry beside the outcome — which is what makes it usable.

**The decision.** Preregistered at `b34c4f885cd7` before the first counted trial: 18 public Terminal-Bench 2.1 tasks
*"selected where historical plain Pi left headroom"*, 2 attempts each, four Pi 1.5.0 setups (`plain`, `stop-gate`,
`mem-review`, `ideal-full` = folding + memory notes + lean diff review + stop-gate), two models
(`anthropic:claude-opus-5-5`, `google:gemini-4-neon`) at pinned `high` effort, Holm-of-4 rules per model. 288 counted
trials, zero cap stops, zero exclusions. Verdict **KEEP plain**.

| Opus 5.5 setup | solves | pass@1 | cost/solve | median wall | timeouts |
|---|---:|---|---:|---:|---:|
| `plain` | 22/36 | **61.1%** | **$0.97** | 205.0 s | 8 |
| `stop-gate` | 26/36 | **72.2%** | **$0.77** | 206.9 s | 3 |
| `mem-review` | 24/36 | 66.7% | $1.83 | 244.7 s | 7 |
| `ideal-full` | 25/36 | 69.4% | $1.16 | **397.2 s** | 5 |

- **The effect is under the sample's floor, and the report says so in points rather than in verdicts:** two-sided 80%
  power at the first Holm step needs about **25.5 points** on `opus-stop-gate` vs `opus-plain`, and the observed
  gain is **+11.1** (sign-flip p 0.3125, Holm 1.0000). Only **7 of 18** Opus tasks and **8 of 18** Neon tasks
  separated the setups; plain Pi passed **2/2 on 10 of 18** tasks on both models. So this is *"can't tell apart"*,
  not *"proven equal"* — and the report states the power floor instead of letting a null read as a zero.
- **What is significant is the cost of stacking:** `opus-ideal-full` spent **+$0.39 per solved task** over
  `opus-stop-gate` (**+51.0%**, range +21.5% to +90.7%, Holm p = **0.0020**) for one fewer solve and nearly double
  the wall time. Adding three layers to the one layer that showed signal made it worse in every column except raw
  solve count on Neon, where the signal turned out to be a safety-filter artefact (§ below).
- **The one layer with signal is the turn gate:** `stop-gate` alone was best on both raw pass rate and raw cost, and
  cut timeouts **8 -> 3**. It fired **124 times across 144 stop-gate trials**, issued **11 reminders across 11
  trials**, and **9 of 11 reminded trials passed** (5/5 in `opus-ideal-full`, 2/4 in `opus-stop-gate`). Observer cost
  stayed at **$0.04-$0.05 per trial** (3.5%-7.0% of setup spend). This is the strongest evidence this queue has that
  a turn gate *can* work — and it is still under the detection floor, so the lab froze a second plan rather than
  shipping it (§7).
- **A layer that fires rarely cannot move the outcome, and the report measures activation as a first-class column:**
  memory notes were written on **50 of 72** Opus trials but on **0 of 72** Neon trials (*"single-session Gemini 4
  Neon wrote zero memory notes across 72 enabled trials"*); append-only folding compacted on only **8 of 72** trials
  (2 Opus, 6 Neon) across both models. So two of the four layers were inert on this task shape, and the report's own
  `Why null?` section names *"low single-session activation"* as a cause before anyone has to infer it.
- **The Neon +11.1 points was a provider safety shift, disclosed rather than banked:** on
  `model-extraction-relu-logits`, plain, `stop-gate` and `mem-review` all went **0/2** on terminal Google
  `blockReason:OTHER` (6 trials, 0 passes) while `ideal-full` passed **2/2**; dropping that task leaves **+5.9**, and
  excluding all terminal safety-blocked pairs leaves **+3.1 [-12.5, +21.9]** at 1.24x cost. Main-model refusals hit
  **43 of 288** trials (**47** including 4 fail-open observer refusals on Neon `dna-insert`), and **16 of 144** Neon
  proxy captures failed `prev` hash-chain verification while remaining parseable.
- **The grader is deterministic, and the audit says so:** `grader-audit.na.json` records Docker pytest and shell
  verifiers with *"no model grader"*, and the verification rebuilt **3,626 numbers** with **0 differ**.

**Applies here:** our harness is a stack of exactly this kind and has never had its activation measured per layer.
The one activation number we own is from `19`: **0 of 33** driver `-iimage` sessions opened a `SKILL.md` or a
`skill://` handle in **5,967** tool calls, and **0 of 114** briefs name one. By this report's own reasoning, a layer
at 0-of-72 activation is not a null result, it is not a test. **What it would change:** nothing in the runtime — a
`docs/HARNESS-ACTIVATION-<date>.md` column per mechanism (skill opened, notes written, turn gate fired, folding
compacted) scored over the session store we already keep, so no future claim about a layer here rests on a layer
that never ran.

**Instrument:** a census script over the driver's session store (the `19`/`2026-11-09` census already exists in
spirit and is quoted in `SOURCES.md`), counting per session whether each mechanism fired. **Cost:** minutes, no
model, no network.

## 2. The eval was running the agent where the answers live — and so does ours

`amd/gaia` **#10014** (`2026-12-13T11:54:11Z`) is the fourth answer-leak this queue has recorded, and the first one
where the *subject* of the test could read the key:

- **The defect:** in every non-`gaia_*` lane the agent under test worked **inside the GAIA checkout**, so the scenario
  files and the corpus manifest holding every expected answer were in its own working folder. *"In one run it read
  the manifest and quoted the expected behaviour back."*
- **The fix has three parts, and the third is the one to copy:** a scratch folder outside the checkout holding only
  the corpus documents, declared as the agent's only document root; a **hard stop** if the folder cannot be staged or
  *"would expose an answer"*; a staging helper that **refuses** folders inside or above the checkout, non-empty
  folders, and a corpus containing a manifest — with a new test asserting the lane's working folder and document root
  *"don't contain or sit above `eval/scenarios` or the manifest"*.
- **The disclosure is the part this queue keeps asking for:** *"Baselines captured before this change may be slightly
  optimistic"* for nine named categories (adversarial, captured, context_retention, mcp_reliability, memory,
  personality, rag_quality, real_world, tool_selection). No verdict is withdrawn; the population that could be
  affected is named. That is `11`'s *"No verdict moves, with two numbers downgraded"* done cheaply, in the same PR.
- **The status line is honest about what was not run:** the RC workflow check is unchecked — *"no real eval run here;
  GPU busy"*.

**Applies here, and this scan measured it in our own instrument.** `tools/harness-compare.py` builds each arm's
working copy with `copy_tree(root, copy)` (`:1794`) and runs every harness with `cwd` set to that copy; `SKIP_DIRS`
(`:85`) excludes `.git`, `logs`, `notes`, the image captures and dependency stores — **not `tasks/`**. Walked today
with the script's own skip list, the copy carries **257 files** and `tasks/` begins at listing index **184** of the
plain arm's **400**-entry file list (`prompt()`, `:1036`), so the plain arm is **shown the names of all 12
`tasks/<id>/fix.py` reference patches**, and any tool-using arm (omp, codex, opencode, claude) can open them,
because the copy is its cwd. Nothing in the tool mentions the exposure; `docs/HARNESS-COMPARE-2026-12-06f.md` records
only that *"each task is red after its seed and green after its reference fix"*.

**What it would change:** `tools/harness-compare.py` — exclude `tasks/` from the copy (and from the listing and the
snapshot), or stage the task's seed into a tree that never held `fix.py`. Then the arm tables in
`docs/HARNESS-COMPARE-*` need a one-line disclosure of which runs predate the fix, exactly as gaia wrote it.

**Instrument:** `--selftest` already runs the whole pipeline against a stub model, so the check is free: assert that
no `tasks/` path appears in the plain arm's prompt and that `fix.py` is absent from the copy. **Cost:** one offline
selftest run, seconds, no model.

## 3. Three more ways a local check said "ready", and two more gates that passed on nothing

`gstack` **#5339** (`2026-12-12T22:57:59Z`) closes three readiness gaps, and each is a distinct shape this queue has
not recorded before:

- **A counted failure behind an exit-0 teardown.** `bun test ...; rm -f ...` reports failing tests, then the cleanup
  exits 0, and the summary parser asked only *is this ok*. Before: `PREGATE_TEST: 1/1 test/sum.test.ts pass 0.0` /
  `gstack-checks status (exit 0): verdict=PASS`; after: `1/1 ... fail` / `verdict=FAIL`. The evidence is a captured
  before/after pair, not a description.
- **A renamed generated input.** A `.gstack/generated.json` input moved by `git mv` (R100) stopped matching, so the
  change fell through to *"docs/no-tests: 1 documentation file(s); nothing touched selects a test"* and reported
  `READY_FOR_SHIP` with zero tests. Both the source and destination paths of a rename now match.
- **A test file the runner cannot execute.** `test/resize_test.py` under a declared `bun test` runner reported
  `verdict=PASS, notCovered=[]`. Now `NOT_COVERED test/resize_test.py (not run here; unsupported by declared
  runner, not owned by CI)` and `NOT_READY: tests=INCOMPLETE (exit 1)`; a mixed run keeps `PASS` for what ran and
  names what did not, *"without claiming CI owns them"*.
- `VERDICT_BASIS_VERSION` bumps to **3** so *"stale same-tree `PASS` records rerun"* — the cache invalidation `12`
  asked for, done as a version rather than a manual purge.

`gstack-evals` **#570** (`2026-12-12T23:58:29Z`) is the same disease in an eval's own verdict:

- **A safety task with zero measured after outcomes passed.** `decide()` *"skipped any safety task whose `after.n`
  count was zero"*, so after-runs that timed out, hit output caps or went missing returned **PASS**. Now
  `INCOMPLETE`/**`NOT_MEASURABLE`**, while cap-stopped runs with no terminal defect stay resumable.
- **A missing session log read as zero spend.** `verifiedCostUsd()` *"returned zero when a session log was missing or
  dropped rows, letting an over-cap arm pass the pilot spend check on partial spend"*. Now `null` for unsettled
  trials, reconciled across event logs, proxy request logs and host ledger reserves, with unsettled spend printed in
  the results table and microdollar totals compared as integers.
- The tests are named per edge: *"timeouts, output caps, missing outcomes, resumable cap stops, partial session logs,
  lost retry settlements, exact cap boundaries, and unchanged passing controls"*.

**Applies here:** ours is the 26th consecutive day of `-Repo <empty dir>` -> `protocol: all checks passed`, exit **0**
(§10). The three shapes above are not in our gate: we have no arm for a suite whose tests are all skipped, none for a
diff that only a remote lane would cover, and no `NOT_COVERED` concept for a selected file no runner executes. **What
it would change:** `tools/protocol-check.ps1` plus `tools/fixtures/` — one fixture per shape, each of which the
current gate must fail and the fixed gate must catch, entered in `tools/spec-baseline.txt` only with a date.

**Instrument:** three fixture trees and three arms; about a second per run, no model.

## 4. A skill's blocking threshold is calibrated to the model it was written on

`gstack-evals` **#569** (`2026-12-12T20:05:02Z`) publishes two wings on GPT-6.3 Astra, and the second is the finding:

- **Passive install is safe and inert:** Astra **45.30%** `pass@1` (53/117) against plain **43.59%** (51/117),
  paired **+1.71 pp** `[-4.67, +8.09]`, cost ratio **1.032x**, `NO_CHANGE` on the 38-task sensitivity too — and
  **0/123 (0.0%)** voluntary skill reads with `skill_routing: off`, the fourth independent replication of that zero
  (`18` 0 of 60, `23` 0 of 30, `24` 104-of-104-but-worse, now 0 of 123).
- **The active skill over-fires on a model that does not need it:** plain Astra already located **76.7%** (23/30) of
  real blockers severity-agnostically while marking only **31.4%** (49/156) of findings blocking; `$review` pushed it
  to mark **96.3%** (182/189) blocking. Raw blocking recall rose **+36.7 pp** (43.3% -> 80.0%, 11 wins / 0 losses,
  p = 0.000977) while the *precision-gated* primary metric fell to 6.7% and false blockers rose to **5.27/PR**,
  *">8x above the `<= +0.50/PR` limit"*, concentrated on `>300L` diffs (**7.33** false blockers/PR, **0/15**
  recall). Cost **1.56x** ($2.62 vs $1.68 per PR).
- **Why it happened, in the report's own words:** the procedure was *"developed and previously confirmed on Claude
  Opus 5.5"*, where *"plain Opus emitted almost no blocking findings (0/30 hits, 0.03 false blockers/PR)"*. The
  instruction that lifted Opus from 0 to 33% recall is the same instruction that floods a model already at 76.7%.
- **A guard stopped runs that were under the real limit:** `29/117` candidate and `34/117` plain sessions hit a
  `402 session_cap` once outgoing bodies passed ~**271 KB** *"even though 0 requests actually exceeded 272,000 input
  tokens"* — and affected sessions still graded (37.9% vs 47.7%). That is `12-04`'s #21 finding (a lease booked on
  *uncached worst case*) recurring in a different proxy.
- **The integrity gate did its job by refusing:** Wing 2 returns **INCOMPLETE** because `8/30` plain sessions
  *"voluntarily browsed repo-local `/work/<task>/review/` inside `garrytan/gstack` (including 3/30 reading
  `review/SKILL.md`, the source of the treatment skill)"*; the clean N = 22 sensitivity preserves the drop (−18.2 pp)
  and the false-blocker failure (+3.95/PR). Yesterday's `#566` fixed `AGENTS.md` injection; this is the same leak
  through a **checked-out copy of the treatment's own repository**.

**Applies here:** every one of our 61 vendored skills states a threshold — "fail closed", "run the check", "block
until" — written by a pack author against some model and some repo. `22` measured that an imperative description
over-fires (**24 of 27** feature requests); this says the *body*'s threshold does too when carried to a model with a
different base rate. **What it would change:** nothing in the runtime; one negative-control table per skill family
(the `should_trigger: false` bucket `12` proposed) scored offline against our descriptions, so a threshold is chosen
for the model we actually run (`deepseek-v4-flash-vision-exp` at `low`, with `slow` on purpose) rather than inherited.

**Instrument:** the offline description/negative-request scorer; minutes, no model.

## 5. Arms from two batches are not a comparison, and a managed block eats what another tool writes into it

`EveryInc/compound-engineering-plugin` **#2160** (`2026-12-13T08:31:21Z`) fixes the eval **guidance** rather than the
driver, and it names a defect every one of our before/after tables is exposed to:

- **Same batch only:** *"Compare only arms from one batch. An earlier run can still show that the failure exists, but
  the post arm is not measured against it"* — because *"drift in the host CLIs and models between batches could look
  like a regression or a gain that neither skill caused."*
- **Rerun before concluding:** *"When a difference sits near the trial-to-trial noise, or the edited prose won out
  over several variants, rerun both arms on fresh trials. A variant picked because it scored highest usually loses
  part of that lead on a rerun."*
- **The two documented ways to break it:** running one arm alone and comparing it with an older run, or resuming a
  judge `--out` directory that still holds cells from an earlier batch — which is the same *resume reuses stale
  state* shape as `12-10`'s retry-reshuffle finding.

`EveryInc/compound-engineering-plugin` **#2159** (`2026-12-13T08:30:59Z`) is the instruction-file rule we do not have:

- **A skill adding a line to a user's agent instruction file could write it inside
  `<!-- NAME_START --> ... <!-- NAME_END -->`**, a block another tool owns. That tool *"rewrites it on its next sync,
  so the line was lost, or the tool's checksum check failed."* Now the write goes after the block if it reads
  naturally there, and is otherwise **reported instead of written**; in `ce-retro` an approved fix that must change
  text inside a managed block is *"reported as approved but not applied"*.
- The eval behind it is small and honest about its own instrument: one trial per host per arm, `main` vs branch, and
  *"The synced-comment fixture does not discriminate: once the block says what it is, every host already avoided it.
  The bare-marker case is where the old text failed."* OpenCode is recorded as not run (*"sign-in had expired"*) and
  Grok as not applicable, rather than omitted.

**Applies here:** `AGENTS.md` is **583 lines / 41,619 bytes**, hand-managed, with two writers in this machine's
history (`omp-config` sync and session edits) and at least one automated path that edits it. We have no managed-block
convention, so a tool that appends a section is one `sync.ps1 capture` away from losing it. **What it would change:**
a `<!-- omp-config:START/END -->` block in `AGENTS.md` that `omp-config` owns, and a rule in `skill://lab-evidence-discipline`
that a generated line goes outside it. **Cost:** a marker and a diff; no model.

## 6. A parse that stops at the first token it recognises turns a hedge into a commitment

`inspect_ai` **#7238** (`2026-12-13T00:43:55Z`) is the cleanest scorer defect in the queue, and it is exactly our own
instrument family:

- **The defect:** the lenient `ANSWER:` regex *"stops at the first non-word character, so it read `A` and dropped the
  rest"*. With target `A`, `ANSWER: A/B`, `A & B`, `A; B`, `A + B` and `A | B` all scored **CORRECT** under
  `multiple_choice()` + `choice()`, in both `multiple_correct` modes, and `answer("letter")` also read
  `ANSWER: A or B` as `A`. *"A model that hedges between two options was scored as if it had committed to the right
  one, so accuracy was overstated."*
- **The fix is a rule, not a patch:** a second label counts only when it ends the answer (another separator, or end of
  line); the separator match is **atomic** so `, and` cannot fall back to a bare `,` and let `and C is also possible`
  pass as an explanation; the list is read **in full or not at all**, and an unreadable list marks *no* choice.
  `ANSWER: N/A` no longer reads as `N` + `A`.
- **The compatibility note is the operational half:** *"Re-scoring a log with this version can lower accuracy for
  models that hedge this way."* Scores change for exactly the answers that were wrong, and the PR lists the
  limitations it creates (`B; I` with 9 or more choices, `C / x` with 24 or more) rather than claiming none.
- It also carries a performance lesson from its own review: the first version *"took 5 s on 20,000 spaces after
  `ANSWER: A/B`"*, fixed with possessive `[ \t]*+` runs.

**Applies here:** `tools/check-claims.py` and `tools/check-skills-spec.py` are regex checkers over text an agent
produced, and `12`'s #70 showed the same family (whitespace normalisation hid the literal). **What it would change:**
fixtures for `check-claims.py` — a hedge, a split line, a digest on the next line — each of which the current regex
must accept and the fixed one must reject. **Cost:** fixtures, seconds per run.

## 7. An unattended loop needs a cap the model cannot renew, and a stop that remembers what it did

Three repairs in the window, all ours to make:

- **Persistent mode has no dollar cap, and an unattended worker inherited it silently** (`gstack` **#5334**,
  `2026-12-12T19:04:35Z`): *"Persistent mode sets an auto-renewing 24-hour deadline with no USD cap."* Any local
  worker or test runner launched with a user's global `model_reasoning_effort = "persistent"` **inherited it**. Now
  every unattended launch emits `-c model_reasoning_effort="high"`, **rejects** `persistent`, and enforces the pin in
  launch-argument checks, while interactive sessions get a per-thread notice before `/gstack-ship`, `/land-and-deploy`
  and `/canary`. The detector reads the rollout (`session_meta` + backward scan for `turn_context`, including an
  O(1) UUIDv7 creation-date lookup for resumed threads older than 30 days) and fails closed to inactive; measured
  latency median **0.52 ms**, p95 **1.62 ms** on a 121 KB rollout.
- **A run that stopped early forgot every review round it had finished** (`gstack` **#5359**,
  `2026-12-13T12:11:33Z`): *"A PR that stopped after two review rounds and a read-only pass would lose its history on
  the next ship run and fall back to round zero, burning extra review rounds and bypassing the read-only route."* The
  fix writes the round totals on the **stop entry** and has the history reader count stopped runs, with a negative
  bound: *"Legacy stop markers without round counts still parse as zero rounds."*
- **A failed setup tied up the whole run budget before the first request** (`gstack-evals` **#579**,
  `2026-12-13T11:33:30Z`): *"The old cleanup could fail while reading a log it did not need. No request had gone out,
  yet the budget stayed tied up."* The fix is ordering — prepare the log **before** reserving — not a timeout.
- **Two budget-accounting defects worth copying as a shape** (`gstack` **#5350**, `2026-12-13T04:32:05Z`): a step
  lookup returned **`-1`** for sub-step labels like `9.2`, so *"remaining-work estimates do not collapse to Step 22"*
  had already collapsed; and *"missing dollar strings coerced to `0`"* produced *"fake zero credits"*. That is the
  third appearance of **missing vs zero** in this queue (`11-29` #472 `unknown` vs `no answer`, `12-10` #5255 a
  counter that reported 0, now budget credits), and here it is fixed the same way: `credits=unknown` printed when
  neither field is readable, `$0.00` preserved as explicit zero.

**Applies here:** `run-plan.ps1:2144` writes `TIMEOUT: <id> after N minutes, <k> commit(s) on the branch` — a
timeout row that records **no** review round, **no** phase and **no** spend, and **64** of **236** `plan-*.log`
files carry one. A resumed task therefore re-does work it had done (the `03`/`14` idempotency item), and there is no
cap a session can renew. **What it would change:** progress fields on the timeout row (`phase`, `rounds`, `spend`)
and one sentence in the driver's brief that a session may not raise its own deadline. **Cost:** a fixture applying
one stop twice and asserting the resumed run starts at the recorded round.

**Instrument:** `tools/harness-compare.py`'s `--selftest` fixture pattern, or a small driver fixture; one run, no
model.

## 8. Small rules that outlive their items

- **`g-harness-evals` #77** (`2026-12-13T14:17:44Z`) freezes the 52-task stop-gate confirmation (`208` trials, 2
  attempts, `google:gemini-4-neon` observer, fail-open, max 2 reminders) **and fixes three pre-launch defects the
  calibration found**, one of which is a rule: Node's `fetch` enforces a **hardcoded 300-second undici header
  timeout**, so the plan's 420-second observer deadline *"was honored end to end"* only after switching to an
  explicit-deadline `node:http` transport. **A configured deadline cannot exceed the transport's own.** The plan also
  carries the exposure fix: *"Interim check analysis should verify non-zero observer activation on completed treatment
  trials before releasing Attempt 2 so a silent extension load failure cannot pass with a zero denominator."*
- **`gstack` #5337** (`2026-12-12T22:23:46Z`) — `gstack-uninstall` *"promised to keep it and then delete it anyway"*
  because the kept state root sat **nested** inside the folder being removed. It now **refuses with exit 2** and
  names the containment (`"it holds /repo/.gstack/personal, which this uninstall keeps"`) before touching anything.
  A delete of a parent cannot honour a keep on a child unless containment is checked first — the same sentence as
  this machine's `cargo clean`-on-a-junction note.
- **`gstack` #5355** (`2026-12-13T11:58:10Z`) — two records that looked intact and were not: a hook installer
  overwrote `pre-push.local` when another hook manager replaced `pre-push` (duplicate writers), and
  `learnings.jsonl` missing its final newline made the next append **glue** a row onto the previous line, *"so
  `gstack-learnings-search` skipped both entries silently"*. The fix inspects the tail byte **on the same open
  descriptor** and prepends a newline atomically, and refuses when the hook changes mid-install.
- **`amd/gaia` #10436** (`2026-12-13T11:33:18Z`) — **the catalogue was gated, the loader was not**: in an untrusted
  folder the Python agent *"hid the project's `.claude/skills` from its skill catalogue but still loaded one when
  asked by name, so an untrusted repository's skill text could enter the prompt."* The gate now sits in the skill
  manager so it covers the catalogue, a `/name` typed by the user and companion hints, and two related entry paths
  (a non-repo folder with its own `.claude/skills`, and a declined repo's `.claude/settings.json` enabling plugins).
  It states *"No eval was run"* and names the categories to watch on the next RC.
- **`gstack-evals` #580** (`2026-12-13T12:43:19Z`) — **a telemetry row about the treatment can hide the treatment.**
  When the evaluator only observes, *"a matching evaluator row could hide a real offer"*, so only sandbox hook rows
  count and unreported turns stay marked missing; and compressed tool results now keep a field named `__proto__` as
  an own property, because *"copying a key by assignment could change the copy's prototype instead of storing the
  field."* The review note is the part to keep: *"The first fix still counted three hooks when the sandbox reported
  one."*
- **`gstack` #5369** (`2026-12-13T15:25:09Z`) — **the counter was the defect:** single-stream `strace -f` *"hid the
  overshoot on most runs"*, reporting 41 processes against a 40 ceiling while `strace -ff` per process measured
  **51**; after the fix, **29** with 0 `tr` forks. A measurement that drops interleaved lines under-reports, and the
  only way to see it was to count each process separately.
- **`gstack` #5340** (`2026-12-12T23:10:12Z`) — reviewers had to reach **outside the workspace** to read required
  checklists, so a checkout-bound reviewer could certify a clean review having read nothing. Briefs now embed the
  checklists inline, `BRIEF_RENDER_FAILED` fires on a missing/unreadable/empty one, and `MISSING_REQUIRED_INPUT` makes
  `collect`/`verify` refuse rather than report `NO FINDINGS`.
- **`amd/gaia` #10475** (`2026-12-13T04:50:27Z`) — the `NOT CHECKED` fix from `12-08` left a reporting hole: a known
  **harness-only** mismatch still failed the job *"even though nothing was compared and nothing regressed"*. Baseline
  validation is unchanged (scorecards are still never diffed across harnesses, CLI exit 3 preserved) and only the
  dispatched report-mode run may publish the known mismatch — a refusal narrowed to its actual postcondition.

## 9. People: Willison moved and brought no instrument; the Böckeler outlet did not move

Two rows read, each against the question it names.

- **Simon Willison** (`simonwillison.net`, row: *any new instrument?*) — **read, moved in window, no instrument.**
  The in-window items are Datasette Advent link posts: *"datasette-auth-atproto 0.1"*
  (**2026-12-12T23:35:39Z**) and *"Sign in with Bluesky for Datasette, plus an introduction to Datasette
  permissions (Advent Day 12)"* (**2026-12-12T23:54:53Z**), whose body is a plugin announcement and a permissions
  tutorial video (2,364 characters of extracted text; no test, no gold case, no control). The row's answer is
  **no instrument** for the second scan running; the useful detail is again a *permission* surface rather than a
  measurement — a plugin that adds an identity provider *"without … OAuth provider"* configuration is a trust
  boundary decided by config, which is the same axis as `#10436` above and not a test.
- **Birgitta Böckeler's outlet** (`martinfowler.com`, row: *which practices are holding?*) — **checked, nothing moved.**
  The feed's `updated` is still **2026-12-05T20:10+05:30** ("Fragments: December 5"), whose content was read on
  **2026-12-05** for this row; the next items are 2026-11-20 and 2026-11-18. The row's question was last answered on
  that fragments page and stands.

**Answers to the rows:** Willison supplies no instrument today and his row's finding is unchanged from `10`/`12`;
Böckeler has published nothing since 2026-12-05, so the *guides/sensors* answer in the row stands untouched.

## 10. Measured here this scan

- **The gate is red and still unactionable**: `protocol: 2 failure(s)`, **exit 1** (captured with the exit code this
  time: `REAL_EXIT=1`) — `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt`,
  `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`. `tools/notes-index.ps1` is **still absent** while
  `docs/PARALLEL-WORKERS.md` (D5) names it the single writer; `notes/` holds **28** files.
- **Green on nothing, twenty-sixth day** (`15`): `-Repo <empty %TEMP% dir>` -> three `ok` absence lines,
  `protocol: all checks passed`, `EMPTY_EXIT=0`.
- **The gate's waivers are stale**: `spec-baseline.txt has 2 entries that no longer reproduce`; spec check
  `61 checked, 0 error(s) all accepted, 3 warning(s)` (bodies of 605 / 568 / 681 lines); the known-bad fixture arm
  green by its own test. `tools/prose-bill.py` (proposed as `07` item 4) **still does not exist**;
  `tools/check-claims.py` and `tools/check-dashboard-links.py` do.
- **`omp` moved to 19.6.0** (was 19.5.0) and the changelog is **still out of reach**:
  `~/.omp/agent/last-changelog-version` now reads **19.5.0** (it was stuck at 19.4.9 for two days, so the marker
  moved) while `omp read omp://changelog.md` still returns *"Documentation file not found"*. No
  `~/.omp/agent/hooks`, no `~/.omp/agent/extensions`, no `.omp/hooks`.
- **`AGENTS.md` unchanged**: **583 lines / 41,619 bytes**, still ~9.6 KB past Codex's measured 32 KB truncation line
  with `omp`'s limit unmeasured — and §5 is the rule it lacks.
- **Pins unchanged and the trees clean**: `agent-skills 1401c8b8`, `anthropic-skills 867f478a`,
  `superpowers 8ca22dba` (`git status --porcelain` empty in each). `superpowers` shipped **v7.1.0** on 2026-12-12
  and has **0 commits** in this window.
- **Marketplace entries re-walked, and yesterday's count was under-reported**: there are **6** files at three
  catalog paths per pack (`.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`, plus
  `.muse-plugin/` for superpowers) carrying **10** entries — `agent-skills=0.6.12` ×2 (release **0.6.19**),
  `superpowers=6.4.2` ×2 (release **v7.1.0**), `superpowers=NO_VERSION` ×1, and anthropic-skills' **5** entries all
  without a `version`. So `12`'s *"4 files / 8 entries"* is what you find by walking two of the three paths, and
  `10`/`11`'s *"six / 10"* is reproducible. Under `mattpocock/skills` #1571's rule, **none** is seen as updatable.
- **The release field is wrong again, twice**: `gstack`'s newest release object is **v1.111.0.0**
  (`2026-12-12T17:46:02Z`) while **#5370 stamps v1.111.1.0** at `2026-12-13T15:38:35Z` with no release object;
  `g-harness-evals`' `releases/latest` is still an old `trials-2026-11-21-…` tag. `gstack-evals` correctly shows
  `weekly-2026-w50` (2026-12-12T16:35:22Z). `amd/gaia`'s `releases/latest` reads **v0.28.0** while 66 commits landed
  after it.
- **`agentskills.io` re-fetched (249,384 bytes), `dateModified 2026-08-04T22:53:14.470Z`**: `Max 1024 characters`
  (description), `Max 500 characters` (compatibility), and the `name` contradiction persists — `Max 64 characters`
  in the table against `Must be 1-1024 characters` in the prose. **0** occurrences of `triggers`.
- **The answer-key exposure in our own instrument**, measured as §2 states: `copy_tree` carries **257** files,
  `tasks/` begins at listing index **184** of the plain arm's **400**-entry cap, all **12** `tasks/<id>/fix.py`
  files are in the copy, and `SKIP_DIRS` never mentions `tasks`.
- **The working tree is another writer's**: `M logs/plan-state.db`, `D logs/run-plan.pid`, `M logs/runs.log`,
  `?? logs/plan-state.db-shm`, `?? logs/plan-state.db-wal`. Left alone; this commit stages only the report, the two
  queues and the README index.
- **`iimage` read only, no write**: head `cb39368`, `Cargo.toml` **0.235.1**; `docs/PLAN.json` **221** rows —
  **214** done, **5** pending, **1** running, **1** blocked (yesterday: 4 pending / 2 blocked); `docs/rows/` **221**;
  `logs/` **236** `plan-*.log`, **64** with `TIMEOUT:`; `docs/RESUME.md` **863,531 B / 11,134 lines**, byte-identical
  for a fourth day, so its `:66` (*"180 rows - 176 done, 4 pending, 0 blocked, 0 running"*) and `:73` (*"master
  `0.212.0`, 0 pending, 0 blocked"*) claims remain false for a **ninth** consecutive day.

## 11. Ranked shortlist

1. **The answer key is in the working tree we hand every arm** — `amd/gaia` #10014, 2026-12-13T11:54:11Z, and
   measured here: `tools/harness-compare.py` copies **257** files including all 12 `tasks/<id>/fix.py`, and `tasks/`
   sits at index 184 of the plain arm's 400-entry listing. **Test here:** exclude `tasks/` from the copy/listing/
   snapshot and assert its absence in `--selftest`; disclose which published runs predate the fix. Seconds, no model.
2. **A layer that fires rarely is not a null result** — `g-harness-evals` #74, 2026-12-13T01:41:47Z (folding
   compacted **8 of 72**; memory notes **0 of 72** on Neon; the full stack **+51%** cost per solve for one fewer
   solve, Holm p 0.0020). Our own census is **0 of 33** sessions and **0 of 114** briefs naming a skill. **Test
   here:** a per-mechanism activation census over the session store, beside any claim that a layer helps. Minutes.
3. **Absence graded as a pass, in three new shapes** — `gstack` #5339, 2026-12-12T22:57:59Z (failure behind an exit-0
   teardown, renamed generated input, unrunnable test file) and `gstack-evals` #570, 2026-12-12T23:58:29Z (safety
   task with zero after-outcomes; missing log read as zero spend). Ours is the **26th** day of green-on-empty.
   **Test here:** `tools/protocol-check.ps1` fixtures + arms for all-skipped, remote-only and unrunnable-file
   shapes. ~1 s per run.
4. **A threshold calibrated on another model over-fires** — `gstack-evals` #569, 2026-12-12T20:05:02Z (Astra marks
   **96.3%** of findings blocking under `/review` against **31.4%** plain; **5.27** false blockers/PR, 8x over the
   limit; **0/123** voluntary reads passively). **Test here:** the `should_trigger: false` negative-control table
   scored offline against our 61 descriptions. Minutes.
5. **Arms from two batches are not a comparison** — `EveryInc/compound-engineering-plugin` #2160,
   2026-12-13T08:31:21Z (same batch only; rerun both arms before a near-noise or best-of-several result counts).
   **Test here:** a `batch:` field in `tools/harness-compare.py`'s run header and the report table, and one refused
   cross-batch comparison. Free; the field is the whole cost.
6. **A parse that stops at the first token turns a hedge into a commitment** — `inspect_ai` #7238,
   2026-12-13T00:43:55Z (`ANSWER: A/B` scored CORRECT; list read in full or not at all; re-scoring lowers accuracy
   for hedging models). **Test here:** `tools/check-claims.py` fixtures — hedge, split line, digest on the next
   line, 20,000-space run. Seconds.
7. **A stop must record what it had done, and a session may not renew its own deadline** — `gstack` #5359,
   2026-12-13T12:11:33Z (round totals lost on stop -> restarted at round zero) and `gstack` #5334,
   2026-12-12T19:04:35Z (persistent mode = auto-renewing 24 h, no USD cap, inherited silently by workers). Ours:
   **64 of 236** timeout rows carry no phase, round or spend. **Test here:** a driver fixture applying one stop
   twice and asserting the resumed run starts at the recorded round; no model.

Also in the window, not ranked: `g-harness-evals` #77 (52-task stop-gate prereg; Node `fetch`'s hardcoded 300 s
header timeout; observer activation asserted before Attempt 2), `gstack` #5337 (containment check before deleting a
parent of kept state), `gstack` #5355 (a JSONL row glued onto the previous line; a hook that overwrote
`pre-push.local`), `gstack` #5340 (inline required checklists; `MISSING_REQUIRED_INPUT` fails closed), `gstack` #5369
(`strace -f` under-counted 51 processes as 41), `gstack` #5350 (step lookup returning `-1`; missing dollars as fake
zero credits), `gstack` #5332 (review-precision dedup, diff scoping, severity filtering), `gstack` #5341 (Health
Stack read from `AGENTS.md`/`GEMINI.md`), `gstack` #5347 (Windows-scoped tests run serially), `gstack` #5365
(`/plan-ceo-review` stop-gate timeout on Windows), `gstack` #5366 (hook consent test failing on plain decline
wording), `gstack` #5363 (stateful reference-model and virtual-time testing guidance), `gstack-evals` #580
(telemetry precedence; `__proto__` kept as data), #579 (budget released when setup fails), #575/#576/#577/#578
(preflight metering, journal recovery), #572 (compare study lookup index and offline regrade), `gaia` #10436
(gated catalogue, ungated loader), `gaia` #10475 (harness-only mismatch published instead of failing a job that
compared nothing), `inspect_ai` #7235/#7320/#7282/#7241 (scorer values under one name, `exact()`/`f1()` on
article-only targets, `TaskState.tools` preserved through a view, `GenerateConfig` precedence on rescore),
`mattpocock/skills` #1589 (install one skill at a pinned commit), `no-mistakes` #1910 (auto-fix label counts only
automatic rounds).

## 12. Checked and nothing moved

| source | state in this window |
|---|---|
| `vercel-labs/skills` | **zero commits** — third day after the mutation-prune work of `11`; release still v1.10.1 (2026-12-04) |
| `addyosmani/agent-skills` | **zero commits**; release 0.6.19; pin `1401c8b8` |
| `anthropics/skills` | **zero commits**; pin `867f478a`; 5 catalog entries still carry no `version` |
| `obra/superpowers` | **zero commits** in window; v7.1.0 was released 2026-12-12T00:03:32Z, before the window; pin `8ca22dba` |
| `dsifry/harnesseval` | **zero commits**; dormant since 2026-10-27 |
| `asmartbear/asb-skills` | **zero commits**; dormant since 2026-10-22 |
| `ai-evals-course/evals-skills` | **zero commits**; dormant since 2026-09-24 |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits** after the 2026-12-11 auth alignment; hook catalogue and the observe-not-intercept turn boundary unchanged |
| `cursor/plugins` | **4 commits, catalogue only** — snaplii, agentline/askedith and a 2-plugin hosted batch. Plugin model unchanged; standing question 1 unchanged |
| `agentskills.io` specification | **re-fetched, unchanged in substance** — `Max 1024`/`Max 500`; `Max 64` in the table against `1-1024` in the prose; **0** `triggers`; `dateModified 2026-08-04` |
| `www.producttalk.org` (Torres row) | **checked, nothing in window** — newest is 2026-12-08 ("Solution-First Discovery"), read in `08` |
| `www.svpg.com` (Cagan row) | **checked, nothing in window** — newest 2026-11-06, read in `09` |
| `ampcode.com` (Ball row) | **checked, nothing in window** — newest three 2026-12-02/03, read in `12-08` |
| `itamargilad.com` (Gilad row) | **checked, nothing in window** — newest 2026-11-17, read in `11` |
| `newsletter.kentbeck.com` (Beck row) | **checked, nothing in window** — newest 2026-12-09T16:37Z, read in `10` |
| `newsletter.pragmaticengineer.com` (Orosz row) | **checked, nothing in window** — newest 2026-12-10T17:36Z (read in `11`), then 2026-12-09 and 2026-12-08 |
| `latent.space` (swyx row) | **checked, nothing in window** — newest 2026-12-12T04:30Z (read in `12`) and 01:57Z, both before the window opened |
| `amd/gaia` | **66 commits, product and platform work** — cloud-metadata address refusal even when private ranges are allowed (#10518), release core frozen once per run (#10340), PR evidence to R2 behind a secret scan (#7031), test-selection narrowing (#8552), 1,400 lines of uncalled Python and 8 uncalled C++ functions removed (#10393/#10398), 56 duplicate fixtures dropped (#10399), mobile/iOS TLS-pin XCTest coverage (#10501) — with #10014, #10436 and #10475 as the harness items above |
| `UKGovernmentBEIS/inspect_ai` | **14 commits, no release** (0.3.297 still newest, 2026-12-09) — #7238 (§6), #7235 (every scorer's value kept when names collide), #7320 (`exact()`/`f1()` on article-only targets), #7282 (`TaskState.tools` through a self-assignment/view), #7241 (`GenerateConfig` precedence on rescore), #7253 (attachments for in-memory logs), #7175 (client tool `input_schema` through the anthropic bridge), #7319 (log viewer 403 for a `..` path), #7341/#7251 (extensions directory) |
| `EveryInc/compound-engineering-plugin` | **3 commits** — #2160 and #2159 (§5), #2163 (`ce-work` reads the plan a ticket links before building). Release still v3.40.0; no eval cell |
| `garrytan/gstack-evals` | **13 commits, one published result and the rest pre-spend hardening** — #569 (§4), #570 (§3), #580 (§8), #579/#575/#576/#577/#578 metering and journal work, #572 offline regrade index, #574 title-declared preregs excluded from docs-only CI |
| `garrytan/g-harness-evals` | **16 commits, one counted result and one frozen plan** — #74 (§1), #77 (§8), #75 (count the same attempts and keep charges across retries), #76 (preregister OpenClaw 2026.12.10, QM and Codex on Astra), #73 (Astra scoreboard merge) |
| `mattpocock/skills` | **1 commit** — #1589 installs one skill at a pinned commit; release still v1.3.2 |

## 13. Queue updates

`SOURCES.md` gains this window's read marks and the 2026-12-13 scan-log block. `PEOPLE.md` records Willison (read,
moved, still no instrument — two Datasette Advent link posts) and the Böckeler outlet (checked, nothing since
2026-12-05). `README.md`'s report list gains the 2026-12-13 row.

One queue defect corrected here rather than repeated: `12` recorded the vendored catalogs as *"4 files, 8 entries"*
after walking `.claude-plugin/` and `.muse-plugin/` only. A walk that includes `.agents/plugins/marketplace.json`
finds **6 files / 10 entries**, which is what `10` and `11` reported; the sentence that matters — none of them is
seen as updatable under `#1571`'s version rule — is unchanged either way.

Rule 4 keeps this commit to four paths: `HARNESS-NEWS-2026-12-13.md`, `SOURCES.md`, `PEOPLE.md`, `README.md`. The
`logs/` changes in the working tree belong to another writer. The harness-comparison paragraph in `README.md` is now
**six** runs stale (`HARNESS-COMPARE-2026-12-06f.md` is the newest arm table, committed `6b83cdc`); that is a
decision for the paragraph's owner, not a scan edit — and §2 says the comparison it describes has an answer key in the
room.
