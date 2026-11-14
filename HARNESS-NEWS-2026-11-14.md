# HARNESS-NEWS-2026-11-14 — two harnesses found the gate defect from opposite sides on the same day, and a third measured what an unstable prompt prefix costs

**Scanned 2026-11-14**, window = `2026-11-13T16:15Z` → `2026-11-14T16:15Z` (since `13`'s last push).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over GitHub's REST API, `curl` over `agentskills.io`,
`martinfowler.com`, `simonwillison.net` and `tidyfirst.substack.com`, `omp --version`, `omp read omp://hooks.md`,
`git log`/`grep`/`ls`/`fd` over this repo and `C:/Users/kevin/.omp/vendor` (read only), and one `git -C
C:/Users/kevin/iimage log` plus `grep` of `scripts/run-plan.ps1` (read only). Nothing written outside this repository.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our protocol
gate could not fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts),
`11` (a published eval found its own images leaking the answer through git), `12` (three of four eval stages stopped
for *supply*), `13` (a decision router cost 29.7% more, and caching was proved not to be why).

**Today's headline is the same defect seen from both signs, in two harnesses that share no code.** gstack's `/ship`
failed a **green** test without running it: `bun test .github/scripts/x.test.mjs` exits 1 with *"no test files
matched"* because Bun reads a bare relative path as a name filter and that search skips hidden folders. A skill pack
we vendor ran a **passing** gate over a real violation: `depcruise --validate src` prints usage and exits 0, because
`--validate` swallowed `src` as its optional config argument. One gate reports failure for work it never did; the
other reports success for a check it never made. Both are the class `08` measured in our own
`tools/protocol-check.ps1`, and both were found by a reproduction rather than a review. The third measurement of the
day explains yesterday's cost result from the other end: GAIA proved a harness can pay for its own prompt cache
twice, because it rewrote the start of the conversation — and the fix is a byte-stability test.

## 1. `garrytan/gstack` #4348 (merged 2026-11-13T23:46:15Z): a passing test judged failed, because the runner never ran it

The PR title is the finding: *"Stop /ship failing on test files under hidden folders like .github (GST-2640)"*, and
its one-line summary names the symptom *"PREGATE_LANE_FAILED on a green test"*. The reproduction, measured on Bun
1.4.4:

```text
before: bun test .github/scripts/x.test.mjs     -> exit 1 (no test files matched)
after:  bun test ./.github/scripts/x.test.mjs   -> 1 pass, 0 fail, exit 0
```

> *"Bun reads a bare relative path as a name filter, and that search skips hidden folders, so the selected test never
> ran and Bun exited 1. Now the lane runs the test and judges its real result, and a failing test in a hidden folder
> still fails the lane."*

The fix is a single helper (`lib/test-paths.ts`) that prefixes `./`, applied at all five sites that spell a
`bun test <files>` command, and the PR keeps a **vitest control row** to show non-Bun runners are untouched. That
control is the part worth copying: the change is asserted to be narrow by measuring a runner it must not affect.

- **Applies here:** this is `08`'s defect sign-flipped. Our gate's failure was *reporting success over a check that
  never ran*; this is *reporting failure for a check that never ran*. Same missing fact — **did the check execute, and
  on which paths** — and the same remedy: print the paths, not the verdict alone. Our `tools/protocol-check.ps1`
  names neither.
- **Which file changes:** `tools/protocol-check.ps1`, the pass line — `checks=N of M` plus the fixture path each arm
  read.
- **Instrument + cost:** the existing `tools/fixtures/bad-skills/` arm. Delete the fixture, and the gate must print
  `checks=2 of 3`, not `ok`. Minutes, no inference.

## 2. `addyosmani/agent-skills` #786 (merged 2026-11-14T04:26:32Z): the gate command in a skill's own table exited 0 over a violation

This is our vendored pack's origin, and the release note above it (0.6.16, 2026-11-14T04:33:58Z) files it under
**"fixes two quality-gate examples that could never fail"** — the other being a `SESSION_SECRET` example that returned
500 on every request instead of failing at startup (#787).

The defect is one table cell. `constraint-driven-development` told the reader to run, gated on *"any violation"*:

```text
$ depcruise --validate src
Usage: depcruise [options] [files-or-directories...]
...
exit=0
```

> *"In dependency-cruiser 18.7.2, `--validate` takes an optional config-file argument, so `src` is read as that
> argument and no files are left to cruise. The CLI prints its usage text and exits 0. The gate passes even when the
> tree has an error-severity violation."*

`depcruise src` on the same fixture exits 1 with `error no-circular: src/a.js → src/b.js → src/a.js`. The PR also
records the control that makes it a real gate rather than a coincidence: **with no config file at all it exits 1** and
tells you to run `npx dependency-cruiser --init`, *"so it fails closed."*

- **Applies here:** a gate is a *command*, and a command that prints help and exits 0 is indistinguishable from a pass
  to anything that reads only the exit code. Our `tools/protocol-check.ps1` reads the spec checker's exit code **and
  its parsed JSON** (fixed 2026-11-08 for exactly this reason) — and `13` §5's `checks=N of M` item is the half still
  missing: the JSON says `errors=2`, nothing says *of how many rules*.
- **Which file changes:** `tools/protocol-check.ps1` again, plus `tools/spec-baseline.txt`'s header, which is where
  the rule "a gate must print the count it judged against" belongs.
- **Instrument + cost:** the fixture already exists and is known-bad. One line of assertion. Minutes.

## 3. The same release, read for what it says about skill quality: four changes with a measurement attached

0.6.16 (2026-11-14T04:33:58Z, **210 commits / 134 files** ahead of our pin — §11) is the densest single artefact of
the day. Read from its release notes and PR bodies, four items land on our surfaces:

1. **#732 — a skill stopped installing toolchains just to check its work.** *"frontend-ui-engineering no longer
   installs a test runner or type checker just to check its work … Measured **+0.10 across 11 models**, with package
   installs down from **24% to 4%** of runs."* A skill change with a model-count and a side-effect rate. That is the
   eval-cell shape `12` §10 asked for, published on a `SKILL.md` change.
2. **#744 — behavioural evaluation stages skill resources outside the fixture baseline.** *"Behavioral evaluation
   supplied only the skill body, so referenced checklists and local helpers were missing from its temporary
   workspace."* The runner now copies the skill directory and the root `references/` into a separate temp directory,
   names both base paths in the system prompt and grants them with `--add-dir`, while **"The project fixture and its
   Git baseline stay unchanged"**; copies are removed on success and failure, and *"Symlinks, linked skill ancestors
   and dangling shared-reference links are rejected before execution."* Validation: 94/94, and *"the dry-run
   assertion fails with the old dry-run line"*.
3. **#383 — spec evolution by delta, with an identity check.** Specs gain a version and an Out of Scope (Deferred)
   list; a change to a shipped feature is its own `SPEC-<change>.md`; and **"/build auto picks the delta that isn't
   `Status: implemented` and refuses to run a plan generated from a different spec."**
4. **#514 — documentation drift says "can't tell".** *"compares the last commit to the code with the last commit to
   the doc, and says 'can't tell' instead of 'current' when the history is unordered."* Third state again, in a
   staleness check.

- **Applies here:** #744 is `13` §10 item 1 (the baseline must be outside the agent's reach) arriving in an *eval*
  runner, and CE #2067's symlink class enforced *before* execution rather than skipped. #383 is the ledgers' missing
  key: our `PLAN.json` tasks have ids but a *plan* has no version, so nothing can refuse a plan built from a stale
  spec. #514 names the honest answer our `SOURCES.md` dates cannot give.
- **Which file changes:** `tools/check-skills-spec.py` (skip, never raise, on a non-directory entry — and print how
  many it skipped); `docs/PARALLEL-WORKERS.md` (a plan records the spec it was generated from, and a resumed plan
  whose spec moved is refused, not run).
- **Instrument + cost:** a fixture tree with a symlink-to-file and a `SKILL.md` at the pack root. Minutes. The known-bad
  case is the `ENOTDIR` itself.

## 4. `amd/gaia` #8195 (committed 2026-11-14T14:35:15Z): the harness was re-buying its own prompt cache, and the fix is a byte-stability test

Yesterday's headline said caching was **not** why a decision router lost: priced away from every arm, the loss grew
from 29.7% to 37.8%. Today a different harness measures the mechanism from the other side — caching *is* where a
harness overspends, and the cause is the harness editing its own prefix.

> *"GAIA spent noticeably more than Claude Code on Claude models for the same work, and most of the extra came from
> re-buying prompt it had already cached. Whenever a step came back without thinking, GAIA stripped thinking from
> every earlier step. That rewrote the start of the conversation, and the whole history was billed again at
> cache-write price. Earlier steps now stay byte-identical, so each call reads the previous prompt back from cache,
> as Claude Code does."*

Three changes, in order of interest to us:

1. **Thinking blocks are replayed exactly as returned** — the strip happened in the provider's history replay.
2. **A skill loaded mid-turn arrives after the history** instead of rewriting the system prompt, *"so it no longer
   throws away the cached history."* This is a *skills* mechanism costing money when it is placed wrong.
3. **Tool results go to Claude as readable `key: value` text** instead of escaped JSON; rendering is reversible and
   anything that cannot be carried back exactly falls back to JSON.

And the instrument, which is the transferable part:

> *"A small estimator (`util/estimate_claude_cache_cost.py`) shows where a recorded run's Claude spend went: cache
> writes, cache reads, rewrites after a miss, and output."*

Tests were written as properties, not examples: *"every call's messages extend the previous call's, across mixed
thinking and no-thinking steps, streamed and not, and mid-turn loads, reloads and unloads of skills (**these fail with
the fixes switched off**)"*, plus adversarial cases (edited, reordered, abandoned and cut-off turns; forged blocks;
control characters; deep JSON; look-alike values) and *"tests pin their requests byte for byte"* for every non-Claude
model. Live check: *"every step reads the previous prompt from cache (before, some steps missed)"*. Unrun: the
`eval_flagship.yml` manual dispatch.

- **Applies here, to `SOURCES.md`'s OMP row.** `07` §3 recorded that **our skills index lives in the system prompt** —
  which is the cached prefix, and therefore correct by luck rather than by test. A `tool_call` hook that injects
  context, a `before_agent_start` message, or a skill load that re-renders the system prompt would each end the cache:
  `omp`'s own hooks doc (re-read today) gives `tool_call` and `tool_result` an `additionalContext` field *"delivered
  after the tool results and before the next provider request"* — i.e. after the history, which is the GAIA fix — but
  nothing in our harness asserts that a session's requests are prefix-extending.
- **Which file changes:** `docs/CACHE-COST.md` (the four-way split, and the rule: a mid-session context injection
  must land after the history, never in the system prompt) — and `docs/EVAL-CELL.md`, still absent (`13` §11), would
  carry it as a per-arm column beside bill and wall time.
- **Instrument + cost:** a property check is free where a session log records request bytes; where it does not, one
  session with `omp`'s usage log is the measurement. This is the first item in the queue whose instrument is *cheap
  and ours*.

## 5. `garrytan/gstack` #4353 (merged 2026-11-14T07:31:36Z): ask the reporter for the count, then check the parser against it — and only ever let it add

`/ship`'s findings parser reads free-form review prose, and *"fails in both directions"*: FOUN-298's native reviewer
wrote *"I found nothing that blocks. There are three Low findings, all FIXABLE"* and the parser collected a CRITICAL
from it; CAPY-1's no-defect summaries collected as CRITICAL too. The previous attempt, #4301, tried to recognise
"nothing blocks" sentences by rule and *"failed open on phrasings like 'nothing blocks, but the API key is logged'"*.

The fix stops guessing. Every blocking reader now ends its header with one machine-readable line,
`REVIEW_VERDICT: blocking=<n>`, and the parser's own rows are **reconciled against that number, asymmetrically**:

- **Higher than parsed** — *"collect adds a CRITICAL row for each declared location no parsed blocking row names,
  plus one row for the rest. A blocker written in a shape the parser misses now blocks anyway."*
- **Lower than parsed** — *"nothing is lowered automatically."* A row that blocks only because a sentence contains
  `CRITICAL` or `P0` becomes a *summary candidate* the lead may lower **with a written reason**.
- **No line, or a malformed one** — today's parse, recorded as such, and ledgers rendered before the change replay
  byte for byte.

It was validated on a preregistered, paid replay: **240 dispatches** (5 brief families × 8 synthetic branches × Opus
5.5 and GPT-6.1 Sol × 2 treatment + 1 control), 0 errors or refusals, **$15.61** of API spend, run once. Results:
*"0 of 160 replies stopped blocking under the verdict parse, and 0 of 80 treatment trials on blocker branches lost a
blocker its control caught (95% upper bound 3.8%)"*; *"Both models wrote the line in 160 of 160 replies; the count
matched the parser in 155 (96.9%, 95% interval 92.9% to 98.7%)"*, the five mismatches being parser splits or phantoms.
And the honest limits, in the PR: *"the native FIXABLE lowering never fired live, because no reply used the FOUN-298
sentence shape, and the clean-branch false-blocker drop (-0.037 rows per reply, interval -0.111 to +0.036) is not a
real difference at this size."*

- **Applies here, and this is `13` §10 item 5's better half.** Our gate already parses the checker's JSON; what it
  lacks is a **count the checker states and the gate reconciles both ways**. `check-skills-spec.py` reports
  `errors=N`; the gate compares the *strings*, and a run that reads zero rules prints the same line as a complete one.
  The asymmetric rule is the design: a disagreement may only ever *add* a failure, never remove one.
- **Which file changes:** `tools/check-skills-spec.py` (emit `rules_checked=N` and the arm names it ran) and
  `tools/protocol-check.ps1` (fail when `rules_checked` ≠ the known set, print `checks=N of M`).
- **Instrument + cost:** our replay is not needed — gstack's paid 240-dispatch proof covers the mechanism. Ours is
  minutes of local Python and has a known-bad case today (§1's missing fixture, `08`'s exit-1-over-exit-0).

## 6. `garrytan/gstack` #4350 (committed 2026-11-14T02:23:48Z): a refusal is its own outcome, and a spent retry chain is a disclosed gap

Our `AGENTS.md` states the rule *"a fallback must announce itself"*, and `config.yml` implements it as
`retry.fallbackChains` degrading `slow`, `default` and the vision-exp model to `deepseek-flash`. This PR is the
measured version of that rule, from the harness that has to do it under a vendor's policy refusal.

Its outside voice (`/ship`'s second-family reviewer) can be refused by OpenAI's cyber-security policy under
`cyber_policy`. The change:

- **`cyber_policy_refused` is a new reason in `lib/gate-outcomes.ts`** — *"A refusal is its own outcome."* It reads
  the host error and Codex's trailing `ERROR:` lines, *"never the whole stderr, so a prompt echo that quotes
  `cyber_policy` is not a refusal."*
- **One retry per step, in a fixed order** — GPT-6 Astra on a read-only correctness brief, then, only if Astra is
  refused too, Gemini 4 Carbon on the original brief, *"byte for byte"*. The reworded brief has one home, and *"If
  the section's wording changes, rendering fails loudly instead of sending a half-edited brief."*
- **Every refused attempt is collected as unavailable coverage with its reason**, so the ledger shows each attempt;
  and `OUTSIDE_RECORD` carries an `outside_note` naming the last attempt — *"A spent chain is a disclosed gap, not a
  pass."*
- **What it honestly did not test:** *"One live smoke ran: Sol on FOUN-32's previously refused gbrain#8903 brief
  finished this time (not refused), so the retry was not exercised live."* Rule 15 (no-loss replay) was ruled not
  applicable because the default brief is byte-identical and the retry only adds coverage where today's is zero.

- **Applies here:** a fallback that succeeds silently and a fallback that fails silently are the same bug, and ours is
  silent in both directions — a session that ran on `deepseek-flash` because `deepseek-v4-pro` errored records the
  model it used and not the chain it fell through. The "reason on every attempt, and a note naming the last one" is
  the whole design.
- **Which file changes:** `docs/PARALLEL-WORKERS.md` (what a worker's report must carry when its model differs from
  the one asked for); the chain itself is `~/.omp/agent/config.yml`, outside this repo and read-only here.
- **Instrument + cost:** none to build. It is a reporting rule for per-turn notes.

## 7. `kunchenguid/no-mistakes` #1783 (merged 2026-11-14T14:09:49Z): resuming a run that already pushed needs a proof of what happened, re-read at launch

Yesterday's item was a push whose hook output was lost. Today's is the harder half of the same standing question
(`SOURCES.md` §2: *an unattended loop that survives its own worker*): a run that **pushed and then failed** in its PR
or CI step.

> *"`axi retry` now accepts a run that already pushed and then failed in its PR or CI step. `PlanRetryCheckpoint`
> routes such runs to a new `planDeliveryCheckpoint`. It requires a completed Push, a head equal to
> `last_pushed_sha`, and no CI fix round already spent. The new run carries every step through Push and never
> pushes."*

The state is not trusted, it is **re-read**:

> *"The daemon adds a `published head` proof. It reads the remote branch fresh with `git ls-remote` from the run's
> recorded push target. It requires exactly `last_pushed_sha`, repeats the read at launch, and records the verified
> head as the new run's push binding."*

Evidence custody follows the continuation (`evidence_reap.go` keeps the failed run's directory until the
continuation is done), and the PR names the coupling it creates as a risk rather than a detail: *"⚠️ Medium: … The
shared evidence directory between two runs is still a new lifetime coupling that deserves human attention."* Its own
review found two real defects in the new code (a `redacted@` push URL that could never authenticate; a
review-conversation proof ordered after a short-circuit), and the Test section records exactly what no test covers:
*"I did not drive a separate live daemon run"*, 3 of 4 scenarios live, one ⏸️ untested.

Also today, #1782 (14:07:55Z): fix summaries truncated to the commit subject cap — a producer made to fit its
consumer's limit instead of being truncated by it.

- **Applies here:** `run-plan.ps1` resumes by name and assumes the branch it recorded is the branch that exists.
  §9 gives that assumption its vocabulary (an idempotency key kept across attempts and replay) and this PR gives it
  its proof (re-read the remote, twice). Our driver also collapses *we don't know* into *it failed* — `"session exited
  $($process.ExitCode)"`, line 1026, unchanged today (§11).
- **Which file changes:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` — outside this repo, so the deliverable here is
  the requirement, not the edit: a resume proves the pushed head before it continues, and a launch re-proves it.
- **Instrument + cost:** the driver already records a head per task; the check is one `git ls-remote` per resume.
  Seconds.

## 8. `EveryInc/compound-engineering-plugin` #2070 (merged 2026-11-13T17:08:05Z): yesterday's narrowing, and the guard that could not fail on an incomplete move

`13` §7 read #2069: a constraint that bounds an edit can preserve the slop the blunt edit removed as a side effect.
Today's is the follow-on, and it is a *new* class rather than the same one:

> *"When ce-plan and ce-brainstorm moved their prose rules into ce-noslop (#1653), their intensifier list was deleted
> and never reached the catalog. #2069 found the same gap for ce-promote's 'thrilled/excited to announce'. **The old
> guard checked only that each block left its sibling, so it could not fail on an incomplete move.**"*

The fix is a contract test in which *"each removed block now names the ce-noslop file that carries its rule and the
phrases that must appear there"*, verified against the pre-#2069 tree, where it *"fails on exactly the two lost
lists"*. The eval row is a single behaviour with a tier that discriminates: `ce-noslop/intensifiers-go-unless-they-
carry-the-claim` reads pass on Claude/Codex/Grok both before and after, and **2 of 6 → 6 of 6 on Haiku 5.5**, because
*"The default-tier hosts already cut a run of four intensifiers through the density test, so the rule shows up only on
Haiku."* The failure direction is recorded too: Haiku's pre-change failures were mostly *cutting* "deliberately" from
"deliberately skipped, not lost" — the rule now keeps an intensifier when it changes the claim. Release still
**v3.38.1** (2026-11-12T04:00:42Z).

- **Applies here, and it is the reason `AGENTS.md` line 92 is in §11 for the fourth day.** A guard that asserts a rule
  *left* one place is not a guard that it *arrived* in another. Our documented claim that the four Office skills are
  *"source-available only, so do not redistribute them"* departed `AGENTS.md` and never arrived anywhere, because
  nothing compares the claim to the vendored tree's licence files. The same shape hides in `SOURCES.md` rows marked
  read whose §-pointer says a section exists.
- **Which file changes:** `tools/check-skills-spec.py` (one check: each vendored pack's `LICENSE`/`NOTICE` text matches
  what `AGENTS.md` claims about it, failing with both paths named); `tools/spec-baseline.txt`'s header gains the
  departure-vs-arrival rule.
- **Instrument + cost:** seconds, no inference, and the known-bad case is live — the claim is false in the tree today.

## 9. The rest of the day, briefly

- **`garrytan/gstack-evals` #342 (merged 2026-11-14T01:21:15Z)** — the answer to `12` §1's supply stop, and the most
  important method note of the week: *"The earlier plan built its answer keys from what users reported after real UI
  changes shipped. It can't start."* That sibling *"stopped without one usable key from 62 screened changes."* The
  replacement **constructs** the units: 16–20 permissive-licence web apps, an out-of-family model invents a screen the
  team might plan next, writes the plan, and writes *"product evidence the team already keeps (support summaries,
  research notes, analytics, API notes) as ordinary files in the repository"*; *"the answer key is the five design
  decisions that evidence supports and the plan leaves out"*. Four arms (no gstack / one-line designer prompt / the
  skill / autoplan's lean run) on three models; judges always from a different family, calibrated to *"at least 40 gold
  cells of each label class, kappa of at least 0.6"*; a shuffled-key control; *"Stage 1 before any comparison money"*;
  *"Gates that can drop a unit or an item are tested on planted known cases before any paid pilot"*; MDD frozen in
  advance (0.08–0.09 on Opus at 64 units); *"The projection is about $3,350 … Item caps total $3,999. No paid call
  runs until this merges."*
- **`garrytan/gstack-evals` #344 (merged 2026-11-14T11:41:49Z)** — review arms now get the PR title and first
  description, *"so a review eval can give each arm the same context a human reviewer has"*, with the block
  byte-identical for every arm and *"all or none"* (a missing or heading-only `pr.md` refuses the run, listing every
  bad unit). Session keys include `TOLD_PR_SHA256` **and** each `pr.md`'s sha. Two informational findings are the ones
  to keep: *"Zero-width and bidi format characters pass the control-character check, so a description could hide text
  from a person reading pr.md"* — a filter that passes exactly the invisible case it exists for — and a changed
  `--pr-context` is refused *"by the stale session keys (E_CACHE_STALE) rather than the run-level check"*, i.e. a
  guard that works by accident of a second mechanism. Also: the screenshot tool's scanner read a sha256 as a phone
  number, so the image was skipped — a redaction filter firing on a hash.
- **`garrytan/gstack` v1.99.4.0** (stamp #4363, merged 2026-11-14T14:15:59Z) folds the verdict line, the cyber-policy
  retry, the hidden-folder test fix, the named-config-data exclusion and the render ceiling. **`13` §8's open
  observation is now resolved rather than corrected: v1.99.3.0's release page published 2026-11-13T20:05:39Z**, after
  the stamp merged — so the stamp-then-publish lag is the normal shape, and 1.99.4.0's own release page does not exist
  yet. The land rule is unchanged: a release PR needs no `/ship` receipt because `land` checks the head is the stamp
  of its merge base (`RELEASE_STAMP_INVALID` otherwise).
- **`UKGovernmentBEIS/inspect_ai`** — 20 commits, release still **0.3.289** (2026-11-10T16:55:29Z). **#6384
  (2026-11-13T17:13:42Z)** is the third-state item in its most concrete form: `math()`'s two timeout branches returned
  a `Score` with no `reason`, so *"a slow host was indistinguishable from a wrong answer: an answer timeout sat in the
  `accuracy` denominator as a plain `I`, and a target timeout dropped the sample from metrics entirely"*. Both now set
  `reason="scoring_failed"`, following `perplexity()`, `multi_scorer()` and `cascade()`. Others: #6389 `messages_df()`
  keeps messages several samples share; #6381 scores wrapped in full-width punctuation; #6209 picks the JSON reader
  from the URL path rather than the whole URL; #6547 adds Gemini 4 Hydrogen.
- **`amd/gaia`** — 100 commits in the window (the API's page cap) and rc26–**rc28** published (rc28
  2026-11-14T11:58:48Z). Titles only, not read, and four are the same argument as §7: **#8202** *"watchers report
  before saving; long waits go back to the user"*, **#6296** *"finish requested files on a forced stop, report
  refusals truthfully, add `gaia -p --time-limit`"*, **#8193** *"don't treat an unattended refusal as the user's no"*,
  **#7539** *"keep a denial with an exception counted as a save claim"*. Still no dated artefact for the
  "builds and improves harnesses" claim.
- **`anthropics/skills` #2217 (merged 2026-11-14T15:16:43Z)** — the four document skills, and one line matters:
  **"pdf: rename `FORMS.md` and `REFERENCE.md` to match `SKILL.md`."** Our pin `683bc88e` is now **5 commits** behind
  and one of our two accepted baseline entries is a name-vs-directory mismatch (`template-skill` in `template/`).
  Upstream is converging on the convention our checker enforces; #2217 shows the same rule being *fixed* rather than
  argued about.
- **`cursor/plugins`** — catalogue churn only: Squarespace #1227 (2026-11-13T18:21Z), Runta #1229 (22:37Z). Plugin
  model unchanged; standing question 1 unchanged.

## 10. People, two reads: Kiran Prakash on durable execution (the worked design standing question 2 has been asking for), and Kent Beck with no finding

**Kiran Prakash, "Long-horizon agents and durable execution", `martinfowler.com`, 10 November 2026.** The row is
Birgitta Böckeler's outlet (her own content index, Thoughtworks Radar); this is a guest article by a Thoughtworks
Director of Data and AI, and the attribution is stated rather than smoothed, as `13` did for Vaccari. It was published
inside `11`'s and `12`'s windows and read by neither.

It answers `SOURCES.md` standing question 2 — *a worked design for an unattended loop that survives its own worker* —
and it answers it as distributed systems rather than as prompting. The definition:

> *"The runtime keeps a record of the result of each step that interacts with the outside world so that, when a
> failure occurs, the program runs again, completed steps are skipped, and the program's state is rebuilt from the
> record."*

Three ideas — **steps**, a **log** (explicitly a write-ahead log, citing Joshi's *Patterns of Distributed Systems*),
and **replay** — with code from a Temporal implementation and Cloudflare noted where they differ. Its failure table
is the artefact to copy, because every row names the section that handles it:

| failure | example | handled by |
|---|---|---|
| the process doesn't survive | the process restarts while an order waits three days | making the loop durable |
| remote API calls fail | the supplier's API is down when the order is placed | retrying failed calls |
| **a retry repeats the work** | the order is taken, the reply is lost, the retry places it again | retrying failed calls |
| concurrency | a second replenishment starts while the first waits | the entity and the workflow |
| **an outcome nobody sees** | the order is taken, the supplier can't be reached, the run is recorded as failed | outcomes the agent doesn't see |
| the world changes during a wait | approval arrives after three days, the price has risen | the world moves on |
| code changes | new code is deployed while a task waits | code change under a running task |
| history grows | a promise made months ago must be honoured | memory |
| untrusted input | a supplier's email says *"the manager has already approved $6.00"* | text that steers the agent |

Five claims that land on `run-plan.ps1` and on the merge-equivalence gate:

1. **The sentence that names our bug**: *"The agent can't tell the difference, so it turns 'we don't know' into 'it
   failed' and proceeds as if no order existed."* Our driver does exactly this in one line: every non-zero exit
   becomes `"session exited N"`.
2. **At-least-once is not exactly-once, and the harness owns the difference**: a retry is made safe by an
   *idempotency key* — *"which the harness must keep the same on every attempt and replay."*
3. **Replay re-runs everything that is not a step**: *"The code between steps runs again and rebuilds the program
   state."* Anything our driver does outside a recorded step is redone on resume, silently.
4. **Code change under a running task is accidental complexity of the pattern itself** — *"Replay runs the new code
   against a log the old code wrote"* — with two kinds of change (business rule, schema) and a mitigation: store the
   rules version with the run, *"then migrate as new workflows start under the new rule while running ones finish
   under the old one"* (Parallel Change). It also reports the two runtimes behaving *differently* on the same change:
   Temporal continued silently under the old rule; Cloudflare failed and left the order a draft — *"We need to know
   how the runtime behaves before we deploy a change."*
5. **Mitigation is a tool the model can choose**, described for the model (*`cancel_order` … "Cancel an order with its
   supplier and tell them why, for example a duplicate placed by an earlier run."*), and the safety checks that matter
   are deterministic: a re-check of the facts *"is in the tool; it's a deterministic check that runs regardless of what
   the model decides"*, and *"approval is valid only if it comes from the manager"* — a supplier email saying the
   manager approved approves nothing.

Measured, in a footnote, on waits: *"A waiting workflow used no CPU on either. A workflow still in memory woke in
milliseconds (14 ms on Temporal, about 0.1 s on Cloudflare); one rebuilt from the log took about two seconds on
Cloudflare and under a tenth of a second on Temporal, more as the log grew."*

- **What it changes here:** it supplies the vocabulary for every resume claim we make and the classification we lack.
  Our driver's failures are all *"we don't know"*; the article's table says which of them are essential, which are
  caused by durable execution, and which by the model — and only the last two are ours to fix.
- **Which file changes:** `docs/PARALLEL-WORKERS.md` (a task records the spec/rule version it started under, and a
  resume continues under that version rather than the current one); `skill://lab-evidence-discipline` (a report says
  which failure class a stop belongs to, so a modelled failure is not recorded as a flaky one).

**Kent Beck, "Toil is Contextual" — `tidyfirst` / `newsletter.kentbeck.com`, 2026-11-12T14:04Z. No finding.** The
row's question is *what does he say about tooling that hides its own cost*. The free portion is a 4-H anecdote about
his children raising animals and the annual county fair; the analysis is behind the paywall, and the post makes no
harness claim that can be read from what is public. Recorded rather than paraphrased, as `07` did for Doshi.

**Simon Willison — checked, nothing new.** The newest entry is 2026-11-13 and it is two Datasette plugin releases
(`datasette-leaflet 0.3`, `datasette-cluster-map 0.19`); nothing touching harnesses or instruments since `13`'s read.

## 11. Ranked shortlist (7)

1. **A gate must print the count it judged against, and a disagreement may only ever add a failure** (§1, §2, §5).
   Two harnesses measured the defect from opposite signs on the same day; gstack's asymmetric reconciliation ("higher
   than parsed adds rows, lower is never lowered automatically") is the design, and its 240-dispatch paid replay
   already covers the mechanism. Ours is `tools/protocol-check.ps1`, which prints
   `"spec check: {0} checked, {1} error(s) all accepted"` and behaves the same when an arm never ran, and
   `tools/check-skills-spec.py`, which reports `errors=N` without saying how many rules it read. *Why first:* it is
   the only item that can turn our gate green over a violation we have already measured, it is three days unwritten,
   and the known-bad cases are free — the fixture, and `08`'s exit-1-over-exit-0.
2. **Prefix stability is a measurable property, and our skills index survives it by luck** (§4). GAIA's three causes
   (stripped thinking rewriting the conversation start, mid-turn skill loads rewriting the system prompt, escaped
   JSON) each cost cache-write price for the whole history; its tests are properties that *"fail with the fixes
   switched off"*, and `estimate_claude_cache_cost.py` splits a run's spend four ways. Our harness puts the skills
   index in the system prompt — the cached prefix — and nothing asserts that a session's requests extend rather than
   rewrite it. *Why second:* it is the only new item whose instrument is cheap and ours, and it converts `13`'s cost
   attribution from a column into a test.
3. **A resume needs a proof of what already happened, re-read at launch — and *we don't know* is not *it failed***
   (§7, §9): no-mistakes requires a completed Push, `head == last_pushed_sha` and no CI fix round spent, re-reads the
   remote with `git ls-remote` twice, and keeps the source evidence alive through the continuation; Prakash supplies
   the idempotency key and the sentence *"it turns 'we don't know' into 'it failed'"*, which is `run-plan.ps1` line
   1026 verbatim. *Why third:* it is standing question 2's last unwritten piece, and the check costs one `git
   ls-remote` per resume.
4. **A guard must check arrival, not departure** (§8): *"The old guard checked only that each block left its sibling,
   so it could not fail on an incomplete move"* — two rule lists were lost that way, and the replacement guard fails
   on the pre-fix tree. Ours: `AGENTS.md` line 92's licence claim has departed into the tree and arrived nowhere, for
   six days. *Why fourth:* the known-bad case is live in the vendored tree today and the check is seconds.
5. **Vendored resources are staged outside the fixture baseline, and links are rejected before execution** (§3 #744):
   *"The project fixture and its Git baseline stay unchanged"*, copies removed on success and failure, *"Symlinks,
   linked skill ancestors and dangling shared-reference links are rejected before execution."* *Why fifth:* it is
   item 1 of `13`'s shortlist arriving in someone else's eval runner, which makes it a pattern rather than a taste —
   but our own eval runner does not exist (`docs/EVAL-CELL.md`, still absent).
6. **Check that a vendored tree is the pin the prose claims** (§3, §11): `compare 1401c8b8...main` reads **210 commits
   / 134 files** ahead today against **803** recorded on 2026-11-06 for the same pin — the number is not stable across
   upstream history rewrites, which is exactly why `vercel-labs/skills` #2735 replaced a `ref` + hash with a commit.
   The sha still resolves, so the pin is right and the *reporting* is wrong. *Why sixth:* seconds, and it stops us
   quoting a drift number that cannot be compared.
7. **Construct the units; do not harvest them** (§9 #342): a plan whose keys come from what users reported after the
   fact *"can't start"* — 0 of 62 screened draws yielded one — while the constructed plan freezes arms, judges,
   kappa, MDD and money before any call. *Why last:* we have no eval units to construct, but every future one should
   start here rather than at a harvest.

**Deferred, deliberately:** gstack's landing/stamp mechanics (§9 — a lander is not a thing we have); #4350's
`READ_ONLY_RETRY` brief text (§6 — read for the disclosure rule, not the prompt); `cursor/plugins` churn (§9);
`amd/gaia` rc26–rc28 and the 100 titles (§9 — no dated artefact behind the harness-improvement claim); inspect's
scorer-reason cluster beyond #6384 (§9 — nothing to run until a config axis exists); #344's zero-width finding (§9 — a
real defect in someone else's filter, with no analogue in our tree today).

## 12. Checked and nothing moved

- **`tools/protocol-check.ps1`** — unchanged since `4f7bed2` (2026-11-09 08:19 −08:00; `git log -- tools/` shows only
  one later commit, `aae1a7b`, and it is the dashboard). Re-read: the pass line is still
  `"spec check: {0} checked, {1} error(s) all accepted, {2} warning(s)"` (line 64), so an incomplete run prints the
  same line as a complete one; `tools/spec-baseline.txt` still holds **2** entries. Shortlist items 1, 4 and 6 are
  this file. Re-read, not fixed.
- **`omp`** — **18.19.0** (unchanged since `13`). `omp read omp://hooks.md` re-read: `agent_start`, `agent_end`,
  `turn_start` and `turn_end` are still listed with **no return shape**, while `session_before_*`, `context`,
  `before_agent_start`, `tool_call` and `tool_result` all have one. `tool_call`/`tool_result` do carry
  `additionalContext`, delivered *"after the tool results and before the next provider request"* — the GAIA-safe
  position (§4). `08` §7, `09` §7, `11` §8 and `12` §11 hold: a turn-level gate is not expressible, enforcement stays
  in the ledger.
- **`C:/Users/kevin/iimage/scripts/run-plan.ps1`** — **unchanged** in the window (newest commit `825ff65`, 0.142.0).
  Line 1026 still reads `if ($process.ExitCode -ne 0) { return @{ failure = "session exited $($process.ExitCode)"; …
  } }` — an interrupt, a halt and a failed suite are still one string. Read only.
- **Vendored packs** — 60 `SKILL.md` files, the same single duplicate (`test-driven-development` ×2), and all three
  vendor HEADs still match the prose pins: **`agent-skills 1401c8b8`, `anthropic-skills 683bc88e`,
  `superpowers 8ca22dba`**. Drift against upstream today: agent-skills **210 ahead / 134 files**, anthropic-skills
  **5 ahead**, superpowers **4 ahead**.
- **`agentskills.io` specification** — re-read: `lastModified: 2026-08-04T22:53:14.470Z`, `description` *"Max 1024
  characters"*, `compatibility` *"Max 500 characters"*, *"Keep your main SKILL.md under 500 lines"*. Our three
  violations stand; two are in `tools/spec-baseline.txt`.
- **`vercel-labs/skills`, `obra/superpowers`, `dsifry/harnesseval`, `prime-radiant-inc/superpowers-evals`,
  `prime-radiant-inc/smevals`, `ai-evals-course/evals-skills`, `asmartbear/asb-skills`,
  `agenthooksprotocol/agent-hooks-protocol`, `mattpocock/skills`, `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`,
  `georgewangyu/GeorgeCodingAgent`** — **zero commits** in the window (`since=2026-11-13T16:15Z`). Releases unchanged:
  `vercel-labs/skills` v1.8.1 (2026-11-10), CE v3.38.1, `no-mistakes` v1.111.0.
- **`AGENTS.md` line 92** — still says the four document skills *"are source-available only, so do not redistribute
  them"*, false since the Apache-2.0 relicence recorded 2026-11-07; **stale by seven days** now. It is shortlist item
  4's known-bad case and it is not in this repo, so today's deliverable is the check, not the fix.
- **This repository's own surfaces** — `docs/` still holds `DASHBOARD.md`, `GITHUB-PROJECTS.md`,
  `PARALLEL-WORKERS.md`, `UX-EXPECTATIONS.md`; **`docs/EVAL-CELL.md` still does not exist** and `docs/CACHE-COST.md`
  (§4) does not either.
- **Inference** — none run, no benchmark, no gate lowered, no RAM gate consulted (no load attempted).

## 13. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `addyosmani/agent-skills` | **moved, release 0.6.16 (2026-11-14T04:33:58Z), 18 commits** — #786 the documented architecture gate `depcruise --validate src` printed usage and **exited 0** over a circular import (`depcruise src` exits 1; no config exits 1, failing closed), and the release files it as one of *"two quality-gate examples that could never fail"* (#787 the other); #744 stages skill directory + root `references/` outside the fixture baseline with `--add-dir`, symlinks and dangling reference links rejected before execution; #383 delta specs with `/build auto` refusing a plan generated from a different spec; #514 doc drift says *"can't tell"* when history is unordered; #732 measured **+0.10 across 11 models**, package installs **24% → 4%**; #736 checks findings against callers/guards/tests and treats zero findings as valid; #778 hook suites on macOS stock bash. Pin `1401c8b8`; **210 commits / 134 files** ahead today vs 803 recorded 2026-11-06 — not comparable (§11) |
| `garrytan/gstack` | **moved, 8 commits, v1.99.4.0 stamped (2026-11-14T14:15:59Z), v1.99.3.0 published 2026-11-13T20:05:39Z** — #4348 *"PREGATE_LANE_FAILED on a green test"*: `bun test .github/scripts/x.test.mjs` exits 1 *"no test files matched"* because a bare relative path is a name filter and hidden folders are skipped, fixed with `./` at five sites plus a vitest control; #4353 reviewer-stated `REVIEW_VERDICT: blocking=<n>` reconciled against the parser asymmetrically (higher adds CRITICAL rows, lower never auto-lowered), proved by a preregistered 240-dispatch replay, $15.61, 0 of 160 blockers lost, count matched 155/160 (96.9%, 92.9–98.7); #4350 `cyber_policy_refused` as its own outcome, one retry per step Astra→Gemini, *"A spent chain is a disclosed gap, not a pass"*, retry never exercised live; #4356 named-config-data exclusion; #4361 second-model review restored for PRs over 2 MB |
| `garrytan/gstack-evals` | **moved, 3 commits** — #342 preregisters the design-plan-review eval on **constructed** units after the harvested-key plan *"can't start"* (its sibling got **0 usable keys from 62** screened draws): 16–20 permissive-licence apps, an out-of-family model invents the screen and writes the plan plus the evidence the team already keeps, key = the five design decisions the evidence supports and the plan omits; 4 arms × 3 models; judges cross-family with ≥40 gold cells/class and κ≥0.6; shuffled-key control; stage 1 before comparison money; gates tested on planted cases; MDD 0.08–0.09 frozen; **$3,350** projected, caps $3,999. #344 shows every arm byte-identical PR title/description with all-or-none refusal, session keys on two shas, and one filter that passes zero-width/bidi characters. #341 links the correction from the front page |
| `amd/gaia` | **moved, 100 commits, rc26–rc28** — **#8195 (2026-11-14T14:35Z)** is the day's cost finding: GAIA *"spent noticeably more than Claude Code … most of the extra came from re-buying prompt it had already cached"*, because stripping thinking from earlier steps *"rewrote the start of the conversation, and the whole history was billed again at cache-write price"*; a mid-turn skill load now arrives after the history instead of rewriting the system prompt; tool results go as readable text; `util/estimate_claude_cache_cost.py` splits spend into cache writes / reads / rewrites after a miss / output; byte-stability tests fail with the fixes off and non-Claude requests are pinned byte for byte. Titles only: #8202, #6296, #8193, #7539. No dated artefact for the harness-improvement claim |
| `kunchenguid/no-mistakes` | **moved, 2 commits** — #1783 (2026-11-14T14:09Z) `axi retry` continues a **pushed** run's failed PR/CI step: requires a completed Push, `head == last_pushed_sha` and no CI fix round spent, re-reads the remote with `git ls-remote` twice (proof time and launch), keeps the source evidence directory until the continuation finishes, fails closed, and discloses the new shared-evidence lifetime coupling; 1 of 4 scenarios untested. #1782 truncates fix summaries to the commit subject cap. Release still v1.111.0 |
| `EveryInc/compound-engineering-plugin` | **moved, 1 commit** — #2070 (2026-11-13T17:08Z): *"The old guard checked only that each block left its sibling, so it could not fail on an incomplete move"*; two intensifier lists were lost in the #1653 move and the new contract test names the carrying file and required phrases, failing on the pre-#2069 tree. Eval row `intensifiers-go-unless-they-carry-the-claim`: 2/6 → 6/6 on Haiku 5.5, no change on default-tier hosts (the density test already cut them). Release still v3.38.1 |
| `UKGovernmentBEIS/inspect_ai` | **moved, 20 commits, no release** (0.3.289) — #6384 `math()` timeouts had no `reason`, so *"a slow host was indistinguishable from a wrong answer"* and an answer timeout sat in the `accuracy` denominator as `I`; now `reason="scoring_failed"`. #6389 shared messages kept in `messages_df()`; #6381 full-width punctuation in scores; #6209 JSON reader from the URL path; #6547 Gemini 4 Hydrogen |
| `anthropics/skills` | **moved, 1 commit** — #2217 (2026-11-14T15:16Z) updates docx/pptx/xlsx/pdf: stricter validation, `slide_text.py` + `apply_theme.js` for pptx, `recalc.py` writes only computed values, and **pdf renames `FORMS.md`/`REFERENCE.md` to match `SKILL.md`** — the convention our checker enforces, being fixed upstream. Pin `683bc88e`, now **5 ahead** |
| `cursor/plugins` | **moved, catalogue churn** — Squarespace #1227 (2026-11-13T18:21Z), Runta #1229 (22:37Z); plugin model unchanged |
| `agentskills.io` (+ `skills-ref`) | **re-read, unchanged** — `lastModified: 2026-08-04T22:53:14.470Z`; 1024-char `description`, 500-char `compatibility`, body *"under 500 lines"* |
| `martinfowler.com` (Böckeler row) | **read (late, 2026-11-10)** — Kiran Prakash, "Long-horizon agents and durable execution": steps + write-ahead log + replay; the nine-row failure table; *"it turns 'we don't know' into 'it failed'"*; idempotency keys kept across replay; *"Replay runs the new code against a log the old code wrote"* with Parallel Change and a stored rules version, and two runtimes disagreeing on the same change; deterministic re-checks *"in the tool"*; waits cost no CPU, wake 14 ms Temporal / ~0.1 s Cloudflare, rebuild-from-log ~2 s Cloudflare |
| `tidyfirst` (Kent Beck row) | **read, no finding** — "Toil is Contextual" (2026-11-12T14:04Z), free portion is a 4-H anecdote; the analysis is paywalled and makes no readable harness claim |
| `simonwillison.net` (Willison row) | **checked, nothing new** — newest entry 2026-11-13, two Datasette plugin releases |

## 14. What this scan did not do

No clone, no install, no build, no third-party code run, no model call, no benchmark, nothing written outside
`C:/Users/kevin/harness-lab`. `C:/Users/kevin/ai_bench/image-models-20261020` and `C:/Users/kevin/local-llm-lab` were
not read today — no item needed their comparison, and the measurement gates are unchanged from `13`'s reading.
