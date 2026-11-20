# HARNESS-NEWS-2026-11-09 — a 45-run audit of one skill, seven checks that misread correct work, and our own gate telling us to delete a correct baseline

**Scanned 2026-11-09.** Reading only: no clones, installs, builds, no third-party code run, no inference.
Local commands run today: `tools/protocol-check.ps1` (six times, four arms), `tools/check-skills-spec.py` (twice
directly, one of them over a throwaway tree in `%TEMP%`), `omp --version`, `omp read omp://hooks.md` and
`omp://marketplace.md`, `git rev-parse` over the three vendored packs, and `curl` over GitHub's REST API and
`raw.githubusercontent.com`. Nothing was written outside this repository; `%TEMP%` fixtures were throwaway.

Previous: `06` (seed), `06b` (our pin's upstream), `06c` (Torres), `06d` (harnesseval), `07` (README-vs-report
correction), `08` (our protocol gate could not fail). Today's largest item is again somebody else's, but the smallest
one is ours: **the gate repaired yesterday tells the operator to delete baseline entries that are still exactly right**,
and it does that in the arm we use to prove the gate can fail.

## 1. `EveryInc/compound-engineering-plugin` #2039 (merged 2026-11-09T03:31Z): 45 real runs of one skill, zero wrong answers, every failure at an edge

This is the clearest worked example in this queue of measuring a **skill's behaviour on its own production runs** —
gstack's evals and CE #2034 (§2) read real sessions too, but this one counts failures per mode over a named sample, and
it is the most transferable method here. PR title: *"fix(ce-debug): stop the edge failures a 45-run usage
audit found"*. Verbatim:

> *"An audit of 45 real `ce-debug` runs (29 Claude Code sessions, 16 Codex runs, across several repos) found no wrong
> root causes. The failures were all at the edges: missing handoffs, truncated reads, weak verification, and silent
> stops."*

Five findings, four of them with a count, which is what makes them usable:

- **A missing structured return passed silently in 5 of 45.** *"In five audited runs, `ce-debug` committed or pushed a
  fix and emitted no structured return, and the caller in the same session kept going."* The fix is at the caller: `lfg`
  *"now treats that as a malformed return and stops"*. A missing return is the ledger-level defect `run-plan.ps1` already
  fails on (`silence is failure`, header rule 4); CE had the same defect at the *skill-call* level and no equivalent rule.
- **A truncated read dropped a whole phase in 5 sessions.** *"Codex dropped the middle of batched skill-file reads in
  five sessions; in one, all of Phase 4 routing went missing."* The remedy is a read rule carried in the skill text and
  *"the authoring standard records it for every skill"*. This is `08` §8's truncation-window claim (Ronacher) arriving as
  a measured defect in somebody's harness rather than as a principle.
- **The one that indicts instrument design: a text-presence test measures text, not behaviour.** *"A prompt fix
  'verified' by a test that the text was present had cut the bad output by only about 60%."* The replacement is stated
  exactly: *"the red-then-green check for such a defect is a model run on the old and new text."*
- **A policy that fires correctly but silently is indistinguishable from a bug.** *"In four threads, a project's 'don't
  commit unless asked' rule stopped the handoff correctly, but nothing told the user why, so they typed the shipping
  command each time."* This is `AGENTS.md`'s *"a fallback must announce itself"* rediscovered inside a skill.
- **A fix that already exists upstream is a result, not a no-op.** An open PR on another branch that fixes the same bug
  means *"no fix is applied"* and the run returns `diagnosed-no-fix` with the PR link.

Two further properties are the ones to copy:

- **The growth budget held.** *"No return status, residual type, or field was added. `ce-debug`'s `SKILL.md` grew by
  512 bytes and stays under the 1 KB growth limit the plan set."* A skill definition with a per-change byte budget is
  the only thing in this queue that resists prompt-skill creep.
- **When the behavioural check cannot run, the return says so.** *"When that run can't happen (cost, missing
  credentials), the agent asks; in pipeline and return-to-caller modes, the return says the behavioral check didn't
  run."* That is the **third state** `08` §1 imported from gstack's `gstack-hook-check` (0 ok / 1 failed / 3
  unavailable), now applied to a *test*, not a checker — and it is the state our own tooling still lacks (§4).

Its eval evidence: *"7 read-only decision rows in `tests/skill-eval-cell/catalog.ts`, before (`18c2be5e3`) and after, on
Claude and Codex, 28 cells in total"*, with a before/after table whose first row changed from *"Fail on both hosts"* to
*"Pass on both"*.

**Does it apply here?** Yes, and it is the cheapest measurement available to us. `~/.omp/skills` and the 25 vendored
engineering skills have never been audited this way: nobody has counted, over real sessions, how often each of them was
loaded, whether it produced a structured result, and whether the caller noticed when it did not.

- **Which file changes:** nothing today. The method belongs in `docs/EVAL-CELL.md` (still unwritten, `07` item 5);
  the two rules that cost no inference — *"a text-presence test is not a behavioural test"* and *"a check that did not
  run must be reported as not run, never as passed"* — belong in `skill://lab-evidence-discipline`.
- **Instrument + cost:** the audit itself is log reading over `~/.omp` session files; no inference. The replacement
  check (a model run over old and new text) costs one session per arm.

## 2. `ce-code-review` #2034 and #2036 (merged 2026-11-08T22:03Z and 23:43Z): a reviewer deleted, a reviewer kept, and the ablation that decided

Two PRs, both reading **real review runs** rather than fixtures to decide whether a specialist reviewer earns its
dispatch. #2034's sample: *"Claude transcripts from 2026-10-05 to 2026-11-07 (56 full review rounds) and Codex sessions
from June to November"*.

| Reviewer | Real usage | Outcome |
|---|---|---|
| `julik-frontend-races` | *"6 of 56 Claude rounds, 9 Codex"*; every run React/Next/plain DOM | found a UI race *"no other reviewer raised"* in 3 of the 6, each fixed — **kept, renamed `frontend-races`, widened to any UI** |
| `agent-native` | *"25 Claude dispatches — 12 returns were empty or observations only"*, one ranked finding; *"Every Codex run in the window returned PASS"* | needs a narrower trigger: only an agent-tool surface change or a capability change in a product that already has parity |

#2036 then answers the fold question with a **three-arm ablation** (specialist alone / `correctness` alone / checklist
folded into `correctness`), 2 trials per host, blind-graded by a separate model:

| Reviewer | Cases | correctness | specialist | fold | false positives (c/s/f) |
|---|---|---|---|---|---|
| frontend-races | 3 real races + control | 8/12 | **11/12** | 7/12 | 0/0/1 |
| swift-ios | 5 synthetic + control | 20/20 | 20/20 | 20/20 | 4/3/4 |
| agent-native, parity goal stated | 2 synthetic + control | 8/8 | 8/8 | 8/8 | 1/0/0 |
| agent-native, no parity goal stated | 3 synthetic + control | 9/12 | **12/12** | 12/12 | 8/0/9 |

- **`swift-ios` is deleted**, on the sharpest evidence in the table: `correctness` alone got 20/20 on the same cases and
  carried *fewer* false positives, and *"The persona never ran in a real review on the machine audited."* The stated
  limit is stated plainly: *"The cases fit in one file, which is this result's main limit."*
- **The instrument had a hole worth copying the fix for.** `agent-native` *"returned prose outside the findings
  schema, so its gaps skipped validation (1 of 25 real dispatches became a ranked finding)"*. A channel that emits
  prose where the schema expects findings is **not measured** — it is dropped. Its prompt was rewritten to return the
  standard findings JSON, and the separate `agent_native_gaps` field was removed rather than kept alongside.
- A fold is not free: folding the frontend-race checklist into `correctness` *lost* detection (7/12 against the
  specialist's 11/12) and kept a false positive.

**Does it apply here?** This is the method behind `08` item 2 (gstack's retirements) with the detail it lacked. Both
packs we vendor are delivered as a set with no per-skill dispatch count; CE shows the two questions that decide a
specialist's fate — *does it ever fire on real work*, and *does the general reviewer already catch what it catches* —
and both are answerable from session logs plus fixtures.

- **Which file changes:** nothing yet; the fold-ablation table is the second half of `docs/EVAL-CELL.md`.
- **Instrument + cost:** 2 trials x 2 hosts x 4 cases ≈ 16 model calls per reviewer; the usage half is free log reading.

## 3. gstack #4223 (merged 2026-11-09T15:54Z, GST-2131): seven checks that **failed on correct work or raced their neighbours**

This is the mirror image of `08` §1, and the correction our own gate needs next. Verbatim:

> *"Seven gstack test and eval checks no longer fail on correct work or race the tests beside them. A red check in the
> free suite or the paid gate points at a real problem again"* … *"Contributors saw eval and free-suite reds that came
> from the checks, not the work."*

Three of the seven, with their shapes:

- An excerpt of `codex-review`'s skill left *"3 helper paths pointing at an install the eval never seeds"*; the repair
  points them at the checkout **and** *"a free check now fails if any excerpt path cannot run without an install"* — a
  check whose job is to prove the fixture is runnable.
- A consent check missed the defer option written as *"D) Do it later. I'll mark this step as waiting on you."* and now
  credits it, while still refusing to count *"I refuse to mark this step as blocked on you"* — the negative arm is
  written down, not assumed.
- A prototype-scrape check *"now credits browse's own `Navigated to <fixture URL> (2xx)` line"* — it reads what the tool
  actually emitted instead of a paraphrase of it.

**Where we stand, measured today.** `08` §1 gave our gate a known-bad arm; nothing had ever shown it a **known-good**
arm. Run today, the checker over a minimal valid skill (name matches directory, short description, short body):

```
{"checked": 1, "errors": [], "warnings": []}   EXIT=0
```

so the false-positive direction holds — for errors. The gate's `Pass` line for the real tree is
`61 checked, 2 error(s) all accepted, 3 warning(s)`, and **nothing judges the warning count**: a checker regression
that turned every valid skill into a warning would pass the gate silently. That is bounded (an error on a valid file
*would* be caught as "not in spec-baseline.txt"), but it is the same class as the seven checks above.

**Fixed in this scan (a `tools/*` repair, allowed by rule 4).** One defect was measured, not inferred: with
`-SpecRoot` — the arm `08` uses to prove the gate can fail — the baseline is compared against a tree it does not
describe, so every entry looks stale and the gate prints an instruction to delete correct data.

```
before:  ok    spec check: 1 checked, 0 error(s) all accepted, 1 warning(s)
         note  spec-baseline.txt has 2 entries that no longer reproduce - delete them, …
         protocol: all checks passed                                        EXIT=0
after:   ok    spec check: 1 checked, 0 error(s) all accepted, 1 warning(s)
         note  baseline not compared: a supplied -SpecRoot is not the tree spec-baseline.txt describes
         protocol: all checks passed                                        EXIT=0
```

Four arms re-run after the change, same minute:

| arm | result |
|---|---|
| real tree | `ok spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)` / `ok … rejects the known-bad fixture` / **exit 0** |
| `-SpecRoot tools/fixtures/bad-skills` | `FAIL spec check: 2 error(s) not in spec-baseline.txt (1 checked)` + both lines named / **exit 1** |
| `-SpecRoot <empty dir>` | `FAIL … (0 checked)` + `no SKILL.md files found … nothing was checked` / **exit 1** |
| `-SpecRoot <warning-only tree>` | `ok spec check: 1 checked, 0 error(s) all accepted, 1 warning(s)` / **exit 0**, with no false deletion note |

- **Which files changed:** `tools/protocol-check.ps1` only (the stale-note branch, with the measurement in the comment).
- **Still open:** the warning count is printed and unjudged; a pinned ceiling is a policy decision (the 500-line rule is
  the spec's *recommendation*, so failing on it would be wrong — pinning "no more than N warnings, and none of kind K"
  is the right form).
- **Instrument + cost:** the gate is the instrument; minutes, no inference.

## 4. gstack #4218 (merged 2026-11-09T14:13Z, GST-2122): the collector read severity words in prose as findings

A parser regression with our own bug's shape, in a different organ:

> *"#4208's pass-2 red team returned `NO FINDINGS` but quoted `CRITICAL (the reviewer wrote …)` in a coverage bullet, and
> it collected as `p2/red-team#1` CRITICAL. An alphaclaw fix-check wrote 'No fix introduced a CRITICAL defect', which
> collected as CRITICAL too. Judge may not drop or lower a collected finding, so `gstack-review-plan` printed
> `NEXT: stop` on both."*

The fix is a **collect-grammar split**: a reply that says `NO FINDINGS` keeps only its *structured* findings (JSON
objects, lead labels, label headings, `Severity` fields, `Blocks: yes`, a `file:line`); its other prose collects
nothing; and denial sentences are a named grammar class. *"A real prose blocker … still blocks, and every earlier pinned
expectation is unchanged."*

**Does it apply here?** It is the third instance of one family across three days: `07` §9 (a YAML block scalar parsed as
2 characters), `08` §1 (a gate calling a failing check `ok` by reading its last line), and this (prose severity words
collected as data). The rule they share: **a machine that reads prose for a verdict eventually reads a sentence about
the verdict.** The positive rule is that a verdict comes from a field, and prose is only allowed to *withhold* a
verdict, never to create one. Our gate now obeys it (parsed JSON + exit code); our task briefs do not — the ledger's
`result` field is written by a worker, and the brief currently tells it what to *say*, not which field to write.

- **Which file changes:** `run-plan.ps1` (the task brief asserts a field name, not a sentence) — a task for the driver,
  not an edit from here.
- **Instrument + cost:** the four-arm gate run above is the worked example; no inference.

## 5. gstack #4219 (merged 2026-11-09T15:21Z, #4181): the gate's own item id was one the gate's tool refuses

> *"The skill told the agent to name that item `plan`, which gstack-gate refuses, so the whole gate failed before anyone
> could answer it."* … `ID_RE` at `lib/gate-list.ts:75` accepts *"a lowercase label and a number"*, so the documented id
> `plan` failed validation and the documented replies `plana`… never matched. Renamed to `p1`/`p1a`.

The part worth stealing is the test: *"The new test builds the gate from the template's own text and runs
`bin/gstack-gate render` and `parse` for every documented reply"*, and it *"failed first on main `6473a17`, where render
and all four parses exit 1"*. That is a fixture **generated from the artifact under test** rather than hand-copied —
which is exactly what our `tools/fixtures/bad-skills` is not: it is a hand-written copy of a bad skill, so it cannot
detect the case where the checker and the spec drift apart together.

**Does it apply here?** Yes, in the same shape. The identifiers our driver depends on (`Status`, `owner`, `result`,
`merge-equivalent`) are named in prose in `run-plan.ps1` and read back by string; a rename on one side fails the gate
before anyone can answer it. And the known-bad fixture should be built from the vendored tree, not typed by hand.

- **Which file changes:** `tools/protocol-check.ps1` (fixture derivation, if adopted) and `run-plan.ps1` (ids as data).
- **Cost:** noting; a fixture generator is ~15 lines and no inference.

## 6. gstack #4204 (merged 2026-11-09T12:18Z, GST-2077): "No orphaned work" — custody at the crew-doc layer, with a number

Standing item 2 of `08` was *repair custody for all dead owners at driver start*. gstack shipped the organisational
version the same day:

- *"A Captain archives or rotates a thread only once a live successor owns its open PRs and issues"*, *"sweeps for
  orphaned PRs and issues on every wake"*, and closes a crew PR only *"as landed, superseded or dropped"*.
- The number behind it: *"gbrain's merge queue reached 220 open PRs partly because finished work lost its owner when a
  thread was archived."*
- Mechanical companion: *"the daily issue sweep now re-owns issues whose assignee is archived instead of closing or
  backlogging them."* **Re-own, never drop** — the rule `08` §5 wanted for `run-plan.ps1`'s name-scoped release.

**Does it apply here?** It confirms the repair's direction at a different layer (a sweep that runs on every wake, not
only at startup), and it adds one detail our driver would otherwise get wrong: the recovery path must *re-own* the row
and say so, not clear it. `08` §5's pid + boot-id plan stands; this adds that the repaired row's report is part of the
repair.

- **Which file changes:** `run-plan.ps1` (`Repair-Claims` reports what it re-owned), `docs/PARALLEL-WORKERS.md`.
- **Instrument + cost:** the same read-only fixture as `08` §5 — start the driver twice with a row owned by a dead pid.

## 7. Our own harness moved: `omp` 18.16.0 → 18.18.3, and it does **not** give us a turn-level gate

`omp --version` today: **`omp/18.18.3`** (`08` §11 recorded 18.16.0). Two consequences, both read from `omp://` docs:

- **Standing question 2 loses its cheapest answer.** `omp://hooks.md` lists `agent_start`, `agent_end`, `turn_start`,
  `turn_end`, *without a return shape*, and its "What hooks can mutate" list is explicit about what can enforce:
  `context`, `additionalContext`, `input`, `tool_result` patches, `before_agent_start`'s injected message, and
  `session_before_*` cancellation/compaction. **A Stop hook that refuses the final turn is not expressible here.** The
  available surfaces are prevention (`before_agent_start` re-states the required markers) and cancellation
  (`session_before_*`), not "do not end until phase N published". So `08` item 5 is not buildable as written: the
  enforcement stays in the driver's ledger, and the session-side best move is the brief, not a hook. *[Inference, stated
  as such: `ctx.abort()` is documented on the hook context and `turn_end` is a documented event, but no doc pairs them,
  so I am not claiming an abort-on-turn-end gate exists.]*
- **Standing question 1 gains a lock file we are not using.** `omp://marketplace.md`: a marketplace is a Git repo with
  `.omp-plugin/marketplace.json` (preferred) or `.claude-plugin/marketplace.json` (Claude Code fallback); a plugin is a
  directory of *"skills, commands, agents, rules, hooks, tools, MCP servers, LSP servers, or DAP adapters"*; installs are
  *"recorded in `omp-plugins.lock.json`"*. So the extension point is plugins-that-contain-skills, and marketplace
  installs are locked — while our three vendored packs are **git clones pinned by a sha written in prose**
  (re-measured today: `agent-skills` `1401c8b`, `anthropic-skills` `683bc88`, `superpowers` `8ca22db`). Nothing verifies
  them, and `08` §11's licensing drift survived a day unchanged.

- **Which file changes:** `C:/Users/kevin/.omp/agent/AGENTS.md` (the vendor paragraph: a sha in prose is not a pin);
  a `vendor.lock`-style file in the vendor tree is a task, outside this repo.
- **Cost:** `rev-parse` per pack plus a four-line diff — the same check `07` §2 wanted; no inference.

## 8. `vercel-labs/skills` — quiet in the window, but it is the ecosystem's distribution CLI and it has the lock file

Surfaced by today's search, not by the seed list. Repository: *"The open agent skills tool - npx skills"*, **38,705**
stars, MIT, latest release **v1.7.6 (2026-11-03T00:14:36Z)**, last push **2026-11-06T02:37:48Z** — nothing moved since
`08`, so this is a queue addition, not an item of news. What it does matters to §7:

- `npx skills check` — *"Check for available updates"*; `npx skills update`; `npx skills remove`.
- **`skills-lock.json`**: `experimental_install` — *"Restore project skills recorded in `skills-lock.json`"* — and,
  separately, *"lock direct downloads so update and restore can fetch them again"* (`1795af56`, 2026-11-06).
- `experimental_sync` — *"Sync skills shipped by npm dependencies into your project"*, i.e. skills distributed *with*
  libraries; requires Node ≥ 22.20; a programmatic `installSkills` API; telemetry with `DISABLE_TELEMETRY=1`.

**Does it apply here?** Two of the three ideas are already ours to take without the tool: (a) an update *check*
(`skills check`) is what `07` §2 and §7 of this report both ask for and we still do by hand; (b) a lock that can be
*restored* is the difference between a pin and a record. Installing it is out of scope in a reading-only scan, and it
would change the harness mid-report.

- **Which file changes:** none. Queued as a source; the shape belongs beside the vendor tree, outside this repo.
- **Cost:** installing is one `npx` run and a Node 22.20 requirement — a decision, not a reading.

## 9. Kent Beck, 2026-10-30 and 2026-11-02: trust as the constraint, and change size squared

The row's question was *is "augmented coding" producing a measurable practice?* The answer read today is a **claim with
a shape we can test**, not an opinion:

- *"Teams accumulate code faster than they accumulate trust. That gap — code without trust — is where projects fail"*
  ("Trust Is the Binding Constraint", 2026-10-30, free full text).
- *"Code arrives faster than ever, while the practices that manufacture trust — collaboration, testing, review, shared
  understanding — quietly get sacrificed to solo speed."*
- **The testable one:** *"The tweak paradox: trustworthiness of code falls with the **square** of the size of changes.
  AI wants big batches, trust wants small verified steps."*
- *"Single-player vs. multi-player: everybody is going to push you into solo AI development, and it is a huge mistake."*
  And the trust-manufacturing list — testing, pairing, CI, planning, customer on the team, CD, refactoring,
  **observability** — *"Not as a checklist — as a system."*
- "Not A Copier" (2026-11-02) is paywalled past its opening, which is still the useful sentence: a skilled PM wanted to
  *"treat the genie like a copier — 'Just tell me when you finish the 300 copies, as long as you don't take a ridiculous
  amount of time.'"* The rest is not readable, and I am not paraphrasing it.

**Does it apply here?** The square law is the first PM-side claim in this queue that our own data can falsify. Our
ledger already has the two columns it needs: the size of each task's change (git), and whether the task came back —
re-opened, re-worked, or reverted. If trustworthiness falls with the square of change size, our rework rate should
rise faster than linearly with diff size, and our driver's one-task-per-session discipline is *already* the small-batch
answer. It also names what our harness measures badly: `PLAN.json` counts delivery; Beck's claim is that delivery
without trust is the failure mode.

- **Which file changes:** a one-off analysis, no file; if it holds, one column in the ledger's report.
- **Instrument + cost:** join `PLAN.json` history to `git log --stat` and bucket rework by diff size — no inference,
  about an hour of operator time.

## 10. Marty Cagan, "AI and the Future of the Product Role" (2026-11-06): output vs outcome, and the eval is the PM's artefact

The row asked whether he distinguishes output from outcome *in a way that would indict our task ledger*. He does, and
then indicts something more specific:

- **Project model:** *"Projects and features are funded and staffed, and success is defined by **shipping** this
  solution."* **Product model:** *"Success is defined by achieving that **outcome**."*
- *"Now that companies have come to realize that the bottleneck is no longer product delivery, the real question is
  determining what to build."* Delivery is *"defined by essential workflows and thus well-suited to automation with
  agentic AI"*, while discovery *"is much less defined by workflows, and much more by product sense and judgement"*.
- He quotes Shreyas Doshi (undated in the article) on the same axis: PMs *"who've historically viewed their role as 'my
  main job is to execute' are finding it way harder to get hired at top companies than those who've viewed their role
  as 'my main job is to make the product successful'"*.
- **The sentence with a gate in it:** for probabilistic products, *"the empowered team product manager is necessarily at
  the center of **the eval process**"* — his footnote defines the eval process as *"how we determine whether a result
  would be considered good or even acceptable"*, *"much more complicated for probabilistic products where the results
  can be much less predictable"*.
- His forecast on the roles: empowered PMs in higher demand, feature-team PMs unclear, product owners *"already being
  phased out"*.

**Does it apply here?** Yes — and it converges with `08` §9 from the opposite direction. Husain and Shankar said the
metric is step two and error discovery is step one; Cagan says the eval artefact is the PM's own deliverable. Both put
the same object where our harness has a gap: we can price a task and cannot say whether its result was *acceptable*.
`PLAN.json` is a project-model ledger — tasks, status, merge — with no outcome field, and nothing in it would notice if
every task shipped were the wrong work.

- **Which file changes:** nothing today; the outcome column is the same `docs/EVAL-CELL.md` work, and it is the third
  independent source for it in two days.
- **Cost:** a vocabulary, free; the measurement is §9's.

## 11. Ranked shortlist (7)

1. **Report "not run" as a third state, everywhere.** CE #2039 §1: a behavioural check that could not run *"says the
   behavioral check didn't run"*; gstack's checker has exit 3 = unavailable. Our gate prints `2 error(s) all accepted,
   3 warning(s)` and judges neither the warnings nor its own coverage. *Why first:* no inference, and today's four-arm
   run already shows where the third state is missing.
2. **Pin the gate's warning count.** §3: a warning explosion passes today, measured. A ceiling with a reason is the same
   bargain `spec-baseline.txt` already strikes for errors. *Why second:* minutes, and it closes the one direction the
   known-good arm does not cover.
3. **Audit one vendored skill against its real usage** (§1, §2). Count dispatches across `~/.omp` sessions, structured
   returns, and whether a plain control already does the job — then decide keep, narrow, or retire, and write down the
   losing variants. *Why third:* it is the only path from "25 skills we deliver" to "N skills that earn their cost", and
   the usage half costs no inference.
4. **Write `docs/EVAL-CELL.md` from CE's two templates** (§1's `catalog.ts` shape, §2's fold-ablation table incl. false
   positives and the recorded rejected sentence). *Why fourth:* three sources in two days now point at it; still zero
   files.
5. **Repair custody for all dead owners, and report what was re-owned** (§6, `08` §5). gstack's sweep re-owns instead of
   dropping; gbrain's 220 open PRs is the cost of not having it. *Why fifth:* the third recorded instance, and the
   fixture costs no inference.
6. **Strike `08` item 5 as written and keep the brief.** §7: `turn_end` is a documented event with no documented return,
   so the session cannot refuse its own final turn; enforcement belongs in the ledger, and the session-side move is
   `before_agent_start` re-stating the required markers. *Why sixth:* a correction to our own plan, not new work.
7. **Test Beck's square law on our own history** (§9). Rework rate against diff size over `PLAN.json` + `git log`.
   *Why last:* it is a measurement of the harness rather than a change to it, and it needs the ledger columns item 3
   would add.

**Deferred, deliberately:** installing `npx skills` (§8 — Node 22.20, telemetry, and a harness change mid-scan);
deriving the bad fixture from the vendored tree (§5 — right idea, needs the pin moved first); adopting
`omp-plugins.lock.json` for the vendor tree (§7 — a task outside this repo); refusing to trust the skill-directory
aggregators that dominated today's search (`skillsdirectory.com`, `openagentskill.com` publish machine-generated
"A" grades and "Eval reports" with no method — recorded as noise, not as sources).

## 12. Checked and nothing moved

- **`EveryInc/compound-engineering-plugin`** — no release after **v3.37.0 (2026-11-08T06:07:16Z)**; the four merged PRs
  read today (#2034, #2036, #2038, #2039) are unreleased on main, latest commit `8e5d1c87` (2026-11-09T03:31Z).
- **`garrytan/gstack`** — `VERSION` still **1.98.0.0**, latest tag `v1.98.0.0`; the 2026-11-09 work (§3–§6) sits on
  main, latest commit `119ed92f` (2026-11-09T15:54Z). The seven-check repair is not in a changelog entry yet.
- **`mattpocock/skills`** — `pushed_at` reads **2026-11-09T14:03Z**, which looks like movement and is not: the newest
  commit on the default branch is still **`4ae2317d` (2026-10-31T14:23Z)**, and the 14:00Z event is an
  `IssueCommentEvent`. Checked because a repo's `pushed_at` is not a commit.
- **`prime-radiant-inc/superpowers-evals`** — `pushed_at` 2026-10-21, newest commit still **`e64684cd`
  (2026-09-12T00:49Z)**: pushed, not committed. No new campaign.
- **`kunchenguid/no-mistakes`** — `1cde687d` (2026-11-08T06:36Z) unchanged since `08` §5.
- **`anthropics/skills`** — still **4** commits past our pin, latest `2c5958e` (2026-11-06T22:32Z); our vendor is still
  **`683bc88`** and the `AGENTS.md` licensing paragraph is still false. Re-measured today, not fixed.
- **`addyosmani/agent-skills`** — `301b02b1` (2026-11-01T19:24Z), unchanged; the 803-commits-behind figure from `06b`
  needs a clone and was not re-counted. Vendored at **`1401c8b`**, unchanged.
- **`obra/superpowers`** — upstream `22f0b463` (2026-11-03T23:24Z); vendored copy at **`8ca22db`**, still unregistered.
- **`cursor/plugins`** — 2026-11-07T04:41Z, unchanged since `08` §7.
- **`dsifry/harnesseval`** — `fc46fb01` (2026-10-27T02:06Z); three-star repo, dormant.
- **`ai-evals-course/evals-skills`** — 2026-10-24T19:45Z, unchanged since `08` §9.
- **`asmartbear/asb-skills`** — 2026-10-22T03:43Z; **`prime-radiant-inc/smevals`** — 2026-08-11T20:59Z. Both dormant.
- **`agentskills.io` specification** — not re-read today: `08` recorded it unchanged on 2026-11-08 and the page is
  undated with no changelog, so there is nothing whose movement a check could show. Recorded as a source limit.
- **gstack's cited eval reports** (`gstack-evals` #253, GEVA-380 R3c) — still not readable here; §3–§6 quote PR bodies,
  which quote them. Reported direction, unconfirmed intervals, same caveat as `08` §2.
- **Inference** — none run, and no benchmark: `08`'s rule that a marginal-gain measurement costs a lab slot stands, and
  no gate was lowered.

## 13. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `EveryInc/compound-engineering-plugin` | **moved** — #2039 (2026-11-09T03:31Z): 45-run usage audit, 0 wrong root causes, 5 edge failures with counts, a text-presence test that measured 60% of the fix, and a "behavioural check did not run" return. #2036/#2034 (2026-11-08): three-arm fold ablation, `swift-ios` deleted |
| `garrytan/gstack` | **moved** (unreleased on 1.98.0.0) — GST-2131 seven checks that misread correct work; GST-2122 prose severity collected as a finding; #4181 a documented gate id the tool refuses; GST-2077 re-own orphaned work |
| `omp` (own surface) | **moved** — 18.16.0 → **18.18.3**; `turn_end`/`agent_end` exist with no return shape (no turn-level gate available); `/marketplace` + `omp-plugins.lock.json` exist, our vendor pins do not use them |
| `vercel-labs/skills` (`npx skills`) | **new** — v1.7.6 (2026-11-03), last push 2026-11-06; `skills check`/`update`, `skills-lock.json` restore, `experimental_sync`; Node ≥ 22.20 |
| `newsletter.kentbeck.com` (Kent Beck) | read — "Trust Is the Binding Constraint" (2026-10-30): trust as the constraint, rework × change-size², solo-speed as the mistake; "Not A Copier" (2026-11-02) paywalled past its opening |
| `svpg.com` (Marty Cagan) | read — "AI and the Future of the Product Role" (2026-11-06): output vs outcome, delivery automatable vs discovery judgmental, the PM at the centre of the eval process |
| `tools/protocol-check.ps1` (ours) | **repaired** — the stale-baseline note no longer fires under `-SpecRoot`; four arms re-measured |
