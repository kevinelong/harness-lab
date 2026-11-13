# harness-lab

A daily, reading-only research scan about **custom harnesses and development workflows** — the layer above the model: agent
skill packs, plugin systems, task runners, spec-to-code pipelines, evaluation harnesses, and the unattended-loop patterns we
build on this box. It exists because that work is moving weekly and none of it is in a changelog we follow.

It is the sibling of `local-llm-lab`'s nightly news scan: same shape (one non-interactive `omp` run, `--thinking high`, one
report per day, dated claims with sources), different subject.

## What it produces

- `HARNESS-NEWS-<YYYY-MM-DD>.md` — one per day: what moved, each claim with a source and a date, whether it applies to *our*
  harnesses (OMP skills, the vendored skill packs, `agent-plan-loop`, `image-models` gates, the lab's measurement harness),
  what an existing instrument would test it, what the test costs, and a ranked shortlist.
- `SOURCES.md` — the standing seed list of *artefacts*, each entry with when it was last checked and what was found, so the scan
  does not re-read the same README every day.
- `PEOPLE.md` — the same for *people*: engineering practitioners on harness craft, and product-management voices on whether a
  workflow earns its keep. Two people read per scan, each row carrying the question the read must answer.
- `ai-posts-2026-11/` — captured screenshots of AI/ML material from 2026-10-02 to 2026-11-12, each with an OCR sidecar
  (transcription, notes, links, branches) and a `TLDR.md` index. Eight of 56 captures qualified; coverage and what was
  excluded are stated in the TLDR rather than implied.

## Rules the scan runs under

1. **Reading only.** No installs, no clones, no builds, no runs of third-party code, no inference, no benchmarks. Fetching a
   README or a release page is reading; `npm i` is not.
2. **Every claim dated.** A repo that exists is not news; a commit, a release, a benchmark number or a changed claim is.
3. **Names that cost us.** If an item implies changing our harness, say which file and what it would break.
4. **Never `git add -A`.** Stage paths by name. The scan may commit only: `HARNESS-NEWS-<date>.md`; the queues it read
   (`SOURCES.md`, `PEOPLE.md`) and this README's index; a **dated correction appended** to an earlier report (never a rewrite of
   its claims); and `tools/*` when an instrument it uses was wrong. Anything else in the working tree — `dashboard.html` today —
   belongs to another writer and is left alone.
5. **No invented sources.** If a page cannot be read, it says so instead of paraphrasing what it imagines is there.
6. **Quote the report, not the README that summarises it** — and quote the report's revision date. Learned 2026-11-07: `06d`'s
   headline about `dsifry/harnesseval` was its README's August matrix, while the September report (corrected 2026-09-18 and
   2026-10-26) reports the same eval with the opposite conclusion. A summary has its own staleness, and a scan that reads
   only the summary cannot see it.
7. **A checker must catch one known-bad case.** An instrument that has never been shown a violation reads green when it is
   merely unparsed. Learned 2026-11-07: `tools/check-skills-spec.py` reported clean on the one `description` violation we had
   already measured by hand, because a YAML block scalar parsed as 2 characters.

The gate those rules are enforced by is `tools/protocol-check.ps1`, run after every scan. It judges the spec checker's
**exit code and parsed JSON**, never its last line, and it runs the checker against `tools/fixtures/bad-skills/` on every
run — the known-bad case it must reject. Known, recorded findings live in `tools/spec-baseline.txt` as
`<exact error> | <date and reason>`: anything not listed fails the gate, anything listed is reported as accepted, and an
entry that stops reproducing is announced as a `note` so a regression cannot be absorbed silently. Adding a line is a
decision with a date, not a mute. (Both the baseline and the fixture exist because the gate, as first written on
2026-11-08, printed `ok` and exited 0 over a checker that exited 1 — `HARNESS-NEWS-2026-11-08.md` §1.)

## Running it

```bat
tools\daily-harness-scan.cmd            :: the real scan, as the scheduled task runs it
tools\daily-harness-scan.cmd SCAN-OK    :: exercises the mechanism without scanning
```

Log: `%TEMP%\daily-harness-scan.log`. Scheduled task: **`omp daily harness scan`**, daily 07:45, `StartWhenAvailable` on (a missed
07:45 fires at the next chance), logon type InteractiveToken (no run while nobody is logged on), enabled, next run 2026-11-06 07:45.

**Mechanism, tested 2026-11-06** (`daily-harness-scan.cmd SCAN-OK`): `SCAN-OK` reached `omp` as the entire prompt with `--cwd`
harness-lab, the log got its start line and `verify-scan.ps1` was correctly skipped (`RUNVERIFY=0`); nothing was scanned and no
report was written. The long prompt also survives cmd quoting — measured, not assumed: the 1161-character `PROMPT` value reaches
the child as **one** argument of 1161 characters, so `<YYYY-MM-DD>` and the parentheses in it are not eaten as redirection. The
wrapper was then stopped before its real prompt ran; the first real scan is the 2026-11-06 07:45 task.

**Scope, fixed 2026-11-06:** the prompt used to say "never touch `C:\Users\kevin\ai_bench`", which would have forbidden reading
`ai_bench\image-models-20261020` — the measurement-gates surface the report is supposed to compare against. It now confines
`*writes* to this repo and allows reads under `ai_bench` and `local-llm-lab`.

**Two instances cannot share the log.** The live wrapper holds `%TEMP%\daily-harness-scan.log` open for the whole run, so a manual
run started while one is live prints `The process cannot access the file because it is being used by another process` and cmd
skips the command it was redirecting — the logged start line stands, the omp call does not happen, and the wrapper exits 1. Test
runs therefore use their own log file. A stale-same-day report does not mask a failure: `verify-scan.ps1` only accepts a file
whose timestamp is after the run's own marker, so the seed `HARNESS-NEWS-2026-11-06.md` was correctly rejected as "no report
written after 05:07:55".

## Reports

| date | headline |
|---|---|
| 2026-11-06 | seeded from the skill-pack comparison video: 11 repos, none read yet |
| 2026-11-06b | `addyosmani/agent-skills` is our own vendored pack: **803 commits** and 23 skill files behind the pin |
| 2026-11-06c | the PM lens names the eval we lack: our usage log records implicit feedback and no metric is defined on it |
| 2026-11-06d | `dsifry/harnesseval` already ran the harness-vs-harness eval: heavy frameworks buy hidden-gold coverage at 7–9x cost and 4–7x hallucination; a single engineered prompt wins recall-per-dollar. Same scan: `compound-engineering-plugin` ships a native **omp** target and documents our harness, `anthropics/skills` is 3 commits past our pin, and the published Agent Skills spec catches us in 3 measured violations (one `description` at 1074 chars, a 605-line body, a `template/` whose name breaks the rule it documents)  **Corrected 2026-11-07: those figures are the README's August matrix; the September report says otherwise — see the row below and the correction appended to `06d`.** |
| 2026-11-07 | **`06d`'s headline was `harnesseval`'s README, not its report**: 39/42 recall gains at 3–5× dollars, not "7–9× cost, H1 refuted". Same scan: the four Office skills are **Apache 2.0** as of 2026-11-06 (`AGENTS.md`'s redistribution rule is now false), `superpowers` v7.0.2 names the post-compaction bootstrap our harness gets for free, `no-mistakes` has the classified-findings gate we lack, and our own spec checker was silently missing the violation it existed to catch |
| 2026-11-08 | **our protocol gate cannot fail**: it prints `ok` and exits 0 over a spec check that exits 1, and the checker reports `errors=0` when pointed at a tree that does not exist — measured, both. Same scan: `gstack` 1.98.0.0 **retired `/plan-eng-review` and `/investigate` on evals** (7.1× cost; +2.8 points inside a CI that could not detect 10) and gates the final turn on per-phase markers; Compound Engineering v3.37.0 published three eval cells with controls and recorded rejected variants; `no-mistakes` repairs custody left by a dead process at startup, which our driver only does for its own name; `cursor/plugins` settles standing question 1 (skills stay the extension point); Husain/Shankar say the metric is step two, error discovery is step one. **Corrected 2026-11-10: the report behind those two "cuts" became readable and says otherwise — the planted-flaw panel ran no gstack arm, and `/investigate`'s own page reads "It is not a CUT-CANDIDATE"; see the row below and §13 of that report.** |
| 2026-11-09 | **a 45-run audit of one skill** (CE #2039): zero wrong root causes, every failure at an edge — 5 silent missing returns, 5 truncated batched reads, and a prompt fix "verified" by a text-presence test that measured 60% of it; the replacement check reports *"the behavioral check didn't run"* when it cannot, and `swift-ios` was deleted on a three-arm ablation with false-positive columns. Same scan: gstack repaired **seven checks that failed on correct work or raced their neighbours** and stopped a collector counting a severity word inside `NO FINDINGS` as a finding; `omp` is **18.18.3** and `turn_end` has no return shape, so `08`'s turn-level gate is **not expressible** — enforcement stays in the ledger; `npx skills` owns the lock-file shape our vendor pins lack. **Ours, measured and fixed:** the gate told the operator to delete baseline entries that were still correct whenever `-SpecRoot` was used — the arm that proves the gate can fail |
| 2026-11-10 | **`garrytan/gstack-evals` became readable, and its own pages retract how gstack decides to retire a skill**: `/plan-eng-review`'s planted-flaw panel ran **no gstack arm** (*"no skill effect was measured"*) and its admission run read FIX-METHOD (saturation) at **0 of 18** exposure, while `/investigate`'s page says *"**It is not a CUT-CANDIDATE**"* — the 7.1× cost and +2.8 points [−5.8, +11.4] are confirmed, the verdicts were not; correction appended to `08`. Same scan: the scorecard's transferable result is that **installed skills do not run** — *"0 opens in 363 trials"* without a push, and the one measured gain (+22.6 points) fires *after* a hook blocks the agent; a claim check walked **437 numbers (384 matched, 8 wrong, 45 printed by no step)** and drove a superseding-pages mechanism rather than an edit; CE **v3.37.1** ships three omp-facing fixes — `omp` sets `CLAUDECODE=1` for any model so a cross-model pass silently skipped (*"a six-lens review shipped without its independent lens"*), `omp install --dry-run --json` changed shape at 18.18 while CI *skipped* the test that would have caught it, and the subagent brief must carry user limits, a hold-don't-route-around stop rule and a report of refusals; gstack **v1.99.0.0** fixed a phase guard that killed a run on a paraphrased summary and added exit 3 `ARCHIVE_PR_STATE_UNKNOWN`, then merged `PREGATE_INCOMPLETE` (a `--stage tests` rerun verified `ok` with the secret still in HEAD) and *"verify origin, not the tree"*; **Harness-Bench** (arXiv 2605.27922) says capability belongs at the **model-harness configuration** level |
| 2026-11-11 | **a published eval found its own task images leaking the answer through git**: `gstack-evals` #330 — *"144 of 345 task images keep refs past the task's starting commit, so `git log --all` and `git show` can print the fix"* (**68 of 400** sessions for one model, **0 of 2,394** for a frontier one), and Terminal-Bench 2's fix-code-vulnerability image *"keeps the fix in HEAD and deletes it from the working tree, so `git diff` prints it"* (**113 of 153** sessions saw it, **all 153 passed**); every affected post was re-read under the same frozen analysis — *"No verdict moves"*, with two numbers honestly downgraded. Same scan: its plan-eng-review stage 1 reads **FLOOR** (8.7% [0.7, 19.1], 16 changes, admission line 0.10, judge kappa 0.949) on **task fit**, one day after saturation stopped the same eval; CE **#2059** shows an interrupt read as a lost exit launching a second suite pass *"as if tests had failed"* — our `run-plan.ps1` still collapses every non-zero exit into `"session exited N"` — and **#2056** shows ownership recorded *after* a write leaving files that *"never updated again"*; `npx skills` **v1.8.0** ships the lock we lack (`computedHash` lock v2, restore with no source, keep restoring past a failed entry, report lock write failures); the **Agent Hooks Protocol** draft delivers `turn.finish.before` as `hooks/observe` (*"Observations do not make decisions"*), so omp's shapeless `turn_end` is where the ecosystem's own vocabulary sits; `omp` is **18.18.8**, five patches past this box's last pin |
| 2026-11-12 | **three of four eval stages stopped for *supply*, not effect, and one stop is a measurement-method error**: `gstack-evals` #334 — the planning probe counted **21** gradeable changes *outside* the grading sandbox and the sandbox the preregistration froze admitted **2 of 51** against 16 needed (*"screen candidate units inside the exact sandbox you freeze, before you fix a sample size"*), with **$0** of model spend and two harness bugs recorded, one of them a leak gate that *"crashed on large changes"* because every needle went to `git grep` as its own argument; #333 — **0 of 62** screened draws gave a usable answer key because the free screen passed **94%** of them (*"a screen that passes almost all draws saves the paid steps no work"*); #329 — the containment baseline moved out of a file *"the agent could edit or delete to hide a filter it planted"*, and a halt is now recorded as `halt_stop` with **exit 2** instead of every stage marked completed. Same scan: gstack's lander must accept **each gate disposition by id** and writes `gate_dispositions: []` when none applies; CE **v3.38.0** ships `ce-retro` (*"Proposing nothing is a complete result"*); `inspect` writes `EvalLog.total_samples` on error and cancel; **Anthropic's Agent Skills specification moved to the Linux Foundation's AAIF** (2026-11-11) while the spec page itself has not changed since **2026-08-04**; and the Reforge framing gives the eval cell its four sections — Outcome, **Trajectory**, Governance, Experience |
| 2026-11-13 | **a decision router made a frontier agent cost 29.7% more, and the same-day correction proved caching was not the reason *by taking caching away from every arm***: `gstack-evals` #337 — Jev→particle-1 routing raised the bill **+29.7%** on Opus 5.5 (19.8–40.4) and **+18.8%** on Sol (9.2–28.9) over 279 paired SWE-rebench issues, success +1.1 pts with intervals spanning zero and 1.8×/2.0× wall time, while Jev itself was well calibrated (ECE 0.041, 99% right at confidence ≥0.9); #339 — an independent rerun reproduced every interval and narrowed three explanations: the plain agent was cheapest *only among Opus- and Sol-led setups*, caching priced away **grows** the loss to 37.8%/27.5% (so it is not the cause), and **84%** of Opus's extra spend was **2.4 more main-model calls a session**, not decider calls. Same scan: #340's base filter **900 s → 2 s** on 82 MB/20,000 files/1,661 names (`cat-file --batch` into `grep -f`), the third appearance of the bulk-input class this week; #336 corrected the leak counts (**108–110 of 345**, not 144; *"Opus's zero mostly means it didn't look"*); `vercel-labs/skills` #2735 — a lock of `ref` + hash *"had nothing … to fetch the old version with"*, so it now pins the **commit**, and #2722 renames skills because a second install silently replaces the first — **measured here: our 60 vendored skills contain exactly one duplicate name, `test-driven-development` ×2 (398 vs 330 lines, different content), inert only because `superpowers` is unregistered**; inspect #6528 gives a score the third state (`excluded`/`zeroed`) and #6112 shows a silent `None` that a log rewrite made permanent; `martinfowler.com` (Vaccari, 2026-11-11) is the third source in three days saying a contract the agent can edit is not a contract, with a Yes/Yes/No change-expectation table; `omp` is **18.19.0** and `turn_end` still has no return shape |
