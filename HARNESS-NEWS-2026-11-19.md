# HARNESS-NEWS-2026-11-19 — the winning route is a line in front of the turn, and our own transcripts say we never take it

**Scanned 2026-11-19**, window = `2026-11-18T16:15Z` → `2026-11-19T16:15Z` (since `18`'s last push `bd0b6f0`).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh release view` / `gh auth status`, `curl` over six feeds and
`agentskills.io/specification`, the `read` tool, `omp --version`, `find`/`grep`/`python` over
`C:/Users/kevin/.omp/{agent,vendor}`, this repo's `tools/`, and `C:/Users/kevin/iimage` (`scripts/run-plan.ps1`,
`logs/`, `docs/PLAN.json` — read only). Nothing written outside this repository; fetches went to `%TEMP%\hns`.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the engineered chain by
37.9 points), `18` (the described skill-entry route measured 0 of 60).

**Today the skill-entry question was answered twice, in opposite shapes, and both answers point at a line that runs
*before* the turn.** `gstack-evals` published the prose-route results yesterday evening and today: a `UserPromptSubmit`
hook line that **names one skill** loaded it in **58 of 60** Opus 5.5 sessions (`#369`, merged
`2026-11-18T19:51:29Z`), gstack's `CLAUDE.md` routing block loaded it in **20** from the user file (`#369`, same
merge) and **39** from the project file (`#372`, `2026-11-19T02:48:23Z`), paired difference against the hook line
**−31.7 points (95% interval −44.2..−19.2)** past a frozen −15 margin, so *"clearly loses"*. Before anyone reads that
as "prose beats skills", note what **loaded is worth: 45% to 62% followed the procedure** — 36 of 58 by the hook line
(`#374`, `2026-11-19T06:04:30Z`).

**Measured here, zero inference**: our driver's 33 iimage sessions hold **5,967 tool calls and not one of them reads a
`SKILL.md` or a `skill://` handle**, and none of the **114** briefs the driver wrote names a skill at all. So on our
surface the entry route is not *ineffective*; it is **never attempted**. The same census over the whole omp store finds
**111 skill-touching calls in 26 of 229 session files** — and those 26 are overwhelmingly the daily scans themselves,
i.e. the one place a prompt names a `skill://` handle.

**And the day's third theme is that a checker must refuse truncated input rather than judge it.** `gstack` **#4492**
(merged `2026-11-18T17:00:19Z`) documents that *"Bun can report exit status 0 together with ENOBUFS and partial
stdout"*, so a push whose diff passed 64 MiB could get a credential past the pre-push hook — **on main the push carrying
an AWS-format key exits 0 (allowed)**. My own first census today had exactly that defect: I counted tool calls by their
`args`/`input` key while the session store writes **`arguments`**, so the detector reported 0 while reading nothing. The
positive control caught it; without one, this report would have headlined a zero that was an unparsed field.

## 1. `gstack-evals` #369 + #372: a hook line naming the skill loads it 58 of 60; the block that routes by category loads 20 or 39

Results posts `wiki/board/2026-11-18-capy-b1b-prose-route-results/` and `wiki/board/2026-11-18-capy-b1c-project-route-results/`.

| arm (same 60 SWE-rebench tasks, Opus 5.5) | loads | source and date |
|---|---|---|
| described skill, no route (B1) | **0 of 60** | `#366`, `2026-11-18T12:15Z` (read in `18` §1) |
| gstack's `CLAUDE.md` block, user file (B1b) | **20 of 60** | `#369`, `2026-11-18T19:51:29Z` |
| gstack's `CLAUDE.md` block, project file (B1c) | **39 of 60** | `#372`, `2026-11-19T02:48:23Z` |
| prompt-routing hook line naming `/prove-it` (B1b) | **58 of 60** | `#369`, same merge |

- **The decision each eval existed for is answered, and the answers are cuts.** `#369`'s decision table reads *"only the
  hook line loads the skill"* with verdicts **hook line KEEP, hook matcher FIX-METHOD, `CLAUDE.md` routing as a skill
  launcher CUT-CANDIDATE**; `#372` makes the same call on placement: the block is a cut candidate *"wherever it sits"*.
- **As shipped, none of it fires for the skill that was tested.** `#369`: *"As shipped, the hook names prove-it on none
  of these prompts, and with it listed would fire on 22 of 60, so about **35% end to end**."* `#372` adds a check at
  gstack main `3f1b82b`: *"the hook's router still routes only /review, /qa and /verify, so prove-it isn't routable as
  shipped there either."*
- **The block's misses cluster where the definition of a bug is ambiguous**: from `#374`, **0 of 7** `_interface` tasks
  from *both* files against 20 of 53 and 39 of 53 on the rest, while the hook line loaded **5 of 7** of them.
- **Costs, disclosed**: `#369` smoke $0.99 of $40, counted run **$48.67 of $130**, $250 all-in stop; `#372` smoke $0.52
  of $20, **$26.83 of $80**, $150 all-in; every VM destroyed.
- **A detector was rewritten after its counted runs.** `#369`: the load detector *"read model text only from blocks
  marked type 'text', and the SDK log's text blocks have no type field"*; it now reads every text block, two tests fail
  without the fix, and **the rows were rebuilt after the run** (disclosed; loads, followed and the reading unchanged).

## 2. `#374`: why Opus skips installed skills — and the confound `#377` then published

`wiki/research/2026-11-19-capy-why-opus-skips-skills.md` (merged `2026-11-19T06:04:30Z`; **status set to `superseded`
by `#377` the same hour**). It makes no paid calls: stub captures of real Claude Code **2.1.312**, the changelog, and
the 2.1.312/2.1.328 binaries, joined with B1/B1b/B1c.

- **The skill is seen and skipped.** *"Opus sees every listed skill. A pushy description got 0 of 60 loads; Sol got 60
  of 60 on the same rig."* Keyless captures show the skill listed with its full description, and *"Sol's 60 of 60 shows
  the route works"* — so the null is Opus's behaviour, not a broken rig.
- **Loads happen once, at the first call, or never.** *"Across B1b and B1c, every load came at the first tool call,
  except one at the second. No session loaded a skill later, after finding the task hard."* The post's mechanism —
  a necessity judgement at the first call — is labelled a hypothesis, with Anthropic's `skill-creator` as outside
  support: Claude *"only consults skills for tasks it can't easily handle on its own"*.
- **The block carries its own way out, and that is the reading.** The block says *"answer directly for quick questions
  or small scoped edits"* then lists 14 category lines such as `- Bugs/errors → invoke /prove-it`. The post's
  hypothesis: a bug fix with a clear repro looks like a small scoped edit. **No test has removed the clause** — and
  `gstack-evals` **#376** (merged `2026-11-19T09:24:55Z`) now preregisters exactly that arm (`project-md-noescape`)
  plus a held-out draw whose seed hash was pushed before the draw.
- **Four suspected causes are ruled out on that rig**: the listing budget (B1/B1b/B1c listed 332–923 characters),
  the *"may or may not be relevant"* disclaimer (gone from every block by 2.1.300), a tool-search filter hiding the
  Skill tool, and headless mode blocking skills.
- **The listing budget, as mechanics we can reuse** (all from the binaries/changelog, all dated by version): budget =
  context window × 4 chars/token × `skillListingBudgetFraction` (default **0.01**), each entry capped at **1,536**
  characters; at a 1M window that is **40,000** characters and a real gstack install lists **64 entries in 9,972
  characters, none cut**; at a 200k window it is **8,000**, and **28 of 64** entries fall back to a bare name (6,082
  used). Two things put a session at 200k: an unknown model id, and `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` — *"So the
  smaller listing isn't a Sol problem. It reaches any session at 200,000 tokens, Opus included."*
- **A measurement confound stated in the post, not smoothed**: *"Claude Code sends `output_config.effort` 'medium' for
  Opus 5.5 … and 'high' for a model id it doesn't know. So B1 compared Opus at medium effort with Sol at high."*
  Whether effort changes skill consultation is untested.
- **Then `#377` (merged `2026-11-19T07:04:29Z`) set four posts to `superseded` and published what they actually
  compared**: *"B1's description arm held a different skill (`test-driven-development`) from the hook and CLAUDE.md
  routes (`prove-it`), the tasks aren't all bug reports, and B1's Sol ran inside Claude Code."* Description length moves
  from 590 to **563** characters; no count, interval or verdict changes. **`bun run wiki:check` now reads 245 posts.**
  - **What survives**: the same-skill contrasts are hook line vs block (58 / 20 / 39, all `prove-it`) and the described
    arm's own within-arm contrast (Opus 0 / Sol 60 / particle-1 1, same skill, same rig).
  - **What does not**: `18` §1's headline framed *described 0 of 60* against *shaped 46 of 60* as a delivery-route
    contrast. Those two arms held **different skills**, so the 46-versus-0 gap is confounded by skill identity. Our
    shortlist item stays the same — name the skill — but the interval it rests on is `#372`'s −31.7, not B1's spread.

## 3. Measured here: our briefs name no skill, and no driver session has ever opened one

Instrument: parse each omp session file's `toolCall` parts and ask whether any call's `arguments` names a `SKILL.md` or
a `skill://` handle. Corpus: `C:/Users/kevin/.omp/agent/sessions/<project>/*.jsonl` — **112 project directories, 229
JSONL session files**.

| surface | number |
|---|---|
| `-iimage` driver sessions | **33** |
| tool calls in them | **5,967** (`bash` 4,036, `read` 897, `edit` 686, `write` 90, `eval` 84, `wait` 70) |
| sessions whose calls touch a `SKILL.md` or `skill://` | **0** |
| briefs in `iimage/logs` (`brief-*.md`) | **114** |
| briefs naming `skill://`, `SKILL.md` or any `skill:` handle | **0** |
| **positive control**: same predicate over the whole store | **111 calls in 26 of 229 sessions** (mostly `-harness-lab` daily scans) |

- **The control is what makes the zero readable.** The 26 positive sessions are the scans — the only prompts in this
  whole box that name a `skill://` handle (`AGENTS.md` names exactly 2). So the corpus can show a load when one happens,
  and the driver's 33 sessions show none.
- **This corrects `18` §1's instrument claim.** `18` said the driver *"already writes a per-task transcript that
  `scripts/doc-counts.ps1` reads"*. Measured: `iimage/logs` holds **114 `plan-<stamp>-<task>.log`** files plus
  `plan-dispatch.log`, and a per-run log is 3 driver lines (budget, wall, tree-settled) followed by the agent's **final
  message text** — no tool calls. A skill census over `logs/` would read 0 by construction. The record lives in the
  session store, and that is where the census above ran.
- **And `iimage`'s ledger cannot answer the deadline question either yet**: `docs/PLAN.json` holds **110 tasks, all
  `done`, 27 with a `minutes` value, `minutes_source` `measured` on 16 and absent on 94** (`18` §3's `jq` assumed the
  field was there for timed-out work; there is no timed-out row at all, so the question is a forward-looking one).
- **Applies here:** the route that measured 58 of 60 is *a line naming the skill before the turn*, and `omp` has that
  exact surface: `omp://hooks.md` (read today) gives `before_agent_start` a return of
  `{ message?: { customType; content; display; details; attribution } }`, plus `context` returning replacement
  `messages` and `tool_call`/`tool_result` returning `additionalContext`. Hook factories are discovered at
  `<agentDir>/hooks/pre|post/*.ts` (`~/.omp/agent/hooks/pre/`), project `/.omp/hooks/pre|post/`.
  This does not reopen standing question 1 — the *turn-end* gate is still absent (`turn_end` has no return shape) — but
  it does narrow it: **entry routes are expressible in code here; only turn gates are not.**
- **Which file changes:** a new `~/.omp/agent/hooks/pre/skill-route.ts` (one line naming one skill, or nothing), and
  `C:/Users/kevin/iimage/scripts/run-plan.ps1`'s brief assembly for the typed half. **Instrument:** §3's census, re-run —
  zero inference, ~2 minutes. **Cost:** ~1 h to write the hook; the risk is a line on every prompt (the tax `18` §6
  measured elsewhere at ~30% of a tool result), so the hook must fire only on a match.

## 4. `gstack` turned the result into defaults the same night — and then fixed the matcher that made the route unreachable

Release **v1.101.0.0** published `2026-11-18T17:33:41Z`; 32 commits in the window.

- **#4503 (merged `2026-11-18T23:36:59Z`)** makes **four hooks on by default** — prompt routing, skill contracts
  (Stop), destructive-command check (PreToolUse), start hook for new registrations — each with a named off switch
  (`gstack-config set skill_routing off`), and an upgrade path that *"registers each hook the person never turned
  off, prints one line per hook with its off switch"*. Its stated reason is `#369`: *"on Opus 5.5, unattended, a hook
  line naming a skill got it loaded in 58 of 60 sessions, and a skill relying on its description in 0 of 60."*
  **An ask that no one can answer becomes a warning**: in `claude -p` and headless sessions the destructive hook
  *"prints the reason as a warning and allows the command"*, because an ask would wait forever.
- **#4506 (merged `2026-11-19T04:26:52Z`)** routes **skills you install yourself**: any skill whose `SKILL.md` lists
  `triggers:` is scored, at most two skills named per line, with a character allow-list on trigger text so it cannot
  leave its quotes. Counts on the same 60 bug reports: *"a bug-fix skill you install was never named (0 of 60 real bug
  reports); now it's named on 40 of 60, and /qa takes none of them instead of 3."*
- **The matcher replay is the number to keep** (`#4503`): prompts over **8,000** characters used to be skipped; now
  they are scored on the first 4,000 and last 1,000. Result: prove-it routable **22 → 40 of 60**, `_interface` tasks
  **0 → 1 of 7**, and a new 60-prompt fixture of features/questions/docs/refactors/ops/data still routes **0 of 60** —
  i.e. the widening did not start routing non-bugs. **But gstack's own routed list fell 17 → 14** (`/verify` 12→11,
  `/qa` 5→3), because *"gstack's own routed list still has no bug-fix skill"*.
- **#4522 (merged `2026-11-19T12:44:07Z`)** brings the Stop-hook checklist to Codex by reading Codex's own rollout
  logs: skill loads, shell commands and subagent starts, *"a subagent start counts only when Codex reports an agent
  id, so a failed spawn is not a second-model pass"*; 24 tests over six trimmed real Codex 0.170 logs, one live run
  blocked on the missing second-model pass then passed. **Ten open notes ship with it, and several fail open** — a
  `cat A || cat B` where the first read fails loads nothing; `sed -n '1,200p;201q'` is not seen as a read; *"Windows
  setup copies `hosts/codex/hooks` but not `hosts/claude/hooks`, so Codex hooks fail open there."*
- **#4492 (merged `2026-11-18T17:00:19Z`) — the truncated-input rule**: *"Bun can report exit status 0 together with
  ENOBUFS and partial stdout"*; 131 product files now import a `spawnSync` that turns that into `status: null` with
  `SPAWN_OUTPUT_INCOMPLETE`, so *"every `status === 0` check there now fails closed with no call-site change"*. The
  failing-first test: a stub `git` prints ~90 MB and ignores SIGTERM — **on main the push carrying an AWS-format key
  exits 0; on the branch it exits 1**. Its own open note: ~60 product files still import `node:child_process` raw,
  with no import ratchet.
- Also in the window: **#4527** (15:17:30Z) *"the review collector stops reading reviewers' scope lists as findings"*
  and a pre-commit `/verify` that failed on a timeout; **#4530** four flaky tests and a slow Ubuntu mirror;
  **#4384**-class refusals unchanged.

## 5. `amd/gaia`: on a local model the skill suggestion fires on 3 of 56, and the fix is to name the skill

**73 commits, release v0.27.0 (#8494, `2026-11-19T10:28:58Z`); the releases API's newest is `v0.27.0-rc1`
(`2026-11-19T12:05:50Z`)** — the stamp-before-page pattern again.

- **#5442 (merged `2026-11-19T08:30:06Z`)** is the same finding as gstack's, on the models this box actually runs:
  *"Local models mostly ignore the per-turn skill suggestion (#5423): over 56 tasks Qwen3.6-35B-A3B was offered a
  fitting skill on nearly every one and called `load_skill` on 3."* The response is three moves: **the suggestion line
  now names the skill to load**; `GAIA_SKILL_AUTOLOAD=1` loads one that clearly matches *before* the turn; and
  everything is gated because the calibration is stale.
  - **Auto-load ships off, with its negatives in the labelled set**: *"Its 0.55 floor and 0.03 lead come from an older
    71-request measurement, and questions *about* a skill's topic … score above it. Those are now negatives."*
    Constraints: trusted skills only, body within 18% of the context window, at most two per turn, one embedder only.
  - **The instrument is a calibration command that fails closed**:
    `GAIA_SKILL_SUGGEST_CALIBRATE=1 LEMONADE_BASE_URL=<server>/api/v1 pytest tests/unit/test_skill_suggester.py -k
    autoload_calibration` *"prints a floor-by-lead table and fails if the defaults load on a negative."*
- **#8294 (merged `2026-11-19T01:55:24Z`)** measures what MCP servers cost an agent, and finds a retrieval hole:
  *"on a local model the loader already keeps MCP tools off the first turn, but it only finds one later by switching
  the session to every tool (72% recall, every hit through that switch)"*, with `--min-mcp-recall` /
  `--max-mcp-jump-rate` exiting 1 and a loader that does not select *"raises instead of counting as 100% recall"*.
- **#8385** *"use the whole time budget under `gaia -p --time-limit`"* and **#8452** *"don't ask for a test run after
  the time limit"* continue `18` §3's arc; **#8451** *"a `gaia -p` run tells the agent nobody can answer questions"*
  is the unattended-integrity rule.
- Also: **#4abb67d** refuses to report a document attached when nothing was written; **#8450** `run_python` says when
  long output was cut; **#8335** keeps a failed turn marked failed in history.

## 6. `inspect_ai` 0.3.291: a warning for discarded reasoning, and two recovery-path holes

**9 commits, no release** (newest 0.3.291, `2026-11-17T22:04:08Z`).

- **#6638 (`2026-11-18T20:51:41Z`)** warns when GPT-6.2 discards replayed reasoning, *"such as after edit compaction"*
  — the replayed-context rule as a warning rather than a silent re-bill.
- **#6627 (`18:23:53Z`)** a **malformed hash** in a shared-buffer manifest *"can no longer make log recovery open a
  file outside the buffer"*, and **#6626** confines temporary attachment files during crashed-log recovery. Recovery
  paths are where a gate stops existing; these two are the same shape as `14` §1's crash-recovery finding.
- **#6643 (`2026-11-19T14:15:21Z`)** *"tasks added with `enqueue_task()` in eval-set selection workers run the real
  task, not an empty placeholder"* — the placeholder had `15`/`18`'s signature: it *counts* as work.
- **#6642** lets a `Task` set its own `max_samples`; **#6656** documents that tool approval does not review
  provider-run web search or code execution.

## 7. `agent-skills` 0.6.17 ships the regrade instrument; `mattpocock` adds the frontmatter parse check

- **Release 0.6.17 (`2026-11-18T20:06:40Z`)**, our vendored pack's upstream, 7 commits.
  **#667 (merged `20:05:19Z`)** — *"Changing a rubric currently requires another executor run, which changes the
  evidence being judged and repeats its cost"* — adds opt-in `--record` and `--regrade <record> --rubric <case.json>`
  so a new expectation is graded **against the original transcript**. Records keep the transcript, skill text, original
  eval, model/version metadata and an integrity digest, and *"a replay validates the evidence and unchanged task before
  invoking only the existing grader"*; replays are labelled historical and never overwrite latest-run results.
  Records say **reference files were not staged**. 232 Node tests, six added cases on empty/ASCII-whitespace/
  Unicode-whitespace evidence, and *"removing the diagnostic callback makes all six fail"*.
  **#795 (merged `20:05:06Z`)** adds one line to `code-review-and-quality` Step 5: *"before running tests or probes,
  confirm the checkout is clean and on the reviewed ref, and name that ref in the review"*, because *"a working copy
  can hold uncommitted edits from another session, so evidence from it may describe code that is not in the change."*
  Also #797 (capability map + module specs under `spec/`), #798 (Gemini subagent example made loadable), #799, #261.
- **`mattpocock/skills` — 4 commits, release still v1.3.2.** `37209058e` (`2026-11-19T13:34:09Z`) *"ci: check every
  `SKILL.md`'s frontmatter parses with the installer's YAML parser"*, preceded by `9201b96d` *"quote description so
  strict YAML parsers accept it"*. **That is README rule 7's lesson as a CI job**: the check runs the parser that will
  actually consume the file, not a lenient one.

## 8. `no-mistakes` #1791: gold labels get provenance and an adjudication path

**3 commits, release still v1.111.0 (`2026-11-05T14:34:33Z`).**

**#1791 (merged `2026-11-19T05:47:48Z`)** — *"shipped-unfixed findings become inferred false-positive gold, provenance
is not clear in reports, and there is no command to adjudicate, correct, or exclude disputed gold labels."* Now:
`eval labels` and `eval adjudicate` inspect provenance, confirm/correct/exclude **with a reason while retaining captured
evidence**; reports distinguish **inferred · recorded-human · adjudicated** gold; default scoring is preserved and only
explicitly adjudicated cases are rescored against active labels; adjudications survive capture, relabelling and miss
ingestion. Four live scenarios against synthetic data, with the CLI transcript kept as evidence.
Also **#1803** adds `review.prepare` (prepare dependencies before the first fix turn) and **#1727** allows disabling
login-shell PATH augmentation.

## 9. People: two rows read — Orosz (what a software factory is worth) and Torres (a process shipped as a plugin)

### Gergely Orosz row — "what are teams actually paying for, in harness terms?"

**Moved: "Software factories and code reviews with Harjot Gill" (`newsletter.pragmaticengineer.com`, episode posted
`2026-11-18T18:08:52Z`; free transcript and takeaways read).** CodeRabbit's CEO ships **over 5,000 pull requests in a
month**, with **~$250–275k/month** of AI spend across **40 engineers**, and *"estimates that a PR costs him around
$150"* — against the range Orosz hears elsewhere, *"$200–$2,000 per month, per dev"*.

- **The answer to the row's question is a verification ladder, not a spend number.** Gill's claim is that *"agents need
  to be 'hill climbing'; they need to have ways to verify their own work"*, and he names five layers: formal models
  (TLA+, which *"found race conditions that the code review overlooked"*, and Lean now), **local deterministic
  simulations** (*"a simulation harness to fuzz different interleavings"*), emulated real APIs, agents spinning up dev
  environments, and **staged rollouts with an agent watching** logs and performance before widening.
  Note the same week's independent source: Fowler's outlet published "Deterministic Simulation Testing" (`17` § people,
  **17 November 2026**) with the same argument and *"relying on developer discipline or code reviews to enforce these
  rules does not scale"*.
- **Two governance patterns with no equivalent here.** A **"review exempt list"**: devs may push releases without
  human review, and *"when an outage happens, the team traces the PR that broke prod, and the dev who pushed it gets a
  'strike'"* — enough strikes and review comes back. And review moves **up a level**: engineers review **releases**
  (*"multiple PRs"*), not individual PRs.
- **One negative result**: fine-tuning stopped being worth it, because frontier models move faster than a maintained
  fine-tune. Also stated: 5,000 PRs is largely *janitorial* work (CI, flaky tests, caching) and an agent-written
  write-ahead log *"ran for six weeks"* before going to production.
- **Applies here:** our ledger counts a task `done` and records minutes; it has **no** revocable-trust object and no
  traceability from an incident back to the run that caused it. Our driver already has the raw material — task id,
  branch, merge commit — but no incident link. **Instrument:** a query over `PLAN.json` + `git log` for tasks that
  were later reverted or re-fixed; cost is a `git log --grep` sweep, zero inference, and it says whether the ledger
  can name the run that a regression came from.

### Teresa Torres row — "how does she test assumptions cheaply?"

**Moved, and the row's premise is not what moved: "My Personal Annual Review Process (Now a Claude Code Plugin)" and
"Grab My Personal Annual Review Claude Code Plugin" (`producttalk.org`, both `2026-11-18`, 14:00–14:05 GMT).** She ran
her annual review *with* Claude and then *"packaged it up into a Claude Code plugin"*: four exercises (reflect, 100
wishes, set goals, refine into outcome + process goals), and the observed gain is the one a harness can claim — *"it
highlighted that across several of my categories, I had fun building software"*, and *"Claude helped me turn outcome
goals into concrete process goals"*.
**Answer to the row's question: this post does not test an assumption cheaply — it ships a process.** The transferable
detail is small and precise: when a goal needed tracking, *"it also suggested that I use my existing fitness-check-in
**skill**"* — a workflow reaching for a skill it already had, which is the skill-*selection* problem `#369`/`#5442`
measured from the other side. Recorded as a finding with limits: a PM voice distributing a workflow artefact, no
measurement, no control.

## 10. Ranked shortlist (7)

Ranked by (value to our harness now) ÷ (cost), with the evidence that justifies each.

1. **Give the entry route a code carrier: a `before_agent_start` line that names one skill, or nothing.** The measured
   winner is a line before the turn (58 of 60, `#369`); the described route is 0 of 60; the block is 20 or 39 and
   −31.7 behind (`#372`); the local-model version is 3 of 56 (`gaia` #5442). `omp://hooks.md` (read today) lets a hook
   return a message from `before_agent_start`, and factories load from `~/.omp/agent/hooks/pre/*.ts`. **Files:** a new
   `~/.omp/agent/hooks/pre/skill-route.ts`; `iimage/scripts/run-plan.ps1`'s brief assembly for the typed half.
   **Cost:** ~1 h to write, plus a decision about the per-prompt tax. **Instrument:** §3's census, ~2 min.
2. **A brief that names no skill is not a brief that routes to one — measured, 0 of 114.** Tie this to item 1: the
   census says our sessions never attempted a load, so no amount of skill quality reaches them. **Files:**
   `iimage/scripts/run-plan.ps1`. **Cost:** ~30 min; the census re-run is the check. Zero inference.
3. **Every gate must refuse input it did not fully read.** `#4492` measured a Bun process exiting **0 with ENOBUFS and
   partial stdout** and a credential passing a pre-push hook; the fix is `status: null` + a named code, so
   `status === 0` stops meaning "read it all". Today's own census had the same defect (`arguments` vs `args`) and read
   a false zero until the control caught it. **Files:** `tools/check-skills-spec.py` (bound input size, and report
   `unparsed` distinctly from `0 findings`), `tools/protocol-check.ps1` (an arm that fails when the checker's output
   cannot be parsed). **Cost:** ~1 h + one fixture whose *parsed* answer is wrong. **Instrument:**
   `tools/protocol-check.ps1`, which already runs a known-bad fixture.
4. **Record runs so a rubric change is a regrade, not a re-run** (`agent-skills` #667, `2026-11-18T20:05:19Z`). We
   cannot re-grade a single past report claim today: nothing but the prose is kept. **Files:** `tools/` (a record
   format: claim, command, output digest, run id) and `run-plan.ps1` (keep the session JSONL per task beside the log).
   **Cost:** ~2 h; the payoff is every future "measured here" being testable without spend.
5. **The gate must fail on absence, and every baseline entry must carry its own re-measure command.** Carried from
   `15` §1, `18` §10 item 1 — unchanged: `tools/protocol-check.ps1` `Pass`-on-absence at **:27, :40, :96**, baselined
   since `4f7bed2`, 2 entries in `tools/spec-baseline.txt`, and still no `tools/fixtures/no-instruments/`. **Cost:**
   ~30 min. **Instrument:** the empty-repo copy `15` already ran.
6. **Tell the session its remaining budget, and clamp nested deadlines** (carried from `18` §10 item 3; `gaia` #8424
   and now #8385/#8452). Unchanged file: `iimage/scripts/run-plan.ps1` (25-minute slot, `TIMEOUT:` at `:1020`,
   `"session exited N"` at `:1026`, the *"five smalls died at exactly 15 minutes"* comment at `:446–448`).
   **Cost:** ~45 min. **Instrument:** the ledger, but read item 3's warning — `PLAN.json` has minutes on **27 of 110**
   tasks, so the test is prospective.
7. **Pin the draw, not the clock, when anything is sampled.** `gstack-evals` **#368** (`2026-11-18T20:07:55Z`) stopped
   its office-hours eval at **19 of 110** sealed briefs placed, and *"restarts at different concurrency cost $155.42 of
   the $233.59 authoring spent, because draw order depended on concurrency"*. Our driver claims tasks concurrently and
   `PLAN.json` order is claim-time order — if we ever preregister a sample, the seed has to fix the draw, not the
   arrival order. **Files:** `run-plan.ps1` (any sampling path) — nothing to change today, only a rule to write down.
   **Cost:** ~15 min to state; the failure costs a rerun.

Not on the list, with the reason: **`#376`/`#378` are preregistrations** (`#376` caps sum to $325 under a $340
all-in stop; its keyless check already found the hook names prove-it on 40 of 60 run prompts and 49 of 60 held-out
ones — *"a below-bar result is the likely one, the plan says so before data"*). **#368's rerun** costs ~$2,010 central.
**`#374`'s escape-clause hypothesis** is untested and its post is `superseded`; the arm that tests it is `#376`'s.
**Willison's external sandboxes** remain a policy decision for Kevin (`18` §9).

## 11. Checked and nothing moved

| source | what was checked |
|---|---|
| `EveryInc/compound-engineering-plugin` | **0 commits** in the window; release still **v3.38.2** (`2026-11-18T07:55:47Z`) |
| `vercel-labs/skills` | 0 commits; release still **v1.9.0** (`2026-11-16T10:28:13Z`) |
| `anthropics/skills` | 0 commits; pin `683bc88e` unchanged; no licence change |
| `obra/superpowers` | 0 commits; pin `8ca22db` unchanged; still unregistered |
| `ai-evals-course/evals-skills`, `asmartbear/asb-skills` | 0 commits |
| `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals` | 0 commits (reference only) |
| `dsifry/harnesseval` | 0 commits (none after 2026-10-27) |
| `multica-ai/andrej-karpathy-skills` | 0 commits; dormant since 2026-04-20 |
| `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent` | 0 commits |
| `cursor/plugins` | **1 commit** — pstack routes its Gemini seat to Gemini 4 Neon (`#1283`, `2026-11-19T06:26:56Z`). Plugin model unchanged; standing question 1 unchanged |
| `agenthooksprotocol/agent-hooks-protocol` | **6 commits, all OAuth client registration** — MCP-client parity, `invalid_client` backoff, localhost redirects rejected before client selection (`#48`, `2026-11-19T10:33:53Z`). **No turn or tool boundary touched**; `turn.finish.before` still observation-only (read from commit titles) |
| `agentskills.io` + `skills-ref` | **re-read, unchanged** — `lastModified: 2026-08-04T22:53:14.470Z`; `description` *"Max 1024 characters"*, *"under 500 lines"*. Our three measured violations stand; two accepted in the baseline |
| `martinfowler.com` (Böckeler row) | newest entry still **"Data Contracts"** (18 November 2026), read in `18` §9; feed `updated` `2026-11-18T09:02Z`. No new item |
| `lucumr.pocoo.org` (Ronacher row) | newest post still **"AI and Irontown"** (2026-11-09); the feed's `updated` moved again to `2026-11-19T06:09Z` — a rebuild, not an entry |
| `simonwillison.net` (Willison row) | **no new instrument** — `llm-gemini 0.38` (`2026-11-18T23:59:20Z`), `datasette-arrows 0.1a0` (`17:09:59Z`), *Quoting Daniel Stenberg* |
| `thorstenball.com` / `ampcode.com` | Thorsten Ball's feed stops at **2026-09-19**; `ampcode.com/news` served CSS, no dated item read. No finding |
| `itamargilad.com` (Gilad row) | newest post still **2026-10-01** (*"5 Ways You're Misusing ICE Scoring"*). No movement |
| `svpg.com` (Cagan row) | newest still **"AI and the Future of the Product Role"** (2026-11-06), read in `09` |
| `latent.space` (swyx row) | newest items are AINews (**Gemini 4 Neon**, `2026-11-19T07:07Z`; **GPT-6.2 Astra**, `2026-11-18T10:19Z`) — model news, no harness claim; the paywalled Cloudflare piece was recorded in `17` §12 |
| `tidyfirst` (Beck row) | feed parsed but titles empty; no date-bearing entry read this scan — recorded as unread, not as "nothing moved" |
| `reforge.com`, `lennysnewsletter.com`, `shreyasdoshi.com`, `asmartbear.com`, `newsletter.pragmaticengineer.com` (other than §9) | not re-read this scan; the two-person budget went to Orosz and Torres, and `18` §11's unread Orosz posts of 2026-11-16/17 remain unread |

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, 26 commits — the answer.** `#369` (`2026-11-18T19:51:29Z`) prose routes: hook line **58/60**, `CLAUDE.md` block **20/60**, described **0/60**; as shipped the hook names prove-it on **none** of these and would fire on 22 of 60 (*"about 35% end to end"*); verdicts KEEP / FIX-METHOD / CUT-CANDIDATE; $48.67 of $130, smoke $0.99 of $40. `#372` (`2026-11-19T02:48:23Z`) project file **39/60**, paired **−31.7 (−44.2..−19.2)** past a −15 margin, *"clearly loses"*, block a cut candidate wherever it sits; $26.83 of $80. `#374` (`06:04:30Z`) the mechanism post: follow-through **9/20, 23/39, 36/58 (45–62%)**; `_interface` tasks **0/7** from both files vs 5/7 by the hook; listing budget formula and 1536-char cap; 1M window → 40,000 chars, 64 entries in 9,972; 200k → 8,000 chars, **28 of 64 bare names**; effort **medium** for Opus 5.5 vs **high** for an unknown id. `#377` (`07:04:29Z`) correction: B1's description arm held **`test-driven-development`** while the hook and block arms held **`prove-it`**, tasks are *"60 SWE-rebench tasks drawn as bug fixes"*, B1's Sol ran inside Claude Code; four posts `superseded`; 245 posts pass `wiki:check`. `#376` (`09:24:55Z`) preregisters B1d (default hooks, no block) with a sealed held-out draw and a below-bar prior. `#368` (`2026-11-18T20:07:55Z`) office-hours rewrite **INCOMPLETE**: 19 of 110 briefs placed, **7 of 82** passing every screen, 47 dropped by the give-away rule, **$155.42 of $233.59 authoring lost to restarts whose draw order depended on concurrency**, rerun ~$2,010 |
| `garrytan/gstack` | **moved, 32 commits; v1.101.0.0 published `2026-11-18T17:33:41Z`.** `#4503` (23:36:59Z) four hooks on by default with per-hook off switches and an upgrade notice; headless `ask` → warn; matcher replay prove-it **22 → 40 of 60**, `_interface` 0→1/7, plain-prompt fixture still **0 of 60**, gstack's own skills **17 → 14**. `#4506` (2026-11-19T04:26:52Z) installed-skill routing via `triggers:`, at most two names, charset allow-list, **0 → 40 of 60**, `/qa` 3 → 0. `#4522` (12:44:07Z) Codex Stop-hook checklist from rollout logs, 24 tests over six real Codex 0.170 logs, **10 disclosed fail-open notes** incl. `cat A \|\| cat B` and Windows copying `hosts/codex/hooks` only. `#4492` (2026-11-18T17:00:19Z) **status 0 with ENOBUFS and partial stdout** → `SPAWN_OUTPUT_INCOMPLETE`, 131 files, credential passed on main and blocked on the branch. Also #4527 (scope lists read as findings), #4530, #4528 |
| `UKGovernmentBEIS/inspect_ai` | **moved, 9 commits, no release** (0.3.291). `#6638` warns when GPT-6.2 discards replayed reasoning after edit compaction; `#6627` a malformed shared-buffer manifest hash could open a file outside the buffer during log recovery, `#6626` temp attachment confinement; `#6643` `enqueue_task()` in selection workers ran an **empty placeholder**; `#6642` per-Task `max_samples`; `#6656` tool approval does not review provider-run web search/code execution |
| `amd/gaia` | **moved, 73 commits; v0.27.0 (#8494, `2026-11-19T10:28:58Z`), API newest `v0.27.0-rc1` (12:05:50Z).** `#5442` (08:30:06Z) **Qwen3.6-35B-A3B called `load_skill` on 3 of 56** tasks where a fitting skill was offered; suggestion now names the skill; `GAIA_SKILL_AUTOLOAD=1` off by default with floor 0.55 / lead 0.03 from an older 71-request measurement and topical questions as negatives; calibration command fails on a negative. `#8294` (01:55:24Z) MCP tool cost: **72% recall, every hit through the switch to every tool**. `#8385`/`#8452`/`#8451` the time-limit and unattended-integrity arc |
| `addyosmani/agent-skills` | **moved, release 0.6.17 (`2026-11-18T20:06:40Z`), 7 commits.** `#667` `--record` / `--regrade` so a rubric change is graded against the **original transcript**, with an integrity digest and historical labelling; `#795` review Step 5 must **confirm the checkout is clean and on the reviewed ref**, because *"a working copy can hold uncommitted edits from another session"*; #797 `spec/`, #798, #799, #261 |
| `mattpocock/skills` | **moved, 4 commits, release still v1.3.2.** `37209058e` (`2026-11-19T13:34:09Z`) CI parses every `SKILL.md` frontmatter **with the installer's YAML parser**, after `9201b96d` quoted a description that strict parsers rejected |
| `kunchenguid/no-mistakes` | **moved, 3 commits, release still v1.111.0.** `#1791` (2026-11-19T05:47:48Z) gold-label **provenance and adjudication** (`eval labels` / `eval adjudicate`, inferred vs recorded-human vs adjudicated, default scoring preserved); `#1803` `review.prepare`; `#1727` login-shell PATH opt-out |
| `cursor/plugins` | **moved, 1 commit** — pstack #1283 Gemini 4 Neon |
| `agenthooksprotocol/agent-hooks-protocol` | **moved, 6 commits, all OAuth registration**; no turn boundary touched |
| `newsletter.pragmaticengineer.com` (Orosz row) | **read, moved — §9.** "Software factories and code reviews with Harjot Gill" (`2026-11-18T18:08:52Z`): 5,000+ PRs/month, **$250–275k/month**, 40 engineers, **~$150/PR**, five verification layers, review-exempt list + strikes, review of releases not PRs, fine-tuning abandoned |
| `producttalk.org` (Torres row) | **read, moved — §9.** "My Personal Annual Review Process (Now a Claude Code Plugin)" (`2026-11-18`): a workflow shipped as a plugin; the row's question is not answered, and the transferable detail is the model suggesting an existing skill to track a goal |
| `agentskills.io`, `lucumr.pocoo.org`, `simonwillison.net`, `martinfowler.com`, `thorstenball.com`/`ampcode.com`, `itamargilad.com`, `svpg.com`, `latent.space`, `tidyfirst` | **checked, no movement** — see §11 |
| `EveryInc/compound-engineering-plugin`, `vercel-labs/skills`, `anthropics/skills`, `obra/superpowers`, `ai-evals-course/evals-skills`, `asmartbear/asb-skills`, `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals`, `dsifry/harnesseval`, `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent` | **checked, zero commits** in the window. Releases unchanged: CE v3.38.2, `vercel-labs/skills` v1.9.0, `no-mistakes` v1.111.0 |

## 13. What this scan did not do

No clones, no installs, no builds, no third-party code run, no inference, no benchmark. `gstack-evals`' paid results
were read from merged PR bodies and the committed research post, never re-run. `gh` was used read-only. Nothing was
written outside `C:\Users\kevin\harness-lab`; `%TEMP%\hns` held fetched HTML/markdown and the research post for
reading only. `C:/Users/kevin/iimage` was read (`logs/`, `docs/PLAN.json`, `scripts/run-plan.ps1`) and not touched; the
omp session store was opened read-only (`mode=ro`). `AGENTS.md`, `run-plan.ps1` and the vendor tree were read, not
touched. **The one instrument run was new** (§3's census) and it was validated with a positive control in the same
run — after its first version read a false zero, which is recorded in §3 rather than quietly fixed.
