# HARNESS-NEWS-2026-11-08 — our own gate cannot fail, and gstack retired two skills on preregistered evals

**Scanned 2026-11-08.** Reading only: no clones, installs, builds, no third-party code run, no inference.
Local commands run today: `tools/protocol-check.ps1`, `tools/check-skills-spec.py` (twice, once with a bogus
`USERPROFILE`), `omp --version`, `grep`/`head` over `C:/Users/kevin/iimage/scripts/run-plan.ps1`, and `curl` over
GitHub's REST API and `raw.githubusercontent.com` into `%TEMP%`. Nothing was written outside this repository.

Previous: `06` (seed), `06b` (our pin's upstream), `06c` (Torres), `06d` (harnesseval), `07` (the README-vs-report
correction). This scan emptied the unread half of the artefact queue (`gstack`, `cursor/plugins`) and read both people.
Its first finding is not a third-party item at all: **the protocol gate this repo landed today reports `ok` and exits 0
over a check that is failing**, and the checker it wraps reports `errors=0` when it has checked nothing.

## 1. Our protocol gate cannot fail, and the check it wraps is green when it checks nothing

`tools/protocol-check.ps1` (commit `ad779b7`, "harness: a protocol gate, run by the daily scan, so a broken tool fails the
task") claims in its own header: *"Exit 1 on a failure, so a scheduled task's `LastTaskResult` tells the truth rather than
'the scan wrote a file, therefore all is well'."* Run today:

```
ok    no notes/ directory in this repo
ok    spec check ran:   superpowers\skills\writing-skills\SKILL.md: body 681 lines (spec recommends under 500)
ok    dashboard carries its generation time
protocol: all checks passed
EXIT=0
```

The check it calls `ok` is failing. Run directly, the same minute:

```
checked 61 SKILL.md files in C:\Users\kevin\.omp\vendor, C:\Users\kevin\.omp\skills
errors=2 warnings=3
  anthropic-skills\skills\claude-api\SKILL.md: description 1068 > 1024
  anthropic-skills\template\SKILL.md: name 'template-skill' != directory 'template'
  …
EXIT=1
```

Two defects, both visible in the code and both measured:

- **It reads the checker's output, never its exit code.** `(& $python $spec 2>&1 | Select-Object -Last 1)` then
  `Pass (...)`. The last line of that output is the last *warning*, so the gate prints a body-length warning as its
  evidence of success while the process exited 1.
- **The checker itself has no "checked nothing" state.** Its roots are `~/.omp/vendor` and `~/.omp/skills`, and a missing
  root is `continue`d. With `USERPROFILE` pointed at a nonexistent directory, run today:

```
checked 0 SKILL.md files in C:\Users\kevin\nonexistent-profile\.omp\vendor, ...
errors=0 warnings=0
EXIT=0
```

So a vendor tree that is not mounted, renamed, or moved to another profile reads as **clean**, not as **unchecked**.
That is `07` §9's lesson one layer up: yesterday the block-scalar bug made an unparsed description read as 2 characters;
today the same shape makes an unreadable tree read as zero violations.

**Does it apply here?** Yes, directly, and it is the highest-value item in this report because it is ours. `README.md` rule
7 already says *"a checker must catch one known-bad case"* — the gate landed on 2026-11-07/08 without one. gstack's
`bin/gstack-hook-check` (§3) has the third state this gate lacks: **exit 3 = unavailable**, distinct from exit 1 = failed,
so "the checker crashed" is never reported as "your hooks are broken" nor as "all clear".

### Fixed in this scan (a `tools/*` repair, allowed by rule 4)

The instrument the scan depends on was wrong, so it was fixed here rather than merely reported. Three changes:

- `tools/check-skills-spec.py` **fails instead of skipping**: a root that is not a directory is an error, and
  `no SKILL.md files found under any root - nothing was checked` is an error. It gained `--root` (repeatable) and `--json`;
  the human output reports quote is byte-identical to before.
- `tools/protocol-check.ps1` **judges the result, not the prose**: it runs the checker with `--json`, parses it, and
  branches on `$LASTEXITCODE`. New errors fail the gate; already-recorded ones do not.
- `tools/spec-baseline.txt` holds the **2 accepted errors with a date and a reason** each — the "raised with reason" path
  `07` §7 asked for — and the gate prints a `note` when a baseline entry stops reproducing, so a silently-accepting
  baseline is announced rather than trusted. `tools/fixtures/bad-skills/not-a-skill-name/` is the **known-bad fixture**;
  the gate runs the checker against it every time and fails if the checker accepts it.

Measured, three arms, same minute:

| arm | command | result |
|---|---|---|
| real tree | `protocol-check.ps1` | `ok spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)` / `ok spec checker rejects the known-bad fixture` / **exit 0** |
| fixture as the only root | `protocol-check.ps1 -SpecRoot tools/fixtures/bad-skills` | `FAIL spec check: 2 error(s) not in spec-baseline.txt (1 checked)` + both lines named / **exit 1** |
| empty root | `protocol-check.ps1 -SpecRoot <empty dir>` | `FAIL … (0 checked)` + `no SKILL.md files found … nothing was checked` / **exit 1** |

Before the fix, the first arm printed `ok` and exited 0 while the checker exited 1, and the third arm's underlying command
printed `errors=0` and exited 0 — both measured today and quoted above.

- **Which files changed:** `tools/protocol-check.ps1`, `tools/check-skills-spec.py` (plus the new
  `tools/spec-baseline.txt` and `tools/fixtures/bad-skills/`). **Still open:** the 2 accepted violations are in the
  vendored tree — fixing them is the pin move and an upstream edit (shortlist item 1 of `07`, still not done, §11).
- **Instrument + cost:** the gate is the instrument; the repair was minutes and no inference.

## 2. `garrytan/gstack` 1.98.0.0 (2026-11-07): two skills were **retired on evidence**, and the evidence is not readable

The queue row said *"opinionated stack of skills; claimed breadth, so check what is actually implemented."* Implemented:
**84 directories** at the repository root, one per skill or lane (`autoplan`, `ship`, `review`, `qa`, `cso`,
`land-and-deploy`, `retro`, `runaway-stopper`, `eval-plan`, `test-audit`, `canary`, `freeze`, `guard`, `health`,
`learn`, `skillify`, `write-skill`, `modernize`, `deslop-shared-libs`), `VERSION` = `1.98.0.0`, latest commit
**`15a35ff1` 2026-11-08T15:36Z**. MIT. It is a skills pack plus ~40 shell/TS tools under `bin/` and `lib/`, not a prompt
library.

The changelog's **1.98.0.0 dated 2026-11-07** does something no pack we have read does: it deletes skills because an eval
said they were not worth their cost.

- **`/plan-eng-review` is cut** (GST-1698): *"Two evals found no gain from the standalone skill. In the seeded-flaw panel,
  plain Opus 5.5 with no gstack found the planted engineering flaws in 15 of 16 reviews. In the wave 1 outcome test, it
  built 22 of 22 planned features correctly, and a session told to use the skill cost 7.1 times a plain one."*
- **`/investigate` is cut** (GST-1717) on a **preregistered** eval: *"on 18 real bug-fix tasks that plain Opus 5.5 solves
  about half the time, 20 trials each, Opus told to use `/investigate` passed 50.0% of trials against 47.2% with no skill
  (+2.8 points, 95% CI -5.8 to +11.4, below the 10-point lift the run could detect), and a passing fix cost about 43%
  more."*
- Retirement is **structural**, not a note: `./setup` no longer installs either skill on any host, the next upgrade removes
  an existing gstack-owned entry, both go through `disabled_skills` and cannot be re-enabled, and *"a skill you wrote
  yourself under that name is left alone"*. `/plan-eng-review`'s methodology stays inside `/autoplan`'s Phase 3.

**Source honesty:** both figures come from the changelog, which cites
`github.com/garrytan/gstack-evals/blob/c90ab277/wiki/board/2026-11-07-geva-380-r3c-results.md`. That repository returns
**404 unauthenticated** and its API says "Not Found" — it is private, so *the report behind these numbers could not be
read*. Under rule 6 this is a summary quoting a report I cannot check; treat the direction as reported, the exact
intervals as unconfirmed.

**Does it apply here?** Yes, as the missing half of yesterday's shortlist item 6. `mattpocock/skills` showed a `retro` that
*edits* the harness; gstack shows the other terminal state: **a skill that does not earn its cost is removed, and removal is
a code path**. Our 25 vendored engineering skills have no marginal-gain measurement of any kind, and `SOURCES.md`'s
`own surfaces` row lists them as a deliverable rather than a hypothesis. The cheapest version of the measurement is one
skill against a plain control, with the control's own instructions kept out of both arms (CE's #2011 fix, quoted in `07`
§4).

- **Which files change:** nothing yet. If it is ever run, the eval definition belongs beside `run-plan.ps1` as
  `docs/EVAL-CELL.md`, not inside the pack; the retirement path would be `~/.omp/skills` — a task, not an edit from here.
- **Instrument + cost:** two arms x N trials of one session-sized task, graded from the files each run left behind. This is
  the only item in this report that costs inference and a lab slot.

## 3. gstack's completion gate: the turn cannot end until each phase publishes a marker

The mechanism behind item 2's sibling, from the same changelog (GST-1666):

> *"In GEVA-2's G admission eval, Opus 5.5 told to run /autoplan with no human cost about 20 times a plain session and
> showed none of autoplan's phases in 23 sessions: nothing kept a session going until every phase was done, so it could
> stop after any one."*

The fix is opt-in and checkable: `./setup --autoplan-gate` (or `GSTACK_AUTOPLAN_GATE=on`) means *"a session that loaded
/autoplan can't end its final turn until Phase 0 ran scope, every applicable phase published its report (the `Phase N
complete` text, then `true autoplan-published <phase>`), and the Final Approval Gate is written."*

That is standing question 2 — *"has anyone published a worked design for an unattended loop that survives its own
worker"* — answered with the one mechanism we had not seen named: **a Stop hook that refuses the turn until the worker has
published a per-phase marker**. The failure it prevents is not a crash; it is a *voluntary, tidy early exit*, and the number
that makes it news is that it happened in **23 of 23 sessions** when nothing enforced it.

**Does it apply here?** Partly, and the difference matters. `run-plan.ps1` already has this rule at a different layer —
its header, rule 4: *"the ledger in that tree must record a result, or the task is blocked (silence is failure)"*. A worker
that exits tidily without a result is already blocked. What we do **not** have is the *turn-level* version: an omp session
inside a task can finish its turn believing it is done, one phase short, and the driver only learns that from the missing
ledger field. `omp read omp://hooks.md` (read 2026-11-07) lists the events for exactly this (`before_agent_start` →
`{message}`, `session_compact`), so the shape is available to us.

- **Which file changes:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` (the task brief asserts the required markers) or an
  omp hook shipped with the driver; `docs/PARALLEL-WORKERS.md` gains the row.
- **Instrument + cost:** replay one task whose worker was told to stop early; check the ledger blocks. No inference to
  build, one worker session to prove.

## 4. The sensor raced the writer: a gate read a transcript that had not been flushed

Also 1.98.0.0, two entries dated **2026-11-07** (GST-1701, GST-1703), both the same bug:

> *"Claude Code can fire Stop about 200 ms before it flushes the turn's last transcript lines. The CEO review gate read the
> transcript once, so a finished review written outside the repository … could be held because its Write wasn't on disk
> yet, and a run whose load hadn't landed could stop without being checked."*

Fix: re-read until the transcript holds the stop's final message, *"at most 2 seconds or half its deadline"*, via one
shared helper `settledTranscript` in `lib/skill-gates.ts` — used by three gates.

**Does it apply here?** As a class, yes, and we have a live instance of the ingredient: a file being written by another
process while a gate reads it. `verify-scan.ps1` judges a report by timestamp against a marker (correct for its job —
`07` records it rejecting a stale seed), but nothing in this repo's tools re-reads a file that is *open for writing*.
`dashboard.html` is modified-uncommitted in the working tree right now, written by `tools/worker-dashboard.ps1`, and any
gate over it would read whatever half of it existed at that moment.

- **Which file changes:** none today — this is a rule for instruments we write next, and the one-line form is *"a sensor
  that follows a writer must read until two consecutive reads agree, with a deadline."*
- **Cost:** none to record; a re-read helper is ~10 lines if a gate ever needs it.

## 5. `kunchenguid/no-mistakes` #1742 (2026-11-08T06:36Z): custody repaired at startup — and we only repair our own name

Latest commit **`1cde687d` "fix: recover branch custody after interrupted CI (port of #1570)"**, 2026-11-08T06:36:22Z, inside
this scan's window. Its body (read today) is a merge carrying one behaviour change:

- *"the startup repair of terminal rows left with `push_active = 1`"*
- *"`push_active = 0` in the `ci_monitor_interrupted` recovery update"*
- *"`GIT_NO_LAZY_FETCH=0` keep-local fetches from the invoking worktree"*

The shape is: **ownership is a field on a durable row, the daemon repairs rows whose owner died before it does anything
else, and the recovery statement clears the marker as well as the status.** Its own follow-up note names the residual
defect honestly: a newer terminal status (`handed_off`) is *"not include[d]"* in the startup repair's explicit list.

Our driver is the same design one step short. `C:/Users/kevin/iimage/scripts/run-plan.ps1:183` `Release-Claims` says:

> *"A worker that exits - finished, crashed or refused - must hand back anything it claimed … That is exactly what happened
> to two claims on 2026-11-07: the workers exited and left `gate-the-python-checks` and `prove-omp-cwd` claimed by dead
> pids."*

and line 537 calls it at startup — but with `$Worker`, so it releases **only claims carrying this driver's own name**. The
ledger records `owner` as a display name (`Add-Member -NotePropertyName owner`), there is no pid, no process liveness check
anywhere in the file, and a *peer* worker's death is therefore invisible forever. `docs/PARALLEL-WORKERS.md:54` already
carries the neighbouring gap: *"merge lock not yet implemented in `run-plan.ps1` — the single highest-risk gap before more
than one worker runs."*

This is the `AGENTS.md` rule biting our own code: **ids for entities, names for display.** Ownership custody is an entity
question (which process holds this task, is it alive?) answered with a display name.

**Does it apply here?** Yes — one repair pass at driver start over *all* running rows whose owner is not live, plus a pid
and boot id beside `owner` so liveness is decidable. That is independent of, and cheaper than, the merge lock.

- **Which file changes:** `run-plan.ps1` (`Claim-Task` writes `ownerPid`/`ownerBoot`; a `Repair-Claims` pass supersedes the
  name-scoped release), `docs/PARALLEL-WORKERS.md` (D2 row).
- **Instrument + cost:** start the driver twice with a ledger row marked running for a pid that no longer exists; the
  second run must reclaim it and say so. Read-only fixture, no inference.

## 6. `EveryInc/compound-engineering-plugin` v3.37.0 (2026-11-08T06:07Z): three PRs, three eval tables, one rejected sentence

`07` §11 recorded "no release after v3.36.1". Superseded: **`compound-engineering-v3.37.0`, published
2026-11-08T06:07:16Z**, eight commits since 2026-11-07. The three PR bodies read today are the best worked examples I have
seen of *changing a skill and proving the change*.

**#2027 (2026-11-07T06:02Z) — the reviewer now catches races between lifecycle-state writers.** The trigger: when a diff
adds or changes a write of a lifecycle state, find every writer of that state repo-wide, tabulate what each reads/checks/
leaves, and test transitions against repeated events, stale writers, and read-to-write changes. Measured on frozen
fixtures, blind-graded, three fixtures x controls:

| Fixture | Codex before | Codex after | Claude before | Claude after |
|---|---|---|---|---|
| Stale recovery clears a newer claim | 0/3 | 5/5 | 0/3 | 0/2 |
| Failure pause ignores a reset | 2/3 | 5/5 | 0/3 | 0/2 |
| Cron claim ignores a pause | 0/3 | 0/3 | 0/3 | 0/2 |

Cost: *"Claude 43s -> 57s, output tokens 3.1k -> 4.1k … Codex is flat"* on the no-state controls; +8 s and +17% tokens on
the state fixtures. No false positives on the fix PR or five controls. Two variants **rejected with numbers**: a narrower
trigger reduced neither cost nor misses; *"A sentence telling the reviewer to cover every state the diff writes left Claude
at 0/9 and cost slightly more."*

**#2023 (2026-11-07T00:30Z) — co-change evidence.** Four things a standalone simplify run now does: a bundled script counts
file pairs that change in the same commits (skipping rename/formatting megacommits) and import direction from rarely- to
often-changed files; findings are grouped under the change that removes them; a **reachability rule** (*"a reviewer may
call copies that disagree a defect only after finding where a real input reaches the difference"*) because *"without that
sentence, every Claude run on the real repository reported the same false defect"*; and every export keeps its signature,
with an early failure recorded — *"Claude moved the quiet-hours check out of the exported channel functions. The tests
passed, but a direct caller of `sendEmail` would have lost the check."*

**#2033 (2026-11-08T06:02Z) — a config template that knows it is stale.** A version line (`# ce-config-template-version: 1`)
pinned by hash in a test fixture, a registry of retired settings with the pointer to their replacement, a script that does
the mechanical part and an agent that does the judgement, and `verify`/`apply` that *"re-read both files from disk and
refuse any difference those decisions don't explain"*. Guards tested to fail when disabled. Behavioural eval across three
hosts with a before/after table; one host still failed one scenario and it is recorded as a failure.

**#2024 (2026-11-07T00:33Z)** is the honest-policy counterweight: reserve adversarial passes for material risk, *"This is a
policy choice about where to spend review effort, not a claim that the new model or an additional adversarial pass has
proven superior detection."*

**Does it apply here?** Yes, twice. (a) `07` item 5 wanted an eval cell; CE is now publishing them as **repo files**
(`tests/skill-eval-cell/packs/*.md`) with pre/post arms, controls, and rejected variants — that is the template to copy,
including the part where a losing variant is written down. (b) #2033 is the *stale-vendor* problem from `07` §2 in general
form: a version line the tool checks, not a layout diff.

- **Which files change:** nothing here today; the template would be `docs/EVAL-CELL.md` beside `run-plan.ps1`. Our vendor
  drift (`~/.omp/vendor/anthropic-skills` at `683bc88e`, licence text still *"© 2025 Anthropic, PBC. All rights
  reserved."* and `license: Proprietary…`, re-measured today) is the same defect #2033 fixes upstream.
- **Instrument + cost:** the CE eval-cell shape costs a session per arm; the stale-vendor check costs a `rev-parse` and a
  four-line diff, no inference.

## 7. `cursor/plugins` (pushed 2026-11-07T04:41Z): the plugin marketplace as the competing extension point

Standing question 1 — *"is there a hook/plugin model we should adopt, or are skills the right extension point?"* — now has a
readable answer at scale. The repository is Cursor's plugin registry: one directory per plugin with
`.cursor-plugin/plugin.json`, and a README table of **~130 plugins**, of which the first-party developer-tools block is the
harness-relevant part:

| plugin | what it claims, verbatim from the README |
|---|---|
| `ralph-loop` | *"Iterative self-referential AI loops using the Ralph Wiggum technique"* |
| `orchestrate` | *"Fan large tasks out across parallel cloud agents with planners, workers, verifiers, and structured handoffs"* |
| `agent-compatibility` | *"CLI-backed repo compatibility scans plus agents that audit startup, validation, and docs against reality"* |
| `cli-for-agent` | *"Patterns for designing CLIs that coding agents can run reliably: flags, help with examples, pipelines, errors, idempotency, dry-run"* |
| `advisor` | *"Consult a stronger model before major decisions, when stuck, and before declaring done"* |
| `pstack` (Lauren Tan) | *"if you want to go fast, go deep first … rigorous agent workflows you can parallelize with confidence"* — the queue's `pstack` row, reachable here |
| `thermos` | branch review with *"parallel subagents, thermos orchestration"* |
| `continual-learning` | *"Incremental transcript-driven memory updates for AGENTS.md using high-signal bullet points only"* |

The rest is integrations (Google, Salesforce, Xero, ad platforms): distribution, not capability.

**Does it apply here?** As a *settled* answer rather than a new option. The marketplace buys discovery and a manifest; it
does not add an extension point omp lacks — `omp read omp://hooks.md` and `omp://extensions.md` (read 2026-11-07) already
give us lifecycle hooks, and `omp plugin list` was empty. The one idea worth taking is a **row**, not a plugin:
`advisor`'s trigger list — *"before major decisions, when stuck, and before declaring done"* — is the only published
formulation I have seen of *when* to escalate to the strong tier, and our `slow` role (`deepseek-v4-pro`) has no stated
trigger at all.

- **Which file changes:** `C:/Users/kevin/.omp/agent/AGENTS.md` (a one-line escalation trigger beside the model-roles
  paragraph) if we adopt it; no code.
- **Cost:** a policy sentence; the cost it changes is the pro tier's usage, currently governed by habit.

## 8. Armin Ronacher, "What is Codemode", 2026-10-06: brains and hands are two systems

Dated post, read today (his most recent is 2026-10-29, Qwen3-TTS — not harness). The row's question was *how does he keep
agent output checkable?* The answer he actually gives:

- **Split the harness from where the code runs.** *"The first is the brain, the harness: it runs on one machine. It's
  trusted. The second … where the tools are executing: the hands."* The consequence is stated as the reason for the split:
  *"they are running on different file systems and they have different levels of trust … if you for instance use a
  sandboxing solution like Gondolin your bash stuff will be sandboxed just fine, but the harness itself will not be."*
- **Bash cannot compose what is not a program.** `read`/`view_image` must be harness tools because the payload enters the
  protocol; subagents likewise. *"The most obvious example here is `read` or `view_image`. If a multimodal model needs to
  read an image, it cannot use `cat` for that."*
- **Code as the composition layer, in the harness's own sandbox.** Codemode runs in QuickJS/WASM with *"no network, no file
  system, no timers, limited RAM. The only way is to call more tools."* Its payoff is checkable in two ways he names: big
  outputs arrive *structurally* instead of truncated to *"the trailing 2000 lines"*, and *"Codemode also allows you to throw
  state into the transcript"* via `store()`.
- **Concurrency is the harness's job, not the prompt's:** *"`Promise.all` here is fine, because Pi limits the total number
  of concurrent tool executions itself to four and maintains a queue for the rest."*

**Does it apply here?** Mostly as vocabulary plus one concrete gap. Our driver's evidence is *files* — `plan-dispatch.log`,
the task log, `PLAN.json` — and our agent reads them as text through `grep`/`read`, while the harness knows their structure.
The overflow rule is the sharper one: if a tool's output is truncated to a window, *the window is the only thing checked*,
and the rest lives in a file nobody reads. `artifact://` already gives us the file; we have no rule saying the summary is a
pointer rather than the evidence.

- **Which file changes:** `skill://lab-evidence-discipline` (one line: quote the artifact, not the truncated view). Writes
  outside this repo are tasks.
- **Cost:** none to record; it is a reading rule like `README.md` rule 6.

## 9. Husain and Shankar, via Lenny's Newsletter, 2026-09-22: error discovery before metrics — and agents are bad at the part we would automate

The PM row's question was *what AI-workflow metrics PMs actually trust?* The read (free preview only; the post is paid)
answers it by refusing the question's premise. Hamel Husain and Shreya Shankar, *"Advanced evals: How to find (and fix)
hidden AI failures in your product"*, 2026-09-22:

- **The stage everyone skips is error discovery, not metric definition.** *"most teams skip the first stage of error
  discovery and jump straight to writing metrics … if you write metrics too early, you end up making too many assumptions
  about what's important."* Their strong claim: *"if you only have time for one part of the eval process, you should
  prioritize it."*
- **Why: criteria drift.** *"This process, where reviewing examples changes your definition of good, is called criteria
  drift."* Reviewing traces changes the standard, so an agent handed traces first optimises to the old standard.
- **Their measured split, which is the finding that matters to us** — 100 production traces of one AI product: *"Agents
  missed issues requiring product judgment and context outside the trace … Agents are good at catching failures that are
  obvious inside a trace, like answers that are contradicted by tool output … Agents also find issues that humans miss, but
  they introduce noise by flagging good responses as failures."*
- **Process numbers:** annotate 10 traces yourself before accepting agent suggestions (a safeguard against automation
  bias), aim for 100, annotate *"the first upstream error"* only, *"100 traces to make sure you aren't quitting too early."*
- **The artefact:** an `evals-skills` plugin, `npx skills add https://github.com/ai-evals-course/evals-skills` — nine
  skills with a **router** entry point (`evals-start` routes to `eval-audit` or `error-discovery`), `error-discovery`
  building a per-dataset single-file HTML review app with *"no dependencies"*, and `validate-evaluator` calibrating judges
  against human labels with *"data splits, TPR/TNR, and bias correction"*. Repository metadata read today: pushed
  **2026-10-24T19:45Z**, commits to **2026-09-24T18:21Z**, 9 skill directories, MIT-ish (LICENSE present).
- **Value vocabulary for the PM axis:** they cite Shopify's eval-guided builder at *"2.2 times faster and 68% cheaper"*,
  Cursor's routing at *"reducing costs by 41%"*, Ramp *"35% to 83%"* precision, Harvey *"nearly doubling"* its quality
  score. All four are **deltas on one workflow**, not dashboard metrics — which is the same conclusion `07` §8 reached from
  the other direction (a calculator over outcomes, not a borrowed vocabulary).

**Does it apply here?** Yes, and it names what `06c`'s missing eval was missing: our usage log records implicit
feedback and **no metric is defined on it** — and this says the metric is the *second* step anyway. The first step is
somebody annotating ten of our own sessions by hand, in the categories they name (tool-output contradictions are the ones
an agent finds; "the expensive-but-plausible answer" is the one it misses).

- **Which file changes:** a process note in `README.md`'s next report or `docs/`; the traces already exist as session
  files under `~/.omp`. `error-discovery`'s review app is a *dependency* we would install, so it is a task, not a scan action.
- **Cost:** operator time for 10 annotations about a 30-minute workflow by their numbers; no inference, no install now.

## 10. Ranked shortlist (7)

1. **Make the protocol gate able to fail** (§1) — **done in this scan**: exit codes and parsed JSON instead of the last
   line, a known-bad fixture the gate must see rejected, a dated baseline of the 2 accepted errors, and a checker that
   fails on an absent root or an empty scan. Three measured arms, before and after, in §1. *What remains here:* the two
   accepted violations are Anthropic's text at pin `683bc88e`; clearing them is the pin move to `2c5958e` plus an upstream
   edit (`07` item 1, still not done — §11).
2. **Repair custody for *all* dead owners at driver start, not just our own name** (§5). `run-plan.ps1` releases claims
   scoped to `$Worker` at line 537 and stores `owner` as a display name; a peer's death is invisible and the task stays
   `running` forever holding its files. no-mistakes shipped the general form on 2026-11-08. *Why second:* it is the third
   recorded instance of this failure on our own repos and it needs no inference to test.
3. **Copy CE's eval-cell template, including the rejected variants** (§6). `tests/skill-eval-cell/packs/*.md`: pre/post
   arms, controls, blind grading, a before/after table, and deliberately-not-taken variants recorded with their numbers.
   *Why third:* it is the instrument every other measurement in this report needs, and the template is free.
4. **Re-assert the task brief after compaction** (`07` item 7, still unmeasured). Now framed by §3: the failure is a tidy
   early stop, and the mechanism that prevents it is a marker the worker must publish before it may end. *Why fourth:* one
   session file answers it, and a compacted session already exists.
5. **A completion gate at the turn level** (§3). The driver already treats silence as failure; the session does not. The
   cheapest surface is `before_agent_start` returning a message naming the required markers, or a hook that refuses the
   final turn. *Why fifth:* it needs the item above to be worth measuring.
6. **Run error discovery on our own traces before defining any metric** (§9). Ten sessions, annotated by hand in the
   categories Husain and Shankar measured, then the missing `06c` metric is defined on evidence rather than taste. *Why
   sixth:* operator time only, and it is the honest answer to "value" that our harness has never had.
7. **Give the strong tier a stated trigger** (§7). `advisor`'s list — *before major decisions, when stuck, before declaring
   done* — is the only published formulation; our `slow` role currently escalates by habit. *Why last:* a sentence in
   `AGENTS.md`, and its effect is spend, not correctness.

**Deferred, deliberately:** installing `evals-skills` or any Cursor plugin (both would change the harness mid-scan);
measuring a skill's marginal gain (item 3 first, then one lab slot); adopting gstack wholesale (84 skills, Bun + a browser
stack, and this box runs one workload at a time).

## 11. Checked and nothing moved

- **`anthropics/skills`** — still 4 commits ahead of our pin; `2c5958e` (2026-11-06) is the latest. **Yesterday's
  shortlist item 1 was not done:** re-measured today, `~/.omp/vendor/anthropic-skills` is at **`683bc88e`**, `docx/LICENSE.txt`
  still opens *"© 2025 Anthropic, PBC. All rights reserved."* and `docx/SKILL.md` still says
  `license: Proprietary. LICENSE.txt has complete terms`. The `AGENTS.md` licensing paragraph remains false.
- **`addyosmani/agent-skills`** — latest commit **`301b02b1` (2026-11-01)**; the 803-commits-behind figure from `06b` is
  not re-counted (it needs a clone) and nothing contradicts it.
- **`obra/superpowers`** — latest **`22f0b463` (2026-11-03)**; no movement, still unregistered here.
- **`mattpocock/skills`** — latest **`4ae2317d` (2026-10-31)**; nothing since.
- **`dsifry/harnesseval`** — latest **`fc46fb01` (2026-10-27)**; no new work.
- **`prime-radiant-inc/superpowers-evals`** — latest **`e64684cd` (2026-09-12)**; nothing since `07` §4.
- **`agentskills.io` specification** — re-read today via its markdown alternate (`specification.md`): identical rules, still
  **undated**, no changelog link. One detail worth noting for §1: the spec's `name` rule explicitly forbids consecutive
  hyphens, and our checker's `NAME_RE = ^[a-z0-9]+(-[a-z0-9]+)*$` does enforce it — the checker is right about naming and
  wrong only about its own coverage.
- **`inspect_ai`** — busy but only dependency bumps today (`887f0043`, `2026-11-08T14:44Z`, "bump the python-packages
  group"); still installed in WSL, still never read. A matrix runner we would reuse; no reason to read it before we have
  cells to run.
- **`prime-radiant-inc/smevals`** — dormant since **2026-08-11T20:51Z**; not read beyond Willison's 2026-07-31 entry.
- **`multica-ai/andrej-karpathy-skills`** — dormant since **2026-04-20**, last commit a README sync. Marked dormant; the
  queue row's "control for does size predict usefulness" is answerable without it, and reading a single `CLAUDE.md` would
  not change a gate.
- **`affaan-m/ECC`** and **`georgewangyu/GeorgeCodingAgent`** — checked for activity only, not read: ECC last push
  **2026-11-06T21:21Z** (CI/release plumbing, 299k stars), GeorgeCodingAgent **2026-11-04T19:03Z**, 7 stars, last commits are
  CI chores. Both stay queued.
- **`omp` 18.16.0** — unchanged; no plugin installed (`omp plugin list` empty as of 2026-11-07). No marketplace drift to
  report, and no self-update hazard of the kind gstack's changelog spends a page on (its updater moving a checkout under a
  live run) because nothing here auto-updates.
- **gstack's cited eval report** — `garrytan/gstack-evals` returns 404 unauthenticated: the §2 numbers are the changelog's
  words about a report I could not read. Recorded as a source limit, not a finding.

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack` | read — v1.98.0.0 (2026-11-07), 84 skill/lane directories, MIT; `/plan-eng-review` and `/investigate` **retired** on evals (7.1x cost; +2.8 points inside a CI that could not detect 10), the Stop-hook completion gate, and the transcript-flush race |
| `cursor/plugins` → `pstack` | read — ~130 plugins, manifest per directory; `ralph-loop`, `orchestrate`, `agent-compatibility`, `cli-for-agent`, `advisor`, `pstack`. Hook/plugin model exists at scale; skills stay our extension point (standing question 1) |
| `ai-evals-course/evals-skills` | **new** — 9 skills with an `evals-start` router, `error-discovery` builds a dependency-free review app; pushed 2026-10-24, commits to 2026-09-24 |
| `lucumr.pocoo.org` (Ronacher) | read — "What is Codemode" (2026-10-06): brains vs hands, code as the composition layer, truncation-window limit |
| `lennysnewsletter.com` (Husain & Shankar) | read, free preview — "Advanced evals" (2026-09-22): error discovery before metrics, criteria drift, agents miss judgment and add noise, 10-then-100 traces |
| `anthropics/skills` | re-checked — still 4 commits ahead; our vendor pin still `683bc88e` with the proprietary licence text |
| `EveryInc/compound-engineering-plugin` | **moved** — v3.37.0 (2026-11-08T06:07Z); #2027/#2023/#2033 eval tables read |
| `kunchenguid/no-mistakes` | **moved** — `1cde687d` (2026-11-08T06:36Z), startup custody repair |

## 13. Dated correction, appended 2026-11-10 (claims above unchanged)

`garrytan/gstack-evals`, the report §2 cited as unreadable, is **public as of 2026-11-10** (created
2026-10-27T22:59Z, `private: false`, read first-hand in `HARNESS-NEWS-2026-11-10.md` §1–§2). §2's sentence
*"gstack **retires skills on evidence**"* is not what that evidence says. The numbers in §2 are unaffected;
the verdicts attached to them are superseded.

**`/plan-eng-review`.** The seeded-flaw panel that §2 quoted as *"plain Opus 5.5 found planted flaws 15/16"*
ran **no gstack arm**: `docs/all-results.md` says *"No gstack setup ran, so no skill effect was measured"*,
and its corrections section says *"**Neither are plan-eng-review and plan-devex-review.** The planted-flaw
panel ran no gstack setup, so it measured no skill effect, and the skills' main aims are untested."* The
admission run (`wiki/board/2026-11-06-geva-364-g-admission-results`, `status: superseded`) found no headroom
at all — plain Opus solved **22 of 22** valid trials against a 20–80% band — and exposure was **0 of 18**, so
the skill reads *untested*, with `CUT-CANDIDATE` an R48 routing *"sent to the project owner, decision
pending"* that the 2026-11-09 corrections have since withdrawn. **The 7.1x cost is confirmed word for word**
(*"Told sessions cost 7.1 times a none session for plan-eng-review and 19.7 times for autoplan"*).

**`/investigate`.** The page §2 could not read, `wiki/board/2026-11-07-geva-380-r3c-results.md`
(`status: done`), prints the same figures §2 quoted — none 47.2% (170/360), told 50.0% (180/360), **+2.8
points [−5.8, +11.4]**, MDD 10, 18 tasks x 20 replicates, exposure **99.4%** — and then says *"The frozen
rule reads FIX-METHOD (power) … **It is not a CUT-CANDIDATE**."*

So the accurate statement is: gstack **retired two skills whose own frozen decision rules did not classify
either as a cut**, while the changelog said "cut". §2's figures stand; §2's *"retires skills on evidence"*
does not, and neither does §11's `garrytan/gstack` row repeating the word. The transferable lesson is the
one `HARNESS-NEWS-2026-11-09.md` §1 states at the skill level — *a policy that fires correctly but silently
is indistinguishable from a bug* — and it argues for §10 item 1's mechanism, now read in full: a merged
result never changes; a correction ships as a new file whose `status` supersedes the old, and an index
carries the current reading.
