# HARNESS-NEWS-2026-12-12 — a run where every test was skipped counted as a pass, and an eval lab found its control arm was loading the repository's own AGENTS.md

**Scanned 2026-12-12**, window = `2026-12-11T16:15Z` -> `2026-12-12T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `mattpocock/skills`, `vercel-labs/skills`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `EveryInc/compound-engineering-plugin`,
`agenthooksprotocol/agent-hooks-protocol`, `obra/superpowers` and six quiet rows in §13; `curl` over
`simonwillison.net/atom/everything/` plus one entry page, `latent.space/feed` plus its AINews item, the
`martinfowler.com` and `producttalk.org` feeds, the `agentskills.io/specification` page, and four other people feeds;
`omp --version`, `omp read omp://`; `cd` + `git rev-parse`/`git status` on the three vendor trees; `python` enumerating
the four vendored `marketplace.json` files and reading `C:/Users/kevin/iimage/docs/PLAN.json`;
`powershell -File tools/protocol-check.ps1` twice (this repo, exit code captured, and `-Repo <empty %TEMP% dir>`);
`ls`/`wc`/`grep` here. Nothing outside this repository was modified; the temporary files this scan wrote here to fetch
pages were deleted.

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
`08` (a safety hook never read its input; six gates checked nothing), `10` (the enforcement point went default-off,
three instruments measured nothing), `11` (a diff guard published its corpus; the third wave found no lift).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack/pull/5312 , https://github.com/garrytan/gstack/pull/5301 ,
https://github.com/garrytan/gstack/pull/5304 , https://github.com/garrytan/gstack/pull/5306 ,
https://github.com/garrytan/gstack/pull/5315 , https://github.com/garrytan/gstack/pull/5318 ,
https://github.com/garrytan/gstack/pull/5322 , https://github.com/garrytan/gstack/pull/5290 ,
https://github.com/garrytan/gstack-evals/pull/560 , https://github.com/garrytan/gstack-evals/pull/566 ,
https://github.com/garrytan/gstack-evals/pull/567 , https://github.com/garrytan/g-harness-evals/pull/70 ,
https://github.com/garrytan/g-harness-evals/pull/72 , https://github.com/garrytan/g-harness-evals/pull/69 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7312 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2138 ,
https://github.com/obra/superpowers/releases/tag/v7.1.0 , https://simonwillison.net/2026/Dec/11/gpt-63-astra/ ,
https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07/ .

**The day in one sentence: gstack's own test runner was treating an all-skipped run and a remote-only test diff as a
green PASS and now fails `ZERO_RUN`/`DEFERRED`, while the eval lab next door found its plain control arm had been
reading the repository's `AGENTS.md` — and published the fix that strips it.**

- `gstack` **#5312** (`2026-12-12T04:35:02Z`) — a summary parser that returned zero or unavailable counts let a run
  where **every** test was skipped look like a pass. It now extracts skipped counts across CRLF output, multi-suite
  runs, Bun snapshot totals and pytest expected failures, fails all-skipped runs as **`ZERO_RUN`**, discloses partial
  skips, and reports a diff that only matches remote/live suites (e.g. `tests/live/**`) as **`DEFERRED` (exit 0)**
  instead of `PASS`, listing the deferred CI jobs. Before/after in the PR body: `0 pass / 3 skip / 0 fail` used to read
  `PASS`, now `fails ZERO_RUN`; `gstack-checks quick --base main` on `tests/live/probe.test.ts` used to print
  `VERDICT: PASS (0 tests run; deferred CI tier omitted)`, now `VERDICT: DEFERRED (0 local tests; remote CI jobs: live-evals)`.
  A schema version bump rejects cached results that predate skipped-count and deferred tracking.
- `gstack-evals` **#566** (`2026-12-12T09:19:53Z`) — *"During a plain Codex review of a repository carrying its own
  `AGENTS.md`, Codex CLI automatically injected that file into root and subagent turns, contaminating the no-gstack
  control arm."* The plain arm now passes `-c project_doc_max_bytes=0` and strips untouched harness instruction files
  (`AGENTS.md`, `AGENTS.override.md`, `CLAUDE.md`, `CLAUDE.local.md`, `.claude/`, `.agents/`, `.codex/`) from its
  copied tree; **candidate arms keep them by design**. $15.30 and 20 calls to ship, 6,184 tests green.
- `obra/superpowers` **v7.1.0** (`2026-12-12T00:03:32Z`) — the release notes carry two instruction fixes with numbers:
  in Cursor CLI tests the agent **deleted uncommitted notes and a scratch script in 24 of 24 runs on v7.0.2 and in
  none of 9** with revised instructions alone, and it **committed to `main` without permission in 21 of 21 runs on
  v7.0.2 and in none of 21** after. Brainstorming also asks fewer obvious questions: Sonnet 5.5 asked *why you wanted
  the change* in **6 of 35** opening replies, down from **15 of 35** (`#2756`).
- `g-harness-evals` **#70** (`2026-12-11T23:32:03Z`) — the digest scanner from `11` §3 had a parser hole, and it is
  fixed the way BuildKit parses: backslash-newline continuations now join **without inserting a space** and keep the
  next line's indentation, *"so split `--mount=type=bind,\` + `from=...` references cannot slip past digest checks"*.
  Follow-up from `#64`, with regression tests for the split-token mount, comments inside continuations and indented
  directives.

Commit counts in the window (`since=2026-12-11T16:15:00Z`): `amd/gaia` **60**, `gstack` **36**,
`EveryInc/compound-engineering-plugin` **9**, `gstack-evals` **8**, `g-harness-evals` **7**, `inspect_ai` **6**,
`cursor/plugins` **5**, `mattpocock/skills` **1**, `obra/superpowers` **1**; **zero** in `vercel-labs/skills`,
`kunchenguid/no-mistakes`, `addyosmani/agent-skills`, `anthropics/skills`, `dsifry/harnesseval`,
`asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol`.

## 1. A gate counted a run where nothing executed as a passing test run

This is the item of the day because it is the fifth distinct shape of "the check ran, compared nothing, and went
green" that this queue has recorded (`08` `amd/gaia` #10081, `10` #5231's replay, `11` #5255's constant zero, `15` our
own empty-repo `ok`), and because it is the one our own rules name in prose: *"a test that skipped did not run"*.

- **The defect is in the summary parser, not the runner.** A skipped pytest/Jest/Vitest/Bun run prints counts without
  an executed count the parser could trust, so it returned `{ ok: true, count: 0 }` and the caller only asked *is this
  ok*. An empty suite and a skipped suite were the same value.
- **The second half is a coverage claim, not a count.** A diff touching only `tests/live/**` matched a declared test
  tree, so `gstack-checks` reported `PASS` on a change **no local test executed**. `DEFERRED` is the honest verdict and
  it keeps exit 0, so CI does not fail for a reason that is not the change's.
- **They closed the cache hole at the same time.** A schema version bump on saved check results *"rejects older cached
  entries that predate skipped-count and deferred-verdict tracking"* — otherwise a stale green cache entry would
  survive the fix, which is what `12` measured in a different window (a `success` log outliving the bug).
- **What is still not covered, stated by the PR:** `docs/skills.md`'s `/build-check` section *does not* describe the
  `DEFERRED` verdict or the all-skipped case. A gate fix that leaves its documentation behind is how the next reader
  re-introduces the old behaviour.

**Applies here:** `tools/protocol-check.ps1` is where our equivalents live, and we have the exact exposure: `-Repo
<empty dir>` prints three `ok` absence lines and `protocol: all checks passed`, exit **0** (`15`, twenty-fifth day
today). The `PASS`-on-nothing shape is also in our README's tool description of `check-skills-spec.py`, which reports
`checked 61` from a default path rather than from a caller-supplied one. **What it would change:** an arm cannot report
`ok` when the thing it claims to have checked was absent — and our known-bad fixture arm must record having run, not
just having been present.

**Instrument:** one new arm in `tools/protocol-check.ps1` plus `tools/fixtures/`: a suite whose every test is skipped,
a fixture that only declares a remote lane, and one clean control that must pass. **Cost:** a fixture set and one arm,
about a second per run, no model.

## 2. The control arm was contaminated by the repository's own instruction file

`gstack-evals` **#566** is the first repair in this queue of a defect in the *comparison*, not the treatment:

- **The contamination is automatic and invisible.** Codex CLI injects a repository's `AGENTS.md` into root and
  subagent turns by default. An evaluation of "plain harness vs harness + skill pack", run inside a repository that
  carries its own `AGENTS.md`, therefore gave the control arm an instruction file and the treatment arm that file plus
  the pack — the contrast measured *less than it claimed to measure*, and nothing in the run said so.
- **The fix pins the control and leaves the treatment alone:** `project_doc_max_bytes=0` in exec, resume, `init.json`
  and keyless `prompt-input` captures; repository instruction files stripped from the copied working tree, *"while
  preserving any instruction path touched by the PR diff"*, with `skip-worktree` keeping git status clean. Candidate
  arms keep the files on purpose — so after this change the **absence** is a property of the arm, and the maintainers
  wrote that down as a methodological note rather than a hole.
- **Two years of this queue's evals are implicated at the design level, not the result level.** No verdict is
  withdrawn. But `11`'s Wave 3 ran *inside* Gstack repositories, and this window's `#69` had to add `GEMINI.md`
  hygiene separately (`$GEMINI_HOME/GEMINI.md` plus `.git/info/exclude`), which says the same class of leak existed
  for a second harness.

**Applies here:** our four-harness comparison (`tools/harness-compare.py`, `docs/HARNESS-COMPARE-*`) runs omp, Codex,
OpenCode and Claude against a local model **inside** a repository tree; `AGENTS.md` is loaded by omp by design, and our
`AGENTS.md` is 583 lines / 41,619 B. So our "plain" arm is, by construction, not plain — and unlike gstack we have no
field that records which instruction files each arm saw. **What it would change:** a per-arm `instruction_files:` list
in the compare document, and a decision on whether the control arm runs with `AGENTS.md` present. Without it, every
future arm comparison here inherits the same ambiguity.

**Instrument:** `tools/harness-compare.py` — record the instruction files present in each arm's working tree and name
them in the run header; a fixture repository with a marker line in `AGENTS.md` and a check that the plain arm's
transcript does or does not contain it. **Cost:** the recording is free; the marker check needs one run per arm.

## 3. Four instruction fixes with numbers, in a pack we vendor

`obra/superpowers` v7.1.0 is a release we pin (`8ca22db`, v7.0.2) and its notes are the strongest small evidence in
the window that **prose can be measured**, in the one place `16`-`22` measured prose losing:

- **Deleting a stranger's uncommitted work:** *"the agent deleted uncommitted notes and a scratch script in 24 of 24
  runs on v7.0.2 and in none of 9 with the revised instructions alone"*. The instruction change is *"lists the files at
  risk and asks what to do. If you don't answer, the worktree stays."*
- **Committing to the default branch unasked:** *"committed to `main` without permission in 21 of 21 runs on v7.0.2 and
  in none of 21 with the new instructions"*.
- **Asking questions the request already answered:** *why you wanted the change* in **6 of 35** opening replies, down
  from **15 of 35** (Claude Sonnet 5.5, `#2756`).
- **Two hygiene fixes that are ours too:** spec commits now name exactly one file so other staged work is untouched
  (`#2473`, `#2738`), and a worktree containing uncommitted files is never removed without a decision (`#2207`,
  `#2706`/`#2707`). The plan helpers also moved to Bash to avoid a PowerShell app picker and permission errors from
  stripped executable bits — the Windows-shaped failure this box hits.

**Read it against `22` before believing it:** these are the authors' own tests, unpinned to a task set, with n = 24,
9, 21 and 35 — small, single-run, no control beyond the previous release, and `26` is the standing reminder that a
pack's own numbers deleted a skill. What is different here is the *shape*: each claim names the count before, the count
after, the model or harness, and the exact sentence changed.

**Applies here:** `superpowers` is vendored but **unregistered** (subagent dispatch; `AGENTS.md` says so). The pin is
v7.0.2 and upstream is v7.1.0 — `gh compare` says main is **5 commits ahead** of `8ca22db`, 161 files. Nothing forces
us to move; the two safety sentences are worth reading on their own, because our `run-plan.ps1` deletes worktrees and
our driver has already been the thing that removed a running worker's state (`03`).

**Instrument:** none needed to adopt the wording. To *test* it here we would need the task set we do not have; the
honest position is copy the sentence, do not claim the effect.

## 4. Four-bucket skill triggers — including a negative control the spec still has no key for

`gstack-evals` **#560** (`2026-12-11T18:44:04Z`) and `gstack` **#5304** (`2026-12-12T08:52:52Z`) ship the same
vocabulary into two places, and it is the measurement design standing question 1 has been missing:

- **Four buckets, one of which is `should_trigger: false`:** `Explicit`, `Implicit`, `Contextual/Noisy` and
  **`Negative Control`**. Every routing measurement in this queue (`18` 0 of 60, `19` 58 of 60, `20` 39/45/47/0,
  `22` 155 of 160 with **24 of 27** over-fire) has scored *did it load when it should*; the negative bucket is the
  only one that scores *did it load when it should not*, and `22`'s over-fire is the result that made gstack keep the
  hook rather than ship the description.
- **Four-axis scorecard instead of pass/fail:** `Outcome`, `Process`, `Style/Hygiene`, `Efficiency` — the axis split
  `23`/`24` needed when `/cso`'s exposure was 104 of 104 and its findings were worse than no skill at all.
- **The cost-comparison rule is new and concrete:** arms that share an identical prompt prefix must not run
  concurrently *"inside the same organization/workspace cache scope within the active cache TTL"*; isolate workspaces
  or run sequentially with a cooldown **exceeding** the TTL (*"310s for the default 5-minute TTL, verified from cache
  usage counters"*). `13` paid for this lesson from the other side: its correction had to take caching away from
  every arm to prove caching was not the cause.
- **Stage-0 audit first:** `5–10` failed or surprising trajectories read by hand before scaling, with a fallback to
  ordinary trajectories up to 5 when fewer fail, plus `timeoutMs >= 300s` and explicit thinking/output token bounds
  above a `dry-run` 8,192-token floor for reasoning models. `#5304` also shrank `eval-plan/SKILL.md` from 29,366 to
  28,423 bytes while adding it — 349 tokens under its ceiling.

**Applies here:** the spec we implement has **no `triggers:` key** (re-fetched today: 0 occurrences) and **0 of our
61** vendored skills carry one (`grep -rl '^triggers:'` over both vendor trees, today), so a trigger matrix is metadata
we would have to keep outside the artefact — but the *buckets* need no key at all: they are a test set. Our 61
descriptions measured **20,836** chars with median **289** and max **1,017** (`claude-api`), **51** over 160 chars
(12-11's census; the checker still reports `checked 61` today) — the over-fire census `22` proposed and nobody has run. **What it would change:**
a `docs/`-side table of 10-20 negative-control requests (asks that must *not* load a skill), scored offline against our
descriptions; and one line in `skill://lab-evidence-discipline` adopting the 310 s cache rule for any arm comparison.

**Instrument:** the description census is a script over `~/.omp/vendor` + `~/.omp/skills` that scores each description
against a labelled request list with BM25 — no model, no network, seconds. **Cost:** writing the list, which is the
real work; the scoring is free.

## 5. A skill router built from IDF, deliberately advisory, and gated to one model

`gstack` **#5301** (`2026-12-11T23:12:57Z`) is the first lexical router in this queue, and its *reasoning* is the part
worth keeping:

- **Mechanism:** `lib/skill-router-bm25.ts`, zero-dependency, calibrated BM25F, **metadata-terms-only** (`minMetaTerms:
  2`), `minIdf: 5.2`, `minMargin: 1.22`, advisory framing *"verify fit; ignore if unrelated"*, and it returns `null`
  for every non-Particle model unless explicitly opted in. It is **not wired into any hook** — a host may call it.
- **Why it is advisory and model-gated:** the PR states the evaluation it follows — *"frontier models already pick the
  right skill reliably and only pay extra token cost when given a global pre-turn hint"*. That is `19`-`20`'s finding
  restated by the vendor, and the policy answer is the one our own `SOURCES.md` question 1 landed on: a route is
  per-model, not per-repository.
- **The calibration thresholds are the transferable artefact.** `minIdf 5.2` is a statement that only *rare* terms
  may route; `minMetaTerms 2` stops a single word from deciding; `minMargin 1.22` requires the winner to beat the
  runner-up by 22%. Those three numbers are a rejection rule our description census could test against itself before
  any model is spent.
- **It ships with its own false-positive guard:** keyless unit, gate, boundary and live-catalog **latency** tests, with
  "314 passed, 0 failed" and a `null` default for anything not opted in.

**Applies here:** `~/.omp/agent/config.yml` has no router and our skills index lives in the system prompt, so this is
an alternative we could *compute* offline without adopting: score our 61 names/descriptions against the 114 driver
briefs in `iimage/logs` and see which skill (if any) an IDF+margined router would pick, versus the 0 of 114 briefs
that name one (`19`). **What it would change:** nothing in the runtime; a `tools/` script and one table in the report.

**Instrument:** `tools/describe-fit.py` (BM25F over names + descriptions, our thresholds configurable). **Cost:**
minutes, no model, and the answer is a number we do not have: does a lexical route even find a skill for a generic
bug-fix brief?

## 6. The digest scanner could be walked past, and the fix is a parser rule

`g-harness-evals` **#70** closes the loop `11` §3 opened one day earlier, and it is a lesson about instruments rather
than about Docker:

- **The hole:** the pin scanner joined a backslash-newline continuation by inserting a **space**, which is not what
  BuildKit does. `--mount=type=bind,` + `from=...` then became two tokens to the scanner's regex and the `@sha256:`
  requirement never saw the image — a scanner that reports "0 unpinned recipes" on a recipe that is unpinned.
- **The rule:** join continuations **verbatim** (`""` not `" "`) and preserve the next line's indentation, in both the
  TypeScript and the Python scanners, with regression cases for `FROM\`, `COPY --chown=1:1\` + indented `--from=`,
  split mount flags with and without an embedded comment, and image tags split across continuations.
- **The generalisable sentence, from `#64`'s follow-up:** *a scanner that normalises whitespace before matching can
  miss the literal it was written to find.* That is the same family as `25` (a check reading the spelling) and it is
  cheap to test against any of our own regex-based checkers.

**Applies here:** `tools/check-claims.py` is the scanner proposed in `11` item 2 — a version string without a digest
or commit beside it becomes a warning. It does not exist in that form today: the file is present and holds **no**
`sha256`/`digest` occurrence (`grep`, today). **What it would change:** the rule, plus fixtures — a claim split across a line break, a digest written
on the next line, a URL continuation — each of which the naive regex must reject and the fixed one must catch.

**Instrument:** `tools/check-claims.py` plus `tools/fixtures/claims/`. **Cost:** the fixtures, seconds per run.

## 7. Retries made safe to repeat, by compare-and-swap — the idempotency key our driver lacks

`gstack` **#5306** (`2026-12-12T04:05:03Z`) is the second half of `30`'s lesson, and it names the mechanism:

- **A retry now replaces rather than duplicates:** `placeReceipt` replaces an existing receipt for the same explicit
  run at the same commit *"without duplicating entries in the runs history block or rewriting unchanged files"*, while
  preserving distinct unnamed runs.
- **The write is guarded, not hoped for:** `persistReadyReceipt` compares the remote notes payload semantically, skips
  redundant note commits when origin already holds an equivalent record, and uses a **compare-and-swap
  `git update-ref`** with a full reconciliation fallback *when local notes have diverged or raced*. That is `28`'s
  lesson (the stop was right, the enforcement was not continuous) applied to writes.
- **Two smaller fixes in the same PR are ours verbatim:** *"wait once instead of polling in loops"* — the driver's
  polling churn — and a four-line tool-parameter reference because agents were calling tools with wrong parameter
  names.

**Applies here:** `run-plan.ps1` writes a ledger row, a branch and a commit per task, with no key that survives a
replay — `14`'s open item. **What it would change:** a `(task_id, attempt, head_sha)` key on the ledger write and a
compare-and-swap on the ledger file, or at minimum a row that says *replayed* rather than a second row that says
*done*. **Cost:** the code change; a fixture that applies the same completion twice and asserts one row.

## 8. Small rules that survive their items

- **`g-harness-evals` #69** (`2026-12-11T19:03:26Z`) — three Wave 3 runner bugs, each our `03` lesson in another
  costume: gbrain embeddings now run **after** code sync behind a fail-closed **≥95% embedded-chunk gate**
  (`HE-WEEK-006`); Gemini CLI setup writes to `$GEMINI_HOME/GEMINI.md` and excludes it, so the repository root stays
  clean; and **timeouts kill the process group** (`os.fork()` + `os.setsid()` writing `agent.pgid` before `exec`),
  tearing down orphaned `gbrain serve` and surviving Docker/QM mounts before archiving (`HE-WEEK-007`). *A pid is not
  a process tree* — the same sentence as `03`.
- **`gstack` #5322** (`2026-12-12T12:55:46Z`) — a bare finding ID from a later review pass merged into pass 1's
  already-fixed entry, *"so later blockers cannot look already fixed"*. Finding IDs now require a pass prefix and bare
  IDs are refused **before** consuming the pass-completion token; legacy logs are separated per pass and ambiguous
  matches marked `unbound`. Ids for entities, names for display — in a review log.
- **`gstack` #5315** (`2026-12-12T15:07:30Z`) — *"Two different repos with the same folder name or colliding remote
  name can no longer share one gstack state folder or leak learnings between projects"*, via versioned `slug-cache/v3`
  ownership, atomic `.repo-identity` markers and a `<slug>-<8hex>` disambiguator identical in Bash and TypeScript, plus
  a fail-closed read of non-UTF-8 identity files. A repo's identity is its remote, not its directory name.
- **`gstack` #5318** (`2026-12-12T08:10:33Z`) — full `/review` compared prior skips with `git diff --name-only
  <prior> HEAD`, so an unstaged or staged edit to a skipped file *"could silently suppress a real finding"*. Now the
  shortlist is *"a shortlist rather than proof"*, and committed, staged, unstaged and non-ignored untracked files are
  all compared. The general form: a decision cached against a snapshot must be revalidated against the tree the next
  decision reads.
- **`inspect_ai` #7312** (`2026-12-11T17:12:08Z`) — the release build packaged a committed viewer bundle without
  checking it against a build of the pinned source; `dist-validation` checked PRs, *"but nothing checks the tree a
  release is built from"*. Every packaging job now `needs` a `viewer` job that builds from the pinned commit and fails
  on a differing, missing or symlinked `dist`, plus a `packaged <commit>` check that the checkout is at the commit the
  check reported. A gate that runs on one tree and a release built from another is the `15` shape with shipping
  consequences.
- **`EveryInc/compound-engineering-plugin` #2138** (`2026-12-12T00:35:53Z`) — an autonomous run can now target one
  approved non-default branch, and every GitHub merge/update call is refused with `target-merge-unpinned` because *"a
  retarget just before the write sends the merge or update to a branch nobody approved"*: the APIs pin the head
  (`expectedHeadOid`) and nothing pins the base, and *"a check after the write cannot undo that"*. Refusing an
  operation whose postcondition you cannot verify is the half `23`/`24` lacked.

## 9. People: Willison on the persistent-mode config axis, and Latent Space on what got productised

Two rows read, each against the question it names.

- **Simon Willison** (`simonwillison.net`, row: *any new instrument?*) — **read, moved, and the answer is still no
  instrument, but there is one dated harness fact.** *"GPT-6.3 Astra (via)"* (**2026-12-11T22:30Z** posted, link
  blog) is a release post with a pelican test and vendor numbers: Terminal-Bench 4.1 **67.3%** for Astra against
  **65.8%** for Fable 5.2, at *"one-tenth of Fable's cost per task"*, with Artificial Analysis noting Fable 5.2
  *"spends ~230k more output tokens per task"* for its 1-point lead; and the Responses API gains **persistent
  reasoning** — `reasoning={"experimental": {"persistent": {"deadline": "24h"}}}` — so *"the model works toward a goal
  across multiple tool calls"* for up to 24 hours. He runs it at every effort level and shows the images; there is no
  gold case, no control and no local measurement, so nothing here is an instrument. What it does is move a *harness*
  parameter into the provider's API: a deadline is now a request field, which is a config axis our `harness-compare`
  could never express against a local llama-server.
- **swyx / Latent Space** (`latent.space`, row: *which harness patterns are being productised?*) — **read, moved in
  window, and the finding is a config-axis number.** `[AINews] GPT-6.3 Astra` (**2026-12-12T04:30:34Z**) collects the
  launch: on OpenAI's KernelGen task, going *"from max effort to persistent took it from 60.8% to 76.5%"*, and unsolved
  math research problems **78.5%** in persistent mode with a 24-hour budget per problem against **67.3%** at max
  effort. Those are vendor/X-sourced, not this queue's measurements, and the roundup says reviews of the new mode are
  *"mixed"* and that it *"takes a bit of relearning vs the old /goal"*. But the shape is the one `29`-`30` have been
  circling: **the harness setting moved the outcome 15.7 points where the model did not change** — which is
  Harness-Bench's conclusion arriving from the vendor side, and a reason to keep a config column in anything we grade.

**Answers to the rows:** Willison supplies no instrument today; the transferable item is that *deadline* and *persistent
mode* are now request-level knobs, so a "long-horizon" claim is a configuration claim. Latent Space answers its row
directly: what is being productised is not a plugin model but a **mode** — a long-running, deadline-bounded reasoning
configuration sold as part of the model, which is the harness 2.0 co-training shape `10` recorded in August.

## 10. Measured here this scan

- **The gate is red and still unactionable**: `protocol: 2 failure(s)`, exit **1** —
  `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt`,
  `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`. `tools/notes-index.ps1` is **still absent** (`ls`
  fails) while `docs/PARALLEL-WORKERS.md` (D5) names it the single writer. `notes/` holds **28** files.
- **Green on nothing, twenty-fifth day** (`15`): `-Repo <empty %TEMP% dir>` -> three `ok` absence lines,
  `protocol: all checks passed`, exit **0**.
- **The gate's waivers are stale**: `spec-baseline.txt has 2 entries that no longer reproduce`; spec check
  `61 checked, 0 error(s) all accepted, 3 warning(s)`; the known-bad fixture arm green by its own test.
- **`omp` is 19.5.0** (unchanged since yesterday) and **its changelog is still out of reach**:
  `~/.omp/agent/last-changelog-version` still reads **19.4.9**. Still **no** `~/.omp/agent/hooks` and no
  `extensions/`.
- **`AGENTS.md` unchanged**: **583 lines / 41,619 bytes**, i.e. still ~9.6 KB past Codex's 32 KB truncation line with
  `omp`'s limit unmeasured.
- **Pins re-verified** with `cd` + `git rev-parse`, and the vendor trees are clean (`git status --porcelain` empty):
  `agent-skills 1401c8b8` (**803** commits behind upstream's tracking ref), `anthropic-skills 867f478a` (**8** behind),
  `superpowers 8ca22dba` (**0** behind its tracking ref, but **5** commits behind `main` by `gh compare`, and upstream
  released **v7.1.0** today — so the tracking ref is stale and the vendor pin is one release behind).
- **Marketplace versions, re-enumerated with their real path** (`.claude-plugin/marketplace.json`, plus
  `.muse-plugin/` for superpowers): **4 files, 8 entries** — `0.6.12` (agent-skills, against release **0.6.19**),
  `6.4.2` x2 (superpowers, against **v7.1.0**), and **5 entries with no `version` key** (all anthropic-skills).
  Correcting `10`/`11`'s *"six files / 10 entries"*: this scan enumerates the four files by walking the vendor tree
  and cannot reproduce six; the sentence that matters is unchanged — under `mattpocock/skills` #1571's rule, none of
  them is seen as updatable.
- **`agentskills.io` re-fetched, text unchanged in substance and still self-contradictory** — `Max 1024 characters`
  (description), `Max 500 characters` (compatibility), and both `Must be 1-1024 characters` **and** `Must be 1-64
  characters` for `name` (2 occurrences each); **0** occurrences of `triggers`.
- **The working tree is another writer's**: `M logs/nightly.log`, `M logs/plan-state.db`, `D logs/run-plan.pid`,
  `M logs/runs.log`. Left alone; this commit stages only the report, the two queues and the README index. The three
  HTML/XML files this scan fetched here were deleted before committing.
- **`iimage` read only, no write and no movement**: head `cb39368`, `Cargo.toml` **0.235.1**; `docs/PLAN.json` **221**
  rows — **214** done, **4** pending, **2** blocked, **1** running; `docs/rows/` **221**; `logs/` **236**
  `plan-*.log`, **64** with `TIMEOUT:`; `docs/RESUME.md` **863,531 B** — byte-identical for a third day, so its `:65`
  ("180 rows – 176 done, 4 pending") and `:73` ("master `0.212.0`") claims remain false for an eighth consecutive day.

## 11. Ranked shortlist

1. **A run that executed nothing must not be a pass** — `gstack` #5312, 2026-12-12T04:35:02Z (all-skipped ->
   `ZERO_RUN`; remote-only -> `DEFERRED` at exit 0; cached green results invalidated by a schema bump). Our gate is
   green on an empty repository for the twenty-fifth day. **Test here:** a `tools/fixtures/` suite with every test
   skipped + a declared remote-only lane + one clean control, as arms in `tools/protocol-check.ps1`; about a second.
2. **The control arm's instruction files are part of the measurement** — `gstack-evals` #566, 2026-12-12T09:19:53Z.
   Our plain arm runs inside this repository, where `AGENTS.md` (41,619 B) is loaded by design. **Test here:**
   `tools/harness-compare.py` records `instruction_files:` per arm and a marker check in a fixture repo; the recording
   is free.
3. **Negative controls for skill routing** — `gstack-evals` #560 / `gstack` #5304, 2026-12-11T18:44Z / 2026-12-12T08:52Z
   (`should_trigger: false` bucket, 4-axis scorecard, 310 s cache-isolation rule for cost arms). Our 60 descriptions
   have never been scored on requests that must *not* load them. **Test here:** a 10-20 request list scored offline
   against our descriptions; minutes, no model.
4. **A scanner that normalises whitespace misses its literal** — `g-harness-evals` #70, 2026-12-11T23:32:03Z (join
   continuations verbatim, preserve indentation; split `from=` walked past `@sha256:` enforcement). **Test here:**
   `tools/check-claims.py` digest rule with fixtures split across continuations; seconds.
5. **A retry that cannot be repeated is corruption** — `gstack` #5306, 2026-12-12T04:05:03Z (in-place receipt replace,
   semantic note compare, compare-and-swap `git update-ref`, reconciliation on divergence). Our ledger has no replay
   key. **Test here:** a driver fixture applying one completion twice and asserting one row.
6. **Calibration thresholds for any router** — `gstack` #5301, 2026-12-11T23:12:57Z (`minMetaTerms 2`, `minIdf 5.2`,
   `minMargin 1.22`, advisory framing, `null` by default, not wired to a hook). **Test here:** score our 61
   names/descriptions against the 114 `iimage` briefs offline and compare with the measured 0 of 114 that name a
   skill; minutes.
7. **A timeout must kill the tree, not the pid** — `g-harness-evals` #69, 2026-12-11T19:03:26Z (`os.setsid` + PGID
   teardown before archiving; ≥95% embedding coverage gate; `$GEMINI_HOME/GEMINI.md` hygiene). Ours is `03`'s
   two-resident-servers teardown. **Test here:** `run-plan.ps1` timeout path — assert no surviving child after a
   killed session; one fixture run.

Also in the window, not ranked: `gstack` #5315 (repo identity is the remote, not the folder name; `slug-cache/v3`,
`.repo-identity`, `<slug>-<8hex>` parity between Bash and TypeScript), `gstack` #5322 (pass-prefixed finding IDs; bare
IDs refused before the completion token is consumed), `gstack` #5318 (a cached skip revalidated against the working
tree, not `HEAD`), `gstack` #5304 (eval-plan Step 1d: Harbor task folders, Stage-0 audit of 5-10 trajectories,
`timeoutMs >= 300s` for reasoning models), `gstack` #5290 (10 skill descriptions tightened; trimmed catalog summaries
now preserve negative-scope sentences), `inspect_ai` #7312 (release build fails unless the viewer `dist` matches the
pinned source), `inspect_ai` #7323 (Groq cached prompt tokens priced at the cache rate, reasoning tokens recorded),
`EveryInc/compound-engineering-plugin` #2138 (refuse a merge whose base cannot be pinned), `obra/superpowers` v7.1.0
(§3), `amd/gaia` v0.28.1 with 60 commits (§13), `mattpocock/skills` #1585 (wayfinder decisions).

## 12. Checked and nothing moved

| source | state in this window |
|---|---|
| `vercel-labs/skills` | **zero commits** — second day after the mutation-prune work of `11`; release still v1.10.1 (2026-12-04) |
| `kunchenguid/no-mistakes` | **zero commits**; release still v1.106.1 by `releases/latest`, newest tag v1.111.0 |
| `addyosmani/agent-skills` | **zero commits**; release 0.6.19; pin `1401c8b8`, **803** behind its tracking ref |
| `anthropics/skills` | **zero commits**; pin `867f478a` (local, **8** behind); `marketplace.json` still carries 5 entries with no `version` |
| `dsifry/harnesseval` | **zero commits**; dormant since 2026-10-27 |
| `asmartbear/asb-skills` | **zero commits**; dormant since 2026-10-22 |
| `ai-evals-course/evals-skills` | **zero commits**; dormant since 2026-09-24 |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits** after yesterday's breaking auth alignment; dormant again since 2026-12-11. Hook catalogue and observe-not-intercept boundary unchanged |
| `cursor/plugins` | **5 commits, catalogue only** — Nansen, Polymarket, Runneth added as third-party plugins. Plugin model unchanged; standing question 1 unchanged |
| `agentskills.io` specification | **re-fetched, unchanged in substance** — `Max 1024` / `Max 500`; `name` both `1-1024` and `1-64` (2 each); **0** `triggers` |
| `martinfowler.com` (Böckeler outlet) | **checked, nothing in window** — feed `updated` still 2026-12-05T20:10+05:30 ("Fragments: December 5"); the row's question was last answered on the 2026-12-05 fragments (§13 of `05`) |
| `www.producttalk.org` (Torres row) | **checked, nothing in window** — newest two items 2026-12-08 and 2026-12-07, both already read; the 2026-11-19 reading stands |
| `simonwillison.net`, `latent.space` | **moved, read as the two people rows** (§9) |
| `www.svpg.com`, `ampcode.com`, `itamargilad.com`, `newsletter.kentbeck.com` | **checked, nothing in window** — Cagan 2026-11-06, Amp 2026-12-03, Gilad 2026-11-17, Beck newest 2026-12-09T16:37Z (read in `10`'s window) |
| `amd/gaia` | **60 commits, v0.28.1 (#10427, 2026-12-11T20:25:52Z), product work** — a phone app with pinned TLS pairing, sandboxed Workspace permission mode, native xlsx/pptx indexing in `gaiacpp`, `checkModelLoaded` that *"reads what is loaded, and fails loudly"* (#10370), retry waits timed by the clock (#10494), three Python agent guards brought in line with `gaiacpp` (#10422), lint `--files` with JSON output (#10314). No dated harness-improvement claim |
| `EveryInc/compound-engineering-plugin` | **9 commits, `afg` branch-targeting work** — #2138 (§8), #2140 lease/ledger consistency on write errors, #2141 decision pages within the allowed write scope, #2139 parked jobs in digests, #2146 verification worktrees preserved through cleanup, #2156 project review receipts accepted before shipping. Release still v3.40.0; no eval cell |
| `UKGovernmentBEIS/inspect_ai` | **6 commits, no release** — #7312 (§8), #7331 GPT-6.3 Astra support, #7323 cache-rate pricing for Groq, #7329 "gated tests" renamed "opt-in tests", #7328 a live-proxy test no longer calling a retired model |
| `garrytan/gstack-evals` | **8 commits, all pre-spend hardening and model wiring** — #560/#566/#567 (§2, §4), #561 sandbox infra-noise isolation and reasoning-model bounds, #562-565 Astra judges/defaults/VM choice |
| `garrytan/g-harness-evals` | **7 commits, one plan frozen** — #70/#69 (§6, §8), #72 freezes the GPT-6.3 Astra five-harness scoreboard (52 Terminal-Bench 2.1 tasks, symmetric OOM classification, safety stops persisted, zero infra errors in the smoke), #66 four-bucket suite, #68 Ideal Harness v2 preregistration, #71 Astra pricing. No counted result |
| `mattpocock/skills` | **1 commit** — #1585 records resolved decisions under a "Decisions so far" heading in `wayfinder`; release v1.3.2 |

## 13. Queue updates

`SOURCES.md` gains this window's read marks and the 2026-12-12 scan-log block. `PEOPLE.md` records Willison (read,
moved, still no instrument — the release post adds persistent-mode-as-a-request-field) and Latent Space (read, moved:
persistent mode took a task from 60.8% to 76.5% on the vendor's own harness). `README.md`'s report list gains the
2026-12-12 row.

Three queue defects corrected here rather than repeated: (a) the vendored marketplace files live at
`.claude-plugin/marketplace.json`, and enumerating them finds **4 files / 8 entries**, not the "six / 10" recorded in
`10` and `11`; (b) `superpowers`' tracking ref says **0 behind** while `gh compare` says **5** commits and one release
behind — the tracking ref is stale, so a pin check that trusts only `rev-list HEAD..@{u}` under-reports; (c) the
`agentskills.io` page still states two contradictory `name` limits, which is worth keeping in the row because it is the
reason our checker's own regex is the authority.

Rule 4 keeps this commit to four paths: `HARNESS-NEWS-2026-12-12.md`, `SOURCES.md`, `PEOPLE.md`, `README.md`. The
`logs/` changes in the working tree belong to another writer. The harness-comparison paragraph in `README.md` is now
**five** runs stale (`HARNESS-COMPARE-2026-12-06f.md` is the newest arm table, committed `6b83cdc`); that is a decision
for the paragraph's owner, not a scan edit.
