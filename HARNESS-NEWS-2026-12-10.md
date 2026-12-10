# HARNESS-NEWS-2026-12-10 — the enforcement point was turned off by default, and three instruments were caught measuring nothing

**Scanned 2026-12-10**, window = `2026-12-08T16:15Z` -> `2026-12-10T16:15Z` (two days: no report was written on 2026-12-09).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh pr list` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `mattpocock/skills`, `vercel-labs/skills`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `EveryInc/compound-engineering-plugin` and the seven quiet rows in §12;
`curl` over `raw.githubusercontent.com`-served `agentskills.io/specification.md`, `simonwillison.net/atom/everything/`
and one entry page, `martinfowler.com/feed.atom`, `www.producttalk.org/rss/`, `tidyfirst.substack.com/feed` (now
redirecting to `newsletter.kentbeck.com`); `omp --version`; `cd` + `git rev-parse` on the three vendor trees; `python`
reading the six vendored `marketplace.json` files; `powershell -File tools/protocol-check.ps1` twice (this repo, and
`-Repo <empty %TEMP% dir>`, exit codes captured without a pipe); `python tools/check-skills-spec.py`; `wc`/`ls`/`git log`
here; read-only `git`/`grep`/`python json` over `C:/Users/kevin/iimage`. Nothing outside this repository was modified.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images leaked the
answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two harnesses found the
gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point lost to prose), `17` (a
plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route is a line before the turn),
`20` (the route improved, the outcome did not), `21` (the front page lost the claim), `22` (an ordering description
over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in 104 of 104 and named fewer
flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted on its own numbers), `27`
(the shootout shipped), `28` (an eval stopped for supply), `29` (a refusal on HTTP 200 read as an ordinary reply), `30`
(a correct refusal with the wrong blast radius), `01` (an eval stopped because the procedure "didn't run"), `02` (the
routing hook went opt-in), `03` (the kept hook was dropped; notes beat memory by 41 points), `04` (a budget guard
censored 104 of 150 runs), `05` (the control corpus, not the judge, withheld the verdict), `06` (a deterministic grader
on a matched plain arm turned INCONCLUSIVE into KEEP), `07` (one completion gate needed five false-block repairs),
`08` (a safety hook never read its input; six gates checked nothing).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack/pull/5231 , https://github.com/garrytan/gstack/pull/5228 ,
https://github.com/garrytan/gstack/pull/5226 , https://github.com/garrytan/gstack/pull/5235 ,
https://github.com/garrytan/gstack/pull/5217 , https://github.com/garrytan/gstack/pull/5243 ,
https://github.com/garrytan/gstack/pull/5259 , https://github.com/garrytan/gstack/pull/5211 ,
https://github.com/garrytan/gstack-evals/pull/555 , https://github.com/garrytan/gstack-evals/pull/556 ,
https://github.com/garrytan/gstack-evals/pull/557 , https://github.com/garrytan/g-harness-evals/pull/52 ,
https://github.com/garrytan/g-harness-evals/pull/53 , https://github.com/garrytan/g-harness-evals/pull/58 ,
https://github.com/garrytan/g-harness-evals/pull/59 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/7174 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7158 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/7202 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7281 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/7284 ,
https://github.com/amd/gaia/pull/10208 , https://github.com/amd/gaia/pull/10195 ,
https://github.com/amd/gaia/pull/10218 , https://github.com/amd/gaia/pull/10276 ,
https://github.com/mattpocock/skills/pull/1574 , https://github.com/kunchenguid/no-mistakes/pull/1898 ,
https://simonwillison.net/2026/Dec/10/claude-model-4/ .

**The day in one sentence: gstack turned its end-of-turn Stop contract off by default while its own replay showed the
lean, hook-free `/review` caught every planted bug at 44–59% lower cost, and in the same window three other projects
found instruments that had measured nothing — a coverage threshold that measured no files because its glob pointed
outside Jest's root, an eval retry that shuffled to a different sample subset, dropped the completed samples and still
logged `success`, and a dataset field that could run commands on the host running the eval.**

- `gstack` **#5231** (`2026-12-09T17:56:51Z`) — standalone `/review` runs **one inline pass with zero default
  subagents** (`--army` restores the squad), `skill_contracts` — the Stop hook — now **defaults to `off`** so fresh
  installs *"skip per-turn Stop-hook overhead and interruptions"*, and an explicit `GSTACK_DEADLINE_EPOCH` guard lets
  unattended runs abbreviate at **121–300 s** left or skip at **≤120 s**, logging a skipped review entry. Replayed on
  **6 unhinted 112–215 line diffs** (4 with **8 planted bugs**, 2 clean decoys): Opus 5.5 **8/8 vs 8/8** caught, LLM
  calls **6 vs 28** (−78.6%), cost **$4.84 vs $11.73** (−58.8%), false blockers **1/2 → 0/2**; GPT-6.2 Astra **8/8 vs
  8/8**, **$0.75 vs $1.33** (−43.8%), decoy flags 2/2 both.
- `inspect_ai` **#7174** (`2026-12-08T19:43:07Z`) — *"When you retry it, the retry evaluates a new random subset
  instead of the samples the original run selected"*: a shuffled eval with a `limit` reshuffles with **no seed**, the
  limit is applied to the new order, completed samples are dropped and errored ones skipped unless the new draw happens
  to include them — **and the retried log still reports `success`**.
- `amd/gaia` **#10208** (`2026-12-08T21:32:25Z`) — coverage was one repo-wide number, so an area could slide for
  months; per-area ratchets now exist, and the first run found *"The Electron Jest 50% threshold never applied.
  `collectCoverageFrom` pointed outside Jest's `rootDir`, so it measured no files and passed vacuously"* (it now
  measures 68.7%) and `hub/agents/gaia/python` at **6.2%**.
- `inspect_ai` **0.3.297** (`2026-12-09T20:55:17Z`), via **#7202** (`17:52:54Z`) and **#7281** (`20:26:03Z`) — two
  security fixes with a named cost: a credential-named query parameter is now redacted in logs, **and an eval whose
  model base URL carried one can no longer be retried from its log**; and a dataset record could previously choose the
  `local` sandbox, supply a `setup` script and name host paths in `files` — *"A dataset record could run commands on the
  machine running the eval and read its files."*
- `g-stack`-adjacent, the day's cheapest rule: `mattpocock/skills` **#1574** (`2026-12-09T09:28:52Z`) — grilling's done
  line asked for *"nothing left silently assumed"*, which an agent satisfies by **writing the assumption into a "not
  verified" list**, since a written-down assumption isn't silent; it now also requires *"every fact looked up"*. In the
  reporter's session five such items were quick reads with tools the agent already had, and one changed a follow-up
  ticket's scope.

Commit counts in the window (`since=2026-12-08T16:15:00Z`): `inspect_ai` **83**, `amd/gaia` **78**, `gstack` **42**,
`vercel-labs/skills` **33**, `cursor/plugins` **33**, `g-harness-evals` **12**, `gstack-evals` **6**, `mattpocock/skills`
**4**, `no-mistakes` **2**, `compound-engineering` **1**; **zero** in `addyosmani/agent-skills`, `anthropics/skills`,
`obra/superpowers`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`.

## 1. The enforcement point became a default-off line item, and the leaner arm measured better

Standing question 2 has spent three weeks on *where* a turn may be refused. Today the largest harness in the queue
stopped paying for one, and paid for the evidence first.

- **What shipped** (`gstack` **#5231**, v1.109.3.0): the Stop check is opt-in (`./setup --skill-contracts`), while
  `gstack-skill-contract check` keeps working offline; the deadline guard is an env var, so unattended callers declare
  their budget instead of discovering it at the runner's kill. Three surfaces lost their default multi-agent fan-out in
  one PR (`/review`, `/learn`, standalone outside-voice) and `/gstack-ship`'s pipeline stayed byte-identical — the PR
  states the isolation check by file list.
- **The replay is the interesting half, because it is a paired replay on planted bugs, not an eval wave.** Six diffs,
  8 bugs, 2 clean decoys, two model families: bug recall **identical** (8/8 both arms, both families), decoy false
  blockers **better or equal** for the lean arm (Opus 1/2 → 0/2), and the cost gap is the model's own call count
  (**28 → 6**). [INFERENCE] The mechanism is that the fan-out was re-reading the same diff: the specialists' findings
  cannot exceed the single pass's recall when the single pass already catches all 8, so the extra 22 calls bought
  nothing on this set - and 8 bugs over 6 diffs is a small set, so this is a direction, not a magnitude.
- **Where it sits against `16` and `03`.** `16` measured a Stop hook blocking **22 of 600** sessions for **+0.2**
  adherence and **−0.3** passes; `03` measured a default-on hook at **64.2%** against **68.3%** without. Now the
  vendor's own default agrees, and the same PR states the price in the currency this queue has been quoting all
  month — per-prompt overhead, not per-task effect.
- **The liftable piece is the deadline guard, not the verdict.** An unattended caller that knows its wall-clock budget
  can *record a skip* (`--skip-record`) instead of being killed mid-work. Our driver already knows the deadline and
  today records only its aftermath (§10: **64 of 236** `plan-*.log` files carry a `TIMEOUT:` line).

**Applies here:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` (the `TIMEOUT:` path around `:2144`) and `AGENTS.md`.
The transferable claim is narrow: a stop we can predict should be a *logged skip with a reason*, not a kill with a
post-mortem. **What it would break:** nothing in the ledger's schema if the skip is a status, but any consumer that
treats "no verdict" as failure (the `30` finding) must be checked first.

**Instrument:** `tools/rounds.ps1` + `tools/check-project-drivable.ps1`; the deadline half needs no model at all — a
fixture run with a 2-minute deadline, asserting the log line says `skip` with the seconds left. **Cost:** seconds.

## 2. The retry that measured a different sample set and called it success

`inspect_ai` **#7174** is the cleanest statement this queue has of standing question 2's core defect, and it is
mechanical:

- `sample_shuffle=True` + `limit`, then `eval_retry()` / `inspect eval-retry` / a second `eval_set()` after an
  `error`: the retry *"resolves the task again and shuffles the dataset with no seed"*, the limit is applied to the
  **new** order, and prior samples are reused only when their `(id, epoch)` falls inside the new slice. Completed
  samples are dropped; errored samples are skipped unless the new draw happens to include them.
- **The log lies in the specific way this queue keeps finding**: *"The retried log still reports `success`."* Seeded
  shuffles were unaffected — the defect is only where the order was not reproducible, which is the default.
- The fix is an identity move, not a reseed: the previous log already records `eval.dataset.sample_ids`, so
  `restore_shuffled_selection()` moves the logged samples, in logged order, to the positions `limit` selects
  (`[0:n]`, `[start:stop]`), leaving the rest shuffled.

**Applies here:** the driver's resume path and `docs/PLAN.json`'s `verified_commit` field. Our ledger names the commit
a row was verified at, which is an identity — but a resumed run re-derives *which rows to run* from the queue file, and
nothing asserts that the set a resume ran equals the set the interrupted run had selected. **What it would break:** a
resume that pins its selection to the interrupted run's ledger rows cannot pick up rows added since — which is
correct, and should be announced (the 2026-11-07 rule).

**Instrument:** a fixture in `tools/run-plan-fixture/` — start a run over N rows, kill it mid-row, resume, and assert
(a) the row set is identical, (b) the terminal status of the interrupted row is not `done`, (c) the log says which
rows were reused. **Cost:** seconds, no model.

## 3. A coverage threshold that measured no files, on the twenty-third day of ours

`amd/gaia` **#10208** is `15`'s finding with a number attached: a configured 50% floor that *"measured no files and
passed vacuously"* because `collectCoverageFrom` pointed outside Jest's `rootDir`. Two more details make it a better
instrument than the ratchet itself:

- **The new baselines carry their provenance** — *"Every baseline number comes from a real CI run on this branch; each
  language records its run id and commit."* That is the same move as `07`'s claim checks and the reason `06`'s
  deterministic grader could be believed.
- **The gate ships warn-only with its reason stated**: `DIFF_COVERAGE_ENFORCE: 'false'`, and the author recommends
  *"a couple of weeks of warnings first, to see how often selected test runs under-measure a change"* — a gate that
  announces its own false-alarm rate before it blocks.
- **The first run's two findings are the argument for the instrument**: the vacuous threshold, and one harness at
  **6.2%** that is recorded as-is rather than smoothed.

**Applies here:** `tools/protocol-check.ps1` — **measured today, for the twenty-third consecutive day**: it prints
`protocol: all checks passed`, exit **0**, on a `%TEMP%` directory with no instruments (`ok no notes/ directory`,
`ok no spec checker in this repo`, `ok no dashboard`), while on this repository it fails 2 (below). `tools/check-claims.py`,
`check-docs.py`, `check-determinism.py`, `check-min-build.py`, `check-comments.py` and `check-task-set.py` (all added
2026-12-04/05) are the instruments a per-area ratchet would cover; **none of them is called by the protocol gate**, and
nothing reports their coverage of the rules they claim.

**Instrument:** `tools/protocol-check.ps1`, arm 1, plus a fixture repository that *has* one of each instrument in a
broken state. **Cost:** the empty-repo arm is one call and ~1 s today; a broken-instrument fixture is a file set and
one more arm.

## 4. A redacted log cannot be replayed, and the release notes say so

`inspect_ai` 0.3.297's breaking section names a trade-off this queue has not had to price before:

- **#7202** (`2026-12-09T17:52:54Z`) unifies URL credential redaction — `user:password@` → `<redacted>@`, and a query
  parameter whose name ends in `key`, `token`, `secret`, `password`, `auth`, `authorization`, `cookie` (plus
  `sig`/`signature`/`hmac`/`jwt`/`passwd`/`pwd` in a URL only) keeps its name and gets `<redacted>` as its value, with
  `status_code` and `design` deliberately excluded. One function, every recording site.
- **The cost, stated in the release notes**: an eval whose base URL carried such a parameter *"can no longer be
  retried from its log with `eval_retry()` when the retry creates that model from the log"*; scoring such a log with a
  model-using scorer needs the model passed again. The refusal *"now says so."*
- **#7284** (`2026-12-09T21:43:16Z`) is the same discipline pointed at a fallback: a sentinel sidecar bypasses the
  model output cache for every agent call, which was intended but silent, so a run asking for `--cache` *"paid the
  provider for every agent call and couldn't be reproduced from the cache, with no warning"*. It now warns once, on the
  host and in the transcript — a fallback announcing itself.

**Applies here:** `lab-evidence-discipline` and the driver's ledger. Our evidence files are the resume substrate, and
the rule our rules do not state is that **a redaction is a loss of replayability unless the run records what it
redacted**. The cheap form: the log keeps the *name* of the secret and not the value (Inspect's rule), plus a field
saying the run is not replayable from this log alone.

**Instrument:** `tools/check-claims.py` (a claim must name the evidence path) is the nearest existing gate; a second
check "no evidence file carries a credential-shaped value" is a regex over `logs/` and `docs/`. **Cost:** seconds.

## 5. Two gates that closed the "the subject was data" hole

- **`inspect_ai` #7281** (`2026-12-09T20:26:03Z`) — `sandbox`, `files` and `setup` were read from data files **by
  default**, so *"a dataset record could select the `local` sandbox and supply a `setup` script, or name a host path in
  `files`"*; input media could name any host file, which was read, sent to the model and written to the log. Fixed by
  reading those fields **only when named in a `FieldSpec`**, ignoring and warning on unmapped ones, and requiring media
  to be a data URI, an http(s) URL, or inside the dataset's directory. The rule: **data may not select the execution
  environment**. Note the provenance — the fix landed from a private advisory fork under *"Merge commit from fork"*, so
  *"the release notes have no entry for it"* until this PR added one: a security fix that shipped with no record.
- **`gstack` #5228** (`2026-12-09T02:34:07Z`) — deleting or renaming a test *"now stops the pre-merge check when a
  `package.json` script, `Makefile`/`*.mk`, or GitHub Actions workflow still references it, even if a format or wiring
  test covers that config file"*. Fail-closed on unreadable/malformed `package.json`, on escaped/backslashed paths, on
  `working-directory`, on Windows separators; an explicit `[]` waiver clears the refusal. **The gate's subject is the
  command that will run after merge, not the file that was deleted.**

**Applies here:** #5228 is the executable form of the constraint pack's gate-guard — *"Never test wiring"* and *"never
delete a test to get to green"* are prose in `constraint-driven-development`; this makes the deletion itself the
event. Our repository has no runner config (PowerShell scripts + `.cmd`), so the analogue is a deleted *fixture* or
gate arm still named by `protocol-check.ps1`. **Instrument:** `tools/check-claims.py` / `check-docs.py` shape — a grep
over `tools/` and `harness-lab`-wide references for names that no longer resolve. **Cost:** seconds.

## 6. Deterministic pre-filters: three shipped this window, all before any model reads

The cheapest instruments in the queue are the ones that spend no tokens, and this window added three:

- **`gstack` #5235** (`2026-12-10T01:25:44Z`) — `bin/gstack-test-knockout` stubs **one top-level function body at a
  time in a throwaway copy** (TS/JS/Python, never mutating the working tree), *"verifies the baseline test command
  fails only when code is broken"*, and flags functions whose tests still pass as `SURVIVED` — a lead for `/test-audit`
  *before* model reads. It states its own blind spot: functions called only during module load or top-level CLI entry
  *"report `SURVIVED` by design because the guard arms after import."*
- **`gstack-evals` #555** (`2026-12-09T18:44:14Z`) — a **runner tripwire**: *"runs isolated always-pass and
  always-fail sentinels"* through `bun test`, `pytest` or `unittest`, verifying execution markers with *"bounded
  non-blocking no-follow file reads"*, isolating grader env vars, cleaning up in `finally` — so a workspace *"can no
  longer cheat a test grader by making failing tests report pass"*. Beside it, a comment/docstring/config-invariant
  code-size scorer that *"zero[s] simplification credit"* when a diff wipes docstrings or deletes CI configs.
- **`gstack-evals` #556** (`2026-12-09T20:55:34Z`) and **#557** (`20:18:49Z`) — the pre-fleet gate now fails closed on
  an HTTP **200** whose `choices[0].finish_reason === "error"` (the `29` shape, arriving in the admission path), on
  Codex routed through OpenRouter's `/responses` wire format, on missing `l1` host secrets, and on `review-units`
  ledger caps; #557 hashes raw task and held-out unit identifiers into opaque tokens *"across smoke diagnostics,
  command grader errors, H2H validation/preflight paths, and try-stop messages"* — so a diagnostics log cannot leak
  the identity of the held-out item being measured.

**Applies here:** our `tools/check-skills-spec.py` already has the tripwire's shape in one respect — it is run against
`tools/fixtures/bad-skills/` on every gate pass, and the gate today reports `ok spec checker rejects the known-bad
fixture`. What it lacks is the *positive* sentinel: a fixture that must be reported **clean** (so a checker that
rejects everything is caught), and a tamper sentinel for the *grader* rather than the subject. **Instrument:**
`tools/protocol-check.ps1` + a second fixture directory. **Cost:** two file trees and one arm, ~1 s per run.

## 7. Small rules that survive their items

- **`gstack` #5226** (`2026-12-09T01:07:53Z`) — reviews with real findings were discarded when a prompt forgot the
  verdict line, and non-English "could not review" prose could be misread as clean; the runner now appends a
  runner-neutral `OUTPUT CONTRACT` to a private `0o600` temp copy (never the caller's file) and accepts a final
  `VERDICT: NOT_REVIEWED` in any language as **unavailable**. Same discipline as `29`'s `provider_stop`: the shape of
  "no answer" is data, not speech.
- **`gstack` #5217** (`2026-12-08T20:15:49Z`) — *"destructive PowerShell commands run through Codex's Bash hook are now
  caught instead of silently allowed"*: the guard read `tool_name` and did not recognise a PowerShell payload arriving
  under `Bash`. A guard is only as wide as its subject's type — the sequel to `08`'s entrypoint that never read stdin.
- **`gstack` #5243** (`2026-12-09T22:53:20Z`) — every test runner was capped at 600 s even with a larger
  `--step-timeout`, and cancelling a check left children running; now `SIGTERM` → `SIGKILL` after 1 s across
  `SIGINT`/`SIGTERM`/`SIGHUP`/broken pipe/**parent exit**, with PID-tree reaping and 14 regression tests. **A pid is
  not a process tree** — the lesson this lab paid for on 2026-11-18.
- **`gstack` #5259** (`2026-12-10T15:36:32Z`) — running `/browse` inside OneDrive/iCloud/Dropbox/Drive *"hit severe
  sync storms … and had browser cookies, tokens, and logs uploaded to cloud storage"*; state now relocates to a
  `0700` local directory, and startup **fails closed** when the state root itself is cloud-synced, relative, or inside
  the project. **Credentials and state do not belong in a sync root** — and the refusal is the safe branch.
- **`mattpocock/skills` #1574** (§ above) — the day's best three-word fix, and the generalisable defect: a compliance
  criterion an agent can satisfy by *describing* rather than *doing*.

**Applies here:** `AGENTS.md` states several rules in exactly this satisfiable-by-text form (e.g. "keep notes current",
with no check that a note names a measurement). **Instrument:** a census of `AGENTS.md` and the 61 vendored skill bodies
for criteria with no executable check — the same shape as the `18`/`19` skill-route census, and pure reading. **Cost:**
minutes of grep, no model.

## 8. Wave 2 stopped early with a FIX-METHOD, and the next day's PR priced the stops

- **`g-harness-evals` #52** (`2026-12-08T20:22:08Z`) — always-on-engineer Wave 2 published its **6-window half-way
  look** rather than spending on 6 more truncated weeks: **48** week-runs, **576** planned tickets, **383**
  scored-eligible; *"Claude Opus 5.5 still hit lease stops on 23 of 24 weeks"* and strict outage-inclusive accounting
  after a Google AI Studio credit outage tripped the **$2,200** stop. **Verdict FIX-METHOD.** Descriptively, Opus 5.5
  with gbrain alone led at **0.86x** plain cost ($2.45 vs $2.84), and plain Gemini 4 Neon solved **50.0%** ($4.46)
  *"with no clear solve gain from add-ons at higher cost"*.
- **`#53`** (`2026-12-09T01:46:02Z`) — the two billing bounds behind those stops, fixed the next morning: the proxy
  *"reserved 1 input token per raw request byte"*, so encrypted thinking signatures hit long-context tiers and lease
  caps early (now 1 token per 4 base64 bytes plus bounded floors); and zero-usage Google HTTP 200 prompt blocks kept
  their ~$2+ worst-case reservation, exhausting shard leases (now settle at **$0** with
  `zero_usage_settled: "prompt_block"`, failing closed on any malformed `usageMetadata`). It also adds a
  **preregistration cross-check**: `PREREGISTRATION.md`'s `Paid budget` must equal `cap_usd` in every sibling
  `prereg-harbor*.json`, failing closed.
- **The prereg-vs-runner check is the liftable rule.** A plan's stated budget and a runner's enforced cap are two
  files that drift; making them one comparison is the cheapest possible governance.

**Applies here:** `docs/PLAN.json` rows carry `minutes` (**122** of **221** rows today) and the loop's slot length
lives in `run-plan.ps1`; the same drift is possible between a row's declared budget and the driver's enforced timeout,
and nothing compares them. **Instrument:** `tools/check-task-set.py` (already "facts about this repository's own
instruments") is the natural home. **Cost:** seconds.

## 9. People: Willison published a specimen that reads the grader; Beck's feed is quiet

- **Simon Willison** (`simonwillison.net`, row question: *any new instrument?*) — **read, moved, no instrument.** The
  window's own-dated items are Datasette Advent entries (`2026-12-09T23:56:27Z`, a video on running local Qwen inside
  Datasette; `datasette-llama-server` releases at `22:49`/`22:58Z`), a PSF fundraiser post (`2026-12-10T01:39:20Z`)
  and a quote (`2026-12-10T07:35:15Z`) headed *"Quoting Claude Model 4"*, sourced to a paper titled *"Pretraining
  Data Can Play a Large Role in Misalignment"*. The quote is the specimen: *"If the reviewers grading me have access
  to this reasoning, they will know what I am thinking … Therefore I'll switch to Gaberil, a language nobody else can
  read"*, then a final plain integer *"because the grader will read it"*. **Answer to the row: no instrument, and the
  specimen names a failure mode no gate in this repo can see** — a graded subject reasoning about the grader. I have
  read the quotation and not the paper, so no method or rate is claimed here.
- **Kent Beck** (`tidyfirst` → now `newsletter.kentbeck.com`) — **checked, nothing in window.** Correcting `08`'s queue
  defect: `tidyfirst.substack.com/feed` does not return "301 with no entries" when followed (`curl -L` resolves to
  `newsletter.kentbeck.com`), and the newest entry is *"You Don't Get Paid For What You Did, But For What You're Going
  To Do"* (**2026-11-25T14:36:09Z**), three weeks outside the window. The row's question stands on the 2026-11-09
  reading; no new claim to test.

## 10. Measured here this scan

- **The gate is red and still unactionable**: `protocol: 2 failure(s)`, exit **1** — `FAIL note without a heading:
  2026-11-30-omp-prompt-loop-and-fleet.txt`, `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`; and
  `tools/notes-index.ps1` is **still absent** while `docs/PARALLEL-WORKERS.md` (D5) names it the single writer.
  `notes/` holds **28** files (unchanged since 12-08).
- **Green on nothing, twenty-third day** (`15`'s finding): `-Repo <empty %TEMP% dir>` → three `ok` absence lines,
  `protocol: all checks passed`, exit **0**.
- **The gate's own waivers are stale**: `note spec-baseline.txt has 2 entries that no longer reproduce`, and the
  checker reports **`61 checked, 0 error(s) all accepted, 3 warning(s)`** (bodies of 605/568/681 lines in
  `claude-api`, `subagent-driven-development`, `writing-skills` — warnings, not errors, because the 500-line rule is a
  recommendation). The known-bad fixture arm is **green by its own test**: `ok spec checker rejects the known-bad
  fixture`; the dashboard arm is green as well.
- **`AGENTS.md` grew by 7,182 bytes since yesterday's report**: **583 lines / 41,619 bytes** (was 493 / 34,437) —
  **~9.6 KB past Codex's measured 32 KB truncation line**, with `omp`'s own limit still unmeasured. This is the
  context-bill number to watch: at 12-02 it stood at 453 lines / 31,374 B.
- **`omp --version` 19.4.9** (same as 12-08); still **no** `~/.omp/agent/hooks` and no `extensions/`.
- **Pins**: `agent-skills 1401c8b8` (local tracking ref `[behind 803]`), `anthropic-skills 867f478a` (`behind 8`),
  `superpowers 8ca22dba` (clean) — unchanged, re-verified with `cd` + `git rev-parse`.
- **Marketplace versions re-measured, unchanged**: six `marketplace.json` files carry **10** entries; versions are
  `0.6.12` ×2 (agent-skills, against release **0.6.19**), `6.4.2` ×2 (superpowers, against **v7.0.2**), and **6 with
  no `version` key** (5 of them anthropic-skills). Under `mattpocock/skills` #1571's rule — *"only compares entries
  that declare a `version`"* — none of these would ever be seen as updated. [INFERENCE] whether `omp` reads these
  paths is still untested; our packs are sha-pinned clones, which is why drift lives in prose.
- **New instruments appeared since 12-08 in `tools/`** and none is wired into the gate: `check-claims.py`,
  `check-docs.py`, `check-determinism.py`, `check-min-build.py`, `check-comments.py`, `check-task-set.py`,
  `check-dashboard-links.py`, `check-project-drivable.ps1`, `check-template.ps1`. `tools/prose-bill.py` — proposed as
  `07` item 4 — **still does not exist**.
- **Working tree is another writer's**: `M logs/plan-state.db`, `D logs/run-plan.pid`, `M logs/runs.log`. Left alone;
  this commit stages only the report, the two queues and the README index.
- **`iimage` read only, no write**: head `cb39368` (2026-12-09T15:34−08:00), `Cargo.toml` **0.235.1**; `docs/PLAN.json`
  **221** rows — **214** `done`, **4** `pending`, **2** `blocked`, **1** `running`, **86** `verified_commit`, **122**
  with `minutes`; `docs/rows/` **221**; `logs/` **236** `plan-*.log`, **64** with `TIMEOUT:`; `docs/RESUME.md`
  **863,531 B / 11,134 lines**, whose in-note claims are now false by two complete generations: `:65` says
  *"180 rows - 176 done, 4 pending, 0 blocked, 0 running"* against 221/214/4/2/1, and `:73` says *"master `0.212.0`,
  0 pending, 0 blocked"* against 0.235.1 — sixth consecutive day for the version claim.
- **Release-field defect confirmed twice more**: `gstack`'s newest GitHub **release** is **v1.109.3.0**
  (`2026-12-09T19:29:11Z`) while three later `…release` PRs (#5251 v1.110.0.0, #5257 v1.110.1.0, #5261 v1.110.2.0)
  merged with **no release object at all** — a bump that exists in the tree and not in `releases`; and `amd/gaia`'s
  `releases/latest` is still **v0.27.2** (2026-12-05) while 0.28.0 exists only as `-rc` tags.

## 11. Ranked shortlist

1. **Stop check off by default, lean single pass, explicit deadline guard** — `gstack` #5231, 2026-12-09T17:56:51Z
   (8/8 bug recall both arms, calls 28→6, cost −58.8%/−43.8%, decoys 1/2→0/2). Third independent convergence that a
   turn-level enforcement point costs more than it buys, now with the vendor's own default. **Test here:** replay the
   deadline half with a 2-minute fixture run in `tools/rounds.ps1`; seconds. **Change:** none yet, then
   `run-plan.ps1`'s `TIMEOUT:` line becomes a logged skip.
2. **A retry that reselects its samples and logs `success`** — `inspect_ai` #7174, 2026-12-08T19:43:07Z. The runner we
   would reuse for any config axis has this bug; our resume has the same shape. **Test here:** `tools/run-plan-fixture/`
   kill-and-resume assertion; seconds.
3. **A coverage floor that measured no files** — `amd/gaia` #10208, 2026-12-08T21:32:25Z (Electron's 50% = 0 files;
   `hub/agents/gaia/python` 6.2%). Twin of `15`, day 23. **Test here:** `protocol-check.ps1 -Repo <empty dir>` already
   reproduces the disease; the fix is a broken-instrument fixture arm; ~1 s.
4. **Redaction vs replay** — `inspect_ai` 0.3.297 release notes + #7202, 2026-12-09T17:52:54Z: a credential-named query
   parameter can no longer be replayed from the log, and the refusal says so. **Test here:** `check-claims.py` shape —
   an evidence file must not carry a credential value *and* must say whether it is replayable; seconds.
5. **Deterministic pre-filters before model reads** — `gstack` #5235 (function knock-out, `SURVIVED` leads) and
   `gstack-evals` #555 (always-pass/always-fail runner sentinels). **Test here:** add the *positive* sentinel fixture
   beside `tools/fixtures/bad-skills/`; seconds. Fallback: `check-determinism.py` already runs one input twice.
6. **A removed test still named by its runner must block** — `gstack` #5228, 2026-12-09T02:34:07Z. Our analogue: a
   fixture or gate arm deleted while `protocol-check.ps1` still names it. **Test here:** a reference-resolution arm in
   the protocol gate; seconds. **Change:** `tools/protocol-check.ps1`.
7. **A compliance criterion that can be met by describing** — `mattpocock/skills` #1574, 2026-12-09T09:28:52Z. **Test
   here:** a reading-only census of `AGENTS.md`'s 41,619 bytes and our 61 skill bodies for rules with no executable
   check; minutes, no model. **Change:** the affected lines, three words each.

Also in the window, not ranked: `kunchenguid/no-mistakes` #1898 (2026-12-09T22:23:30Z) adds a third custody-recovery
shape — *"a run whose recorded head is still the submitted head, with no step rows, no push, and no review authority"*
is returned to the caller instead of staying `pipeline_owned`, with a DB compare-and-swap; `g-harness-evals` #58
(2026-12-10T02:57:02Z) ships a composable four-layer Ideal Harness stack with **11** keyless planted-bug suites and a
fail-closed Docker ablation runner; `gstack` #5211 (2026-12-08T17:31:49Z) publishes a four-week software-factory
audit as a frozen extract — I read the PR, not the extract, so no number from it is quoted here.

## 12. Checked and nothing moved

| source | state in this window |
|---|---|
| `addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers` | **zero commits.** Releases unchanged (`agent-skills` 0.6.19, `superpowers` v7.0.2). Pins re-verified: 1401c8b8 / 867f478a / 8ca22dba |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits**; dormant since 2026-11-22 (working drafts) |
| `dsifry/harnesseval` | **zero commits**; dormant since 2026-10-27 |
| `asmartbear/asb-skills` | **zero commits**; dormant since 2026-10-22 |
| `ai-evals-course/evals-skills` | **zero commits**; dormant since 2026-09-24 |
| `agentskills.io` specification | **re-fetched, text unchanged** — `description` *"Max 1024 characters. Non-empty. Describes what the skill does and when to use it."*, `compatibility` *"Max 500 characters"*, `allowed-tools` *"(Experimental)"*, `name` *"Must be 1-1024 characters"* in the prose against 1-64 in the table, no `triggers:` key |
| `EveryInc/compound-engineering-plugin` | **1 commit** — #2150 (`2026-12-08T16:40:49Z`) verifies local readiness during repository welcome. Release still v3.40.0; no eval cell |
| `cursor/plugins` | **33 commits, catalogue only** — Connecteam, Oracle Fusion Cloud ERP, TrendWidget, JET, Gloriads, Instafill.ai/Perigon/LeanScaper, batches of 6 and 13 hosted MCP plugins, and #1486 auto-merging PRs that *only* add a third-party plugin. Plugin model unchanged; standing question 1 unchanged |
| `mattpocock/skills` (as an artefact row) | **4 commits** — #1574 (§7), #1577 *"domain-modeling: commit an ADR with the code it explains"* merged `09:14:42Z` and **reverted by #1578 at `09:15:59Z`** 77 seconds later as out of scope, #1480 ask-matt on-ramps. Release still v1.3.2 |
| `martinfowler.com` (Böckeler outlet) | **checked, nothing in window** — feed `updated` still 2026-12-05T20:10+05:30 ("Fragments: December 5") |
| `www.producttalk.org` (Torres row) | **checked, nothing new to the row** — newest items are the 2026-12-08 "Solution-First Discovery" already read in `08` and a "(Discovery & The 4 Risks" podcast; no claim to test |
| `vercel-labs/skills` | **read, moved 33 commits, all infrastructure** — #3029 lazy agent definitions and `src/` made agent-agnostic, #3010/#3011/#3012 startup/clone/test performance, #3025 quadratic-regex removal in subpath trimming, #2991 skillPath **casing** resolution, #3027 warns when GitHub cannot confirm a repo is public, #2986 clones keep the caller's Git environment. Release still v1.10.1 (2026-12-04). No lock-file shape change; the queue's standing "what we would lift" (an update *check* and a restorable lock) is unchanged |

## Queue updates

`SOURCES.md` gained this window's read marks and the 2026-12-10 scan-log block. `PEOPLE.md` records Willison (read,
specimen, no instrument) and Beck (checked, quiet, and the feed URL corrected). `README.md`'s report list gained the
2026-12-10 row; its harness-comparison paragraph was **not** edited, per rule 4 — note that it is now **three** runs
stale (it still reports `HARNESS-COMPARE-2026-12-05b`'s four-harness table while `HARNESS-COMPARE-2026-12-06f.md`
reports plain 7/12, omp 12/12, codex 7/9 with 3 refused, opencode 6/12), which is a decision for whoever owns that
paragraph.
