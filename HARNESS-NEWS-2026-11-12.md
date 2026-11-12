# HARNESS-NEWS-2026-11-12 — three of four eval stages stopped for *supply*, and a supply count taken outside the frozen sandbox collapsed from 21 units to 2

**Scanned 2026-11-12**, window = `2026-11-11T16:15Z` → `2026-11-12T16:15Z` (since `11`'s last push).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `omp --version`, `omp read omp://hooks.md` (the return-shape lines only), `git log -1` and
`cat` over `tools/`, `grep` over `C:/Users/kevin/iimage/scripts/run-plan.ps1` (read only), `df`, `gh api` over GitHub's
REST API, and `curl` over `raw.githubusercontent.com`, `opensource.googleblog.com`, `reforge.com` and
`agentskills.io`. Nothing written outside this repository.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our protocol
gate could not fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts),
`11` (a published eval found its own task images leaking the answer through git).

**Today's headline is not a release and not a defect.** It is that the published eval lab ran out of **gradeable
units**, three times, on three different questions — and one of those stops is a measurement-method error with a
one-sentence rule: a supply count taken outside the sandbox you froze does not survive inside it.

## 1. `gstack-evals` #334 (merged 2026-11-12T10:52:59Z): the planning probe counted 21 under one sandbox, the frozen one admitted 2 of 51

The stop record `wiki/board/2026-11-12-geva-525-eng-review-build-read-stop.md` opens with its own takeaways:

> *"The planning probe counted 21 gradeable changes with its own test runs. The sandbox the preregistration froze
> for grading admitted 2 of the 51 candidate changes, against the 16 the pilot needs. You should screen candidate
> units inside the exact sandbox you freeze, before you fix a sample size."*

The drop table, first reason only, all 51 candidates:

| Reason | Count |
|---|---:|
| Qualified | 2 |
| No functional case passes on the merged tree | 16 |
| No test runner for the ecosystem (bun test 3, PHP 3, JVM 3, Ruby 2, Dart 1, Node-tested-from-Python 1, Python in a subdirectory 1) | 14 |
| No later-fix case held the 3-run rule | 6 |
| Licence text did not match, or no licence file | 4 |
| Unit image did not build | 3 |
| Leak scan found a later line in the session image | 2 |
| Test runner missing from the image | 2 |
| No test source | 1 |
| Gate crashed | 1 |

The frozen sandbox is described exactly, and it is the ordinary one: *"mounts the repository read-only, runs tests as
a non-root user with no network, installs dependencies at the base commit, and gives /tmp 2 GiB."* Of the 9 units it
diagnosed, **3 have tests that write into the repository** (2 Python suites on a read-only file system, 1 vitest
group that could not open a file for writing), 2 could not compile offline because cargo could not find a crate the
base-commit install did not fetch, **1 Go unit filled the 2 GiB `/tmp` compiling its test binaries**, 1 vitest could
not resolve an import, 2 had no functional test group at all.

Two harness bugs are recorded, and the second one is a class we have not named before:

> *"**The leak gate crashed on large changes.** It passed every needle line to git grep as its own command-line
> argument. A change that adds tens of thousands of lines passed the kernel's argument limit, and the unit build
> stopped with an internal error. … On a synthetic repository, the old and new code return the same needles at 5 and
> 300 added lines; at 40,000 the old code crashes and the new one returns every needle."*

The first is ownership of the tree the agent reads: *"Every review and build session sees the repository at its base
commit, with agent instruction files (CLAUDE.md, AGENTS.md, .claude) stripped. Our run kit built 28 of the 51 base
trees with an older helper that keeps those files. The harness's own tree check refused the first such tree before
any session existed."*

And the stop line did its job: *"No paid model call ran. Every model budget line closed with nothing committed."*
Spend was **$2.52** of host time (one Ubicloud standard-8, 10.1 hours at $0.2496/hour, *"its public price"*) plus
about **$29** of agent time, against $0 committed on the model lines.

An exploratory re-screen outside the preregistration (writable repo copy, `/tmp` 8 GiB, dependencies installed from
the merged tree) moved **3 comparison units** past the functional check, all 3 passing the frozen recount — one of
them *"new"* — and it states its own limit: *"The three changes ran together, so this reads error output and does
not measure each change on its own."*

- **Applies here, and it is first for a reason.** Every number we publish about a task — a 25-minute slot, a suite
  gate, a startup budget — is counted under one condition and quoted under another. `ai_bench/image-models-20261020`
  is the sharp case: its startup/folder/refresh budgets and its merge-equivalence gate were measured on this box,
  under this RAM state, with the venv it has now. `gstack-evals` #334 is what happens when the supply of *testable*
  work is counted in a lighter condition than the one that will grade it, and the honest repair was to **stop, not
  to re-run** into a bigger sample.
- **Which file changes:** `docs/EVAL-CELL.md` (the cell shape `10` §3 and `11` §12 say does not exist yet) gains a
  mandatory *supply screen inside the frozen sandbox* step, and the rule that a count taken elsewhere is a plan, not
  a supply number. No code.
- **Instrument + cost:** a count, not an eval — run the frozen gate over the candidate list and report
  `n_qualified / n_candidates` **before** a sample size is written down. Minutes to hours of machine time, no
  inference. The published known-bad case is 21 → 2.

## 2. `gstack-evals` #333 (merged 2026-11-12T08:04:54Z): a screen that passed 94% of draws keyed 0 of 62 units

The plan-devex-review eval never reached a model. Its funnel, quoted from
`wiki/board/2026-11-12-geva-484-devex-supply-results.md`:

> *"Raw draws in seeded order 6,143 → kept 113 → calibration draws 66 → screen-positive 62 (94%; the pilot had 30%) →
> flagged by Argon's triage 16 → key read found no item 5 → key read, then both audit rounds failed 11 → **Keyed 0**"*

> *"**k**, the share of screen-positive units that end keyed, is 0 of 62. The exact 95% interval is 0% to 5.8%. The
> pilot's planning figures (12% of positives keyed, with triage keeping 9 in 10) put it at about 10.8%, outside the
> interval. At any k inside the interval, filling the calibration set needs at least 290 calibration draws, more
> than four times the 66 in hand."*

The audits are the interesting part: *"GPT-6.1 Sol passed none and Opus 5.5 passed 6"* of 25 rounds each, and the
failing audits split into two kinds — a real project or package name still showing through the alias map (**21 of
Sol's 25** and **14 of Opus's 19**), and a key item its records do not support (**23** and **16**). The mining also
stalled on a GitHub secondary rate limit from 22:29 UTC on 2026-11-11, at 6, 3 and 1 queries in flight and after a
58-minute rest, while *"the miner's own use was small, about 374 GraphQL points an hour against a 7,800 budget."*

- **Applies here:** a screen is only worth its cost if it rejects most of what it sees; at 94% pass it *"saves the
  paid steps no work"* (their words, in the post's first takeaway). Our own analogue is the spec checker's baseline:
  it currently accepts 2 of the 2 errors it sees, so its reject rate on real trees is 0% by construction.
- **Which file changes:** none today — this is the argument for #2 in the shortlist, not an edit.
- **Instrument + cost:** for any gate, print `accepted / seen` next to `seen`. One line in
  `tools/protocol-check.ps1`; minutes.

## 3. `gstack-evals` #329 (merged 2026-11-11T17:41:21Z): the baseline the agent could edit, a malformed log that threw before the halt, and a halt recorded as a completed run

Three fixes, each *"written test-first, and its test fails on the old code and passes on the new"*:

| # | Change | Our counterpart |
|---|---|---|
| 1 | *"pf_turns keeps the base repo's git filter lines in its own memory and passes them to state.sh on stdin. state.sh no longer reads `<work>/inv.filters` inside the container, where the agent could edit or delete it to hide a filter it planted. If the baseline is lost, state.sh names every filter, so a lost baseline never hides one."* | `tools/spec-baseline.txt` is exactly that file: inside the tree the agent works in, read from disk, with no check that it is the committed version |
| 2 | *"A pf-opens.jsonl line that isn't JSON … now counts as an open that may have happened. pf-run stops the driver and halts with `E_PF_FINALIZE_HALT`, never the cap-stop exemption."* | a gate input that will not parse is `unread`, never `clean` — `11` §4's rule, now shipped |
| 3 | *"pf-run's POST /stop now sends `{"code":"E_PF_FINALIZE_HALT","session":"..."}`. The driver writes a `halt_stop` line to sessions.jsonl, settles every stage still serving as failed with a halt scope (never completed), and exits 2. Before, the driver marked every stage completed, unrun stages included, and exited 0."* | `run-plan.ps1` line 1037 collapses every non-zero exit into `failure = "session exited N"` and exits its own way |

- **Applies here:** item 1 is the one nobody in this queue has published before, and it lands on a file we already
  own. `tools/protocol-check.ps1` reads `tools/spec-baseline.txt` from the working tree and accepts any exact line
  match. A worker (or this scan, at 03:00, unattended) can append its own violation to that file and the gate will
  print `error(s) all accepted`. The file's own header says *"Adding a line is a decision with a date and a reason"* —
  text, and `09`/`10` measured what text-only rules are worth. Items 2 and 3 are `10` §3's outcome table and `11`
  §3's interrupt row, still unwritten on our side.
- **Which file changes:** `tools/protocol-check.ps1` — read the baseline's **committed** blob (`git show
  HEAD:tools/spec-baseline.txt`) as the trusted copy, and treat a working-tree baseline that differs from it as
  `note` (or `FAIL` once a fixture proves it), while still using the working copy so a deliberate edit can be
  reviewed in the same commit. `tools/spec-baseline.txt` unchanged.
- **Instrument + cost:** one fixture — copy the repo, append `bogus\path\SKILL.md: description 9999 > 1024 | accepted
  today` to the baseline, run the gate with the checker pointed at the known-bad tree, and require it to refuse.
  Minutes, no inference. The known-bad case is real: it is the exact edit that would mute `06d`'s three findings.

## 4. `garrytan/gstack` v1.99.1.0 (published 2026-11-11T19:19:56Z) and the #4310 v1.99.2.0 release PR (merged 2026-11-12T09:36:58Z)

Two merges are worth carrying, both about a *decision* being recorded by an actor that is not the one it constrains.

**#4304 (2026-11-12T01:49:09Z), the lander must accept each owner-approved gate change:**

> *"`gstack-ship-queue land --pin` works out the gate dispositions the approval store applies at the pin, prints each
> as a `GATE_DISPOSITION:` line, and merges only when the lander passes `--accept-gate-disposition <approval id>` for
> every one. It refuses with `QUEUE_GATE_DISPOSITION` when one isn't accepted, when an accepted id names nothing, or
> when the receipt or PR body leaves one out, changes one or invents one. It never trusts the receipt for this."*

And the completeness half: *"`gate_dispositions` is always written, as `[]` when none applies, so a merger reading
another state root, or a store that lost a row after the receipt, refuses instead of reading as nothing to accept."*
A disposition also counts only with every field the writer writes, `source: gate`, and the store's own branch — so
*"hand-made rows are ignored"*.

**#4297 (2026-11-11T19:18:16Z), the stable cut no longer counts its own check runs:** *"`gateVerdict` …
now sets aside the check runs that the stable-release workflow produced itself … It then drops only the check runs
whose `id` is one of those job ids, because an Actions job's id is its check run's id."* The first version matched
on `check_suite.id` and was rejected in review because *"GitHub files a check run that a workflow creates through the
API with `GITHUB_TOKEN` under some github-actions check suite on that commit, and the creator can't choose which"* —
so a red `main-backstop` could have been set aside and the cut released past a failed backstop. It *"fails closed to
today's behaviour"* if the lookup fails.

Also merged, both "a check that fails correct work": **#4321 (15:44:37Z)** — a path containing `[` or `]` was refused
as a glob, so *"`app/api/items/[id]/route.ts`"* failed with `DOCS_RESULT_INVALID`, *"the retry produced the same list
and failed the same way, so the run stopped"*; the fix accepts a glob-looking path that names an existing file, and
8 tests fail on main and pass on the branch. **#4318 (12:42:41Z)** — a tests-only diff *"printed a plan with zero
readers for such a diff, so the only review was the author re-reading its own work"*, now one batched Testing reader;
a docs-only diff still plans no reader.

- **Applies here:** #4304 is the shape our repo lacks. `tools/protocol-check.ps1` is a gate living in the same tree
  it judges, so a change to the gate is currently reviewed by exactly the actor whose work it judges — the same
  "author re-reading its own work" #4318 names. #4297's lesson is the identity rule from `11` §1 in a second place:
  *an identity that omits an input is not an identity*, and the fix is to key on the narrowest true id (job id, not
  suite id) and to fail closed.
- **Which file changes:** `docs/PARALLEL-WORKERS.md` (a gate-file change is accepted by id in the PR that lands it,
  and an empty set is written as `[]`), `tools/protocol-check.ps1` (print the gate's own blob sha, so a PR that
  changes the gate is visible in the pass line).
- **Instrument + cost:** the gate prints `gate=4f7bed2` (its own `git rev-parse HEAD` blob) — free; the fixture is
  the #4321 class, one bracketed existing path per fixture tree, minutes.

## 5. `EveryInc/compound-engineering-plugin` **v3.38.0** (2026-11-11T22:06:51Z) and **v3.38.1** (2026-11-12T04:00:42Z)

**#2060 (2026-11-11T20:33:15Z), `ce-retro` — "look back over agent sessions and fix what slowed them".** This is
`mattpocock`'s `retro` idea shipped with its admission test spelled out:

> *"An item must cite the sessions where it cost something, its cause must still be on the current tree, a check that
> could show the fix is unneeded must fail to [fire], and the total cost must outweigh what the fix costs from then
> on. … At most about five items are proposed; the rest go to `candidates.md` with the check that dropped them.
> Proposing nothing is a complete result."*

And a fix-ordering rule worth stealing verbatim: *"Removing something comes first, then a check, a pointer or doc
fix, a reviewer standard, and only then a new instruction."* It reads the current session by default and *"falls back
to the last finished session when the current one has no work yet"*, across Claude Code, Codex, Cursor, Pi and
oh-my-pi, *"including subagents and every worktree of the repo"*.

**#2062 (22:04:33Z)** is a conventions test for the bug class it names: *"CI now fails when a skill runs a bundled
script by a bare relative path, such as a fenced `bash scripts/x.sh`. That is the bug class behind #764, #811, #898
and #943: the Bash tool starts in the user's project, so the call misses the script."* Validation is the standard we
would want — append the bad fence to a real skill, watch it fail and name the file and line, then remove it — with
the guard's limits stated: *"the guard does not see a script path passed through a variable. It would also flag a
fenced directory listing whose line starts with `scripts/`, or `cd "$SKILL_DIR" && bash scripts/x`."*

**#2054 (21:34:33Z)** is the escalation-tier config `11`-queue's `advisor` row asked for, with the honest field:
`CE_ELEVATION_EFFORT` (`low|medium|high|xhigh|max`); *"An invalid value fails closed with a `status: failed`
envelope rather than dispatching at a different effort, and every result envelope now carries `requested_effort`
plus `served_effort` recorded as `unverified`."* **#2063 (2026-11-12T03:05:47Z)** decodes doc and git text as UTF-8
in the validator and review-scope scripts.

- **Applies here:** three of our four files could take a rule each. `ce-retro`'s *"proposing nothing is a complete
  result"* is the empty-answer state `11` §2 needed; its *"removal first"* ordering is the opposite of our habit of
  adding a check; `requested` vs `served` is the "a fallback must announce itself" rule from `AGENTS.md` as a field;
  #2062's bug class is real for our vendored packs, which are copied trees whose scripts a session runs by relative
  path.
- **Which file changes:** `skill://lab-evidence-discipline` (an empty finding is a result; `served` is recorded
  whenever a fallback fires); `tools/check-skills-spec.py` could gain #2062's fence rule as a *warning* (third state)
  rather than an error. No change to the vendor trees.
- **Instrument + cost:** #2062's validation is the template — plant the bad fence in `tools/fixtures/bad-skills`,
  require a named failure, remove it. Minutes.

## 6. `UKGovernmentBEIS/inspect_ai`: completeness on the record, and a count that counted one sample twice

`10` §6 and `11` §4 asked for `checks=N of M`, incomplete refuses. Upstream shipped the idea for eval logs the same
day, in **#6476 (merged 2026-11-12T14:44:36Z)**:

> *"When a task's dataset is a `SampleSource`, the log's dataset spec lists only the seed samples. … `results` is
> missing when the eval errors or is cancelled before any sample finishes. So the log of such an eval has no total …
> New optional field `EvalLog.total_samples`: the number of sample/epoch runs accepted for this eval attempt. …
> It is written to the log header when the eval finishes, whether it succeeded, errored or was cancelled."*

It also states the third state: *"`None` means unknown: logs written by older versions, and running or crashed logs
(the count is written only at finish)."*

**#6507 (2026-11-11T19:52:06Z)** is a double-count with a precise repro: *"two samples, the solver raises on sample 2,
the scorer raises on sample 2, `score_on_error=True`, `fail_on_error=2`. On `main` the log status is `error`"* — one
bad sample counted twice because each recorded error called `handle_error`. Also today: **#6493** *"vLLM and SGLang
server API keys are no longer written to logs or startup errors"*; **#6511** *"long requests no longer retry forever
on the 10 minute read timeout"*; **#6165** *"recovered samples keep their store"*; **#6500** a bridged agent's host
tools *"make no model call after a limit is reached"*; **#6315** a design doc for *"excluding samples and zeroing them
from an empty-attempt eval"*. Newest release is still **0.3.289** (2026-11-10T16:55Z); all of the above is on main.

- **Applies here:** `tools/protocol-check.ps1` prints `spec check: N checked, E error(s) all accepted, W warning(s)`
  and nothing about how many arms ran, so a run in which one arm did not reach its comparison prints the same line as
  a complete one. `10` §6's rule is unchanged and still unwritten.
- **Which file changes:** `tools/protocol-check.ps1` — a `checks=N of M` total on the pass line and a non-zero exit
  when `N < M`; `tools/spec-baseline.txt` needs no change.
- **Instrument + cost:** the existing fixture arm (`-SpecRoot tools/fixtures/bad-skills`) is already the incomplete
  case: delete the fixture and the gate must announce `checks=2 of 3`, not `ok`. Minutes.

## 7. New source: **Agent Skills joined the Linux Foundation's AAIF** (Google Open Source Blog, 2026-11-11) — and the spec we violate has not moved since 2026-08-04

`opensource.googleblog.com`, "Scaling AI agents with open standards: Kurtis Van Gent on MCP and Agent Skills joining
the AAIF", **Wednesday, November 11, 2026**:

> *"Following Anthropic's donation of the Agent Skills specification to the Linux Foundation's Agentic AI Foundation
> (AAIF) alongside MCP, engineers from Google, Anthropic, OpenAI, and the wider ecosystem are now co-maintaining the
> standard under vendor-neutral governance."*

Two other dated facts in the same post: the *"July 28, 2026 MCP specification, which transitioned MCP to a stateless
model"*, and the mechanism that justifies our current harness — *"By loading only a lightweight YAML frontmatter name
and description at startup, and pulling the full SKILL.md instructions … into context only when a task requires them,
Agent Skills commoditized context the same way MCP commoditized tools."* It also names a next step with no artefact
yet: *"efforts around Agent Plugins and proposals for serving Agent Skills over MCP."*

I then re-read the specification page itself: `https://agentskills.io/specification` still carries
`lastModified: 2026-08-04T22:53:14.470Z` in its own build metadata, still requires a `description` of **max 1024
characters**, still says *"License name or reference to a bundled license file"*, and still calls `allowed-tools`
*"(Experimental)"*. So the governance changed and the rules we violate did not: `07` §9's three measured violations
(`description` 1068 by value, a 605-line body against a *recommendation*, a `template/` whose name breaks the rule it
documents) stand, with two of them in `spec-baseline.txt` as accepted.

- **Applies here:** standing question 1 gets a governance answer rather than a technical one — the extension point we
  chose is now vendor-neutral, which raises the cost of our prose-sha vendor pins (a standard with a maintainer will
  move) and lowers the cost of staying on skills. Nothing to adopt.
- **Which file changes:** `SOURCES.md` (new row); `AGENTS.md`'s pin sentence if we ever move a pin. No code.
- **Instrument + cost:** none. Reading only.

## 8. The rest of the day, briefly

- **`kunchenguid/no-mistakes` #1765 (2026-11-12T02:30:26Z)** — `test.path_instructions`, *"mirroring
  `review.path_instructions`: same `{path, instructions}` shape, same matcher, same trusted-default-branch-only rule,
  same entry/byte limits"*, injected into Test evidence and repair prompts *"after the repository runbook"*. It is
  the first path-scoped instruction mechanism in this queue that is **read only from the trusted default branch** —
  the same custody rule as `gstack-evals` #329 item 1, applied to prose instead of a baseline.
- **`mattpocock/skills` #1416 (merged 2026-11-12T08:42:38Z)** — two lines: *"'job' is the CI vendor's word"* moved
  under *Avoid* as *"a CI vendor's workflow file and its jobs are where a task is wired up, not the task"*, and the
  Explore task now *"checks the ticket's claims against the codebase, reproducing them where it can … and leaves its
  findings on the ticket for the implementer. It never pushes."* Standing question 4 gets a data point on briefs:
  the cheapest brief improvement in the queue this week was wording that removed a word's ambiguity, not a new field.
- **`cursor/plugins`** — catalogue churn: Front **#1214 (06:21:17Z)**, NetSuite **#1213 (2026-11-11T23:09:34Z)**, Gong
  OAuth made optional **#1216 (06:53:42Z)**. Plugin model unchanged.
- **`amd/gaia`** — **three** RCs in eight hours: v0.26.0-rc19 (08:20:30Z), rc20 (11:16:13Z), rc21 (16:03:49Z), all
  carrying the same breaking notes as rc17 (`GAIA_DYNAMIC_TOOLS_TAU`/`_MAX` gone; `use_chatgpt`/`use_openai` gone;
  `gaia-agent-chat` merged into the flagship). Still no dated artefact behind the "builds and improves harnesses"
  claim; recorded, not adopted.

## 9. People: Reforge / Brian Balfour — the row read, and two Reforge posts that answer it better than Balfour does

One queue row, two artefacts, both dated and both readable; the second is by Sandhya Hekte and Justin Bauer of
Caliber, so the row's attribution is stated rather than smoothed (the same treatment `10` gave swyx/Latent Space).

**"Your Team's AI Is Siloed. Here's How to Start Fixing It."** (`reforge.com/blog/the-compounding-os`, **2026-08-21**,
recap of a Reforge event by Sachin Rekhi; the row's question is *any published framing of AI-native product process*).
The framing is a "Compounding OS" with a numbered claim and a measured gap:

> *"Elite teams are seeing 2–3x productivity gains as measured by merged PRs. Average teams are seeing 20–30%. The
> difference isn't the tools. It's the system."*

Its skill-library hygiene rules are the part that lands on us: *"skills should have discrete owners who are
responsible for keeping them working; one skill per workflow rather than forked variations; and functional experts
should become skill managers"*, plus a directory — *"the native skill-browsing experience inside agentic platforms
isn't great, so a dedicated directory makes skills findable"*. Context is ranked by reliability: *"Local files are
fastest and most reliable … MCP servers … API calls … Browser agents are slowest and least reliable."*

**"The Eval Rubric Is Your Agent's Behavior Contract"** (`reforge.com/blog/eval-rubrics`, **2026-09-21**). Four
sections every rubric needs, and one sentence that is ours: *"**Trajectory.** How did the agent do the work? … is
about the agent's actual behavioral path through its tool calls, and **engineering owns the harness**."* The rest:
*Outcome* (what it produced, was it correct — *"the smallest part of the story"*), *Governance* (*"What must the agent
never do … this section should be the most complete in version one"*), *Experience* (turn count, tone, concision).
Scoring targets differ per criterion: *"Must-haves should be close to 100% … Ambitious, differentiating capabilities
might be acceptable at 50% — in fact, if you're hitting 100% on everything, you probably waited too long."* And two
counter-arguments to our habits: *"Don't use an LLM to write your rubric … the one thing that requires genuine human
judgment is the thing you shouldn't outsource"*, and *"Negative traces often aren't system prompt problems … the issue
might be in the retrieval pipeline."*

- **What it changes here:** vocabulary for the eval cell we keep not writing, and a direct indictment of our ledger
  (it counts `Outcome` tasks and has no `Trajectory` or `Governance` column). The Compounding OS row also makes
  `06b`'s finding worse in a useful way: a vendored pack 803 commits behind, with no owner and no drift check, is
  precisely the *"forked variations"* its hygiene rules forbid — and our skill index is a native list, not a
  directory with owners and popularity.
- **Which file changes:** `docs/EVAL-CELL.md` (four sections as headings, a target per criterion, and *who owns each*
  — human, not model); `PEOPLE.md` row updated with the two dates and the no-Balfour-framing caveat.
- **Instrument + cost:** none. Vocabulary only.

## 10. Ranked shortlist (7)

1. **The trusted copy of a gate's baseline must be outside the agent's reach** (§3 item 1: a baseline the agent could
   edit or delete *"to hide a filter it planted"*, fixed by keeping it on the host and passing it on stdin, with
   *"a lost baseline never hides one"*). Ours is `tools/spec-baseline.txt`, read from the working tree, and it is
   the one file whose edit mutes every other finding we have. *Why first:* it is the only item that can turn our gate
   green for a violation we already measured, it costs one fixture, and the fix is a comparison against `HEAD`.
2. **Screen supply inside the frozen sandbox, before fixing a sample size** (§1: 21 → 2 of 51; §2: 0 of 62 keyed,
   95% CI 0–5.8%, screen passing 94%). *Why second:* it is a mechanical count that prevents a whole experiment, and
   it applies to our gates' own "measured under condition A, quoted under B" habit.
3. **A halt is not a completion, and an interrupt is not a failure** (§3 item 3: `halt_stop`, stages *"settled as
   failed with a halt scope (never completed)"*, exit 2; `run-plan.ps1` line 1037 still maps every non-zero exit to
   `"session exited N"`). *Why third:* the row already has a published shape, our timeout path shows the table is
   half-written, and the failure mode is a worker's turn recorded as a result.
4. **A gate that crashes on large input is not a verdict** (§1 bug 2: every needle passed as its own argument, *"at
   40,000 the old code crashes and the new one returns every needle"*; fix `git grep -f`). *Why fourth:* our own
   bulk-input path does not exist yet — this is a constraint on the leak check `11` §1 asked for, and it is cheaper
   to build it with `-f` than to find out.
5. **`checks=N of M` on every pass line, and `unread` as a third state** (§6: `total_samples` written *"whether it
   succeeded, errored or was cancelled"*, `None` = unknown; §3 item 2: a malformed log *"counts as an open that may
   have happened"*). *Why fifth:* `10` §6 and `11` §4, third day, still a one-line change in `tools/protocol-check.ps1`
   — and the fact that it keeps not being written is now the finding.
6. **An empty set must be written, not omitted, and accepted by id** (§4 #4304: `gate_dispositions` *"always written,
   as `[]` when none applies"*, the lander accepts each one by id, *"It never trusts the receipt"*). *Why sixth:*
   our gate lives in the tree it judges, so the gate's own change is the change nobody reviews; the mechanics are a
   printed blob sha plus a rule in `docs/PARALLEL-WORKERS.md`.
7. **Give the eval cell its four sections before it has data** (§9: Outcome / Trajectory / Governance / Experience,
   with a target per criterion and a human owner; §5 `ce-retro`: *"proposing nothing is a complete result"*,
   *"removal comes first"*, `requested` vs `served`). *Why last:* it is prose in a file that does not exist yet, and
   prose has no instrument — but `11` §12 said the missing file was itself the finding, and this is the cheapest
   template we have for it.

**Deferred, deliberately:** Agent Skills' move into the AAIF (§7 — governance news with no rules change and nothing
to adopt); `Agent Plugins` and "skills over MCP" (§7 — named, no artefact); `amd/gaia` rc19–rc21 (§8 — three RCs in
eight hours on a marketing claim); `npx skills` (no commits in the window; the lock idea is `11` §5 and unchanged);
inspect's cancel-path cluster (§6 — nothing to run until a config axis exists); gstack's #4304/#4297 mechanics
(§4 — read for the shape, not to adopt a lander).

## 11. Checked and nothing moved

- **`vercel-labs/skills`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `dsifry/harnesseval`,
  `prime-radiant-inc/superpowers-evals`, `ai-evals-course/evals-skills`, `asmartbear/asb-skills`,
  `prime-radiant-inc/smevals`, `agenthooksprotocol/agent-hooks-protocol`** — the commits API returns **zero commits**
  for all ten in the window (`since=2026-11-11T16:00:00Z`). Our pins are unchanged: `683bc88e`, `1401c8b`, `8ca22db`.
  `AGENTS.md`'s *"source-available only, do not redistribute"* line about the four Office skills is still false after
  the Apache-2.0 relicence recorded on 2026-11-07 — checked, unchanged, and now stale by five days.
- **`multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`** — zero commits in the
  window; the first is still dormant (last commit 2026-04-20).
- **`agentskills.io` specification** — re-read today: `lastModified: 2026-08-04T22:53:14.470Z`, same field rules
  (`description` max 1024, `license` optional, `allowed-tools` experimental). The three violations `07` §9 measured
  stand; two are accepted in `spec-baseline.txt`, and the baseline's third entry — the 605-line body — is not there
  because the spec calls it a recommendation.
- **`tools/protocol-check.ps1`** — unchanged since `4f7bed2` (2026-11-09). It still prints `spec check: N checked,
  E error(s) all accepted, W warning(s)` with no `checks=N of M`, still has no third state on its pass line, and
  still reads `tools/spec-baseline.txt` from the working tree with no comparison to `HEAD`. Items 1, 5 and 6 in the
  shortlist are all this file; re-read, not fixed.
- **`omp`** — **18.18.8**, unchanged from yesterday. `omp read omp://hooks.md` still lists `agent_end` and `turn_end`
  with no return shape, while `tool_call` and `tool_result` carry documented overrides and `session_before_*` /
  `context` / `before_agent_start` carry theirs. `09` §7 and `11` §8 hold: a turn-level gate is inexpressible here,
  so enforcement stays in the driver.
- **`C:/Users/kevin/iimage/scripts/run-plan.ps1`** — line 1037 unchanged: every non-zero exit becomes
  `failure = "session exited N"`, so an interrupt, a halt and a failed suite are one string. Read only; nothing
  written outside this repository.
- **This repository's own surfaces** — `docs/` still holds `DASHBOARD.md`, `GITHUB-PROJECTS.md`,
  `PARALLEL-WORKERS.md`, `UX-EXPECTATIONS.md`; **`docs/EVAL-CELL.md` still does not exist**, so `11` §12's correction
  stands and its target ("create it") is unchanged.
- **Inference** — none run, no benchmark, no gate lowered, no RAM gate consulted (no load attempted). Disk at
  scan time: **65 GB free** of 929 GB on `C:` (yesterday's run hit 0 bytes and truncated `PEOPLE.md`; the lesson
  stands, the condition does not).

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, and it is the day** — #334 (10:52Z) plan-eng-review build read **stopped for supply**: 2 of 51 units gradable inside the frozen sandbox against 16 needed, probe counted 21 outside it; leak gate crashed on a 40k-line change by passing needles as argv (fix `git grep -f`); 28 of 51 base trees kept `CLAUDE.md`/`AGENTS.md` until stripped; $0 model spend, $2.52 host. #333 (08:04Z) devex eval: **0 of 62 keyed** (95% CI 0–5.8%), screen passed 94%, Sol passed 0 of 25 audits, Opus 6 of 25, mining stalled on a secondary rate limit. #329 (2026-11-11T17:41Z) filter baseline kept on the host, malformed log halts, halt's stop recorded as `halt_stop` with exit 2. #332 preregistered the build read (5 arms, 48 units, MDD 0.100–0.105) |
| `garrytan/gstack` | **moved to v1.99.1.0 (published 2026-11-11T19:19Z)** and a v1.99.2.0 release PR (#4310, 09:36Z) — #4304 the lander accepts each gate disposition by id and `gate_dispositions` is always written; #4297 the stable cut no longer counts its own check runs (keyed on job id, fails closed); #4321 bracketed Next.js/SvelteKit paths refused as globs halted an unattended `/ship`; #4318 a tests-only diff planned zero readers |
| `EveryInc/compound-engineering-plugin` | **moved to v3.38.0 (2026-11-11T22:06Z) / v3.38.1 (2026-11-12T04:00Z)** — #2060 `ce-retro` with an admission test, *"proposing nothing is a complete result"* and *"removal comes first"*; #2062 conventions test for unanchored bundled-script calls; #2054 `CE_ELEVATION_EFFORT` with `requested_effort`/`served_effort (unverified)`; #2063 UTF-8 decoding in validator and review-scope scripts |
| `UKGovernmentBEIS/inspect_ai` | **moved, no release** — #6476 `EvalLog.total_samples` written on success, error or cancel (`None` = unknown); #6507 a sample scored on error counted twice toward `fail_on_error`; #6493 API keys no longer written to logs; #6511 no infinite retry on the 10-minute read timeout; #6165/#6500/#6315 also merged |
| `kunchenguid/no-mistakes` | **moved** — #1765 `test.path_instructions`, path-scoped and **trusted-default-branch-only**, injected after the repo runbook |
| `mattpocock/skills` | **moved, wording only** — #1416 (08:42Z) two lines on "job" as a CI vendor's word and an Explore task that reproduces claims and never pushes |
| `cursor/plugins` | **moved, catalogue churn** — Front #1214, NetSuite #1213, Gong OAuth optional #1216 |
| `amd/gaia` | **moved** — v0.26.0-rc19/rc20/rc21 in eight hours, same breaking notes as rc17; no dated artefact for the harness-improvement claim |
| `opensource.googleblog.com` | **new, read** — "Scaling AI agents with open standards" (2026-11-11): Agent Skills specification donated to the Linux Foundation AAIF alongside MCP, co-maintained by Google, Anthropic and OpenAI; July 28, 2026 MCP spec is stateless; progressive disclosure is the stated reason skills exist; "Agent Plugins" and skills-over-MCP named, no artefact |
| `agentskills.io` (+ `skills-ref`) | **re-read, unchanged** — specification page `lastModified: 2026-08-04T22:53:14.470Z`; same 1024-char `description` cap, optional `license`, experimental `allowed-tools`; our three violations from `07` §9 stand |
| `reforge.com` (Reforge / Brian Balfour row) | **read** — "Your Team's AI Is Siloed…" / the Compounding OS (**2026-08-21**): elite 2–3× vs average 20–30% on merged PRs; skill hygiene (discrete owners, one skill per workflow, a skills directory); and "The Eval Rubric Is Your Agent's Behavior Contract" (**2026-09-21**, Hekte/Bauer): Outcome/Trajectory/Governance/Experience, *"engineering owns the harness"*, per-criterion targets, *"don't use an LLM to write your rubric"* |
