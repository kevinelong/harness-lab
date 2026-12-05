# HARNESS-NEWS-2026-12-05 — a review harness caught +13.5 points more real bugs and got no verdict, because 25 of its 48 "clean" control PRs held real bugs

**Scanned 2026-12-05**, window = `2026-12-04T16:15Z` -> `2026-12-05T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `vercel-labs/skills`, `EveryInc/compound-engineering-plugin`,
`kunchenguid/no-mistakes`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `mattpocock/skills`,
`cursor/plugins`, `amd/gaia`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`; `curl` over `martinfowler.com/feed.atom`, `tidyfirst.substack.com/feed`,
`newsletter.kentbeck.com/api/v1/posts/human-needs-genie-needs` and `agentskills.io/specification.md`; `omp --version`;
`cd` + `git` (`rev-parse`, `log`, `reflog`, `show`, `diff`, `status`) over the three vendor trees and this repo;
`powershell -File tools/protocol-check.ps1` twice (this repo, and an empty `%TEMP%` dir, created and removed);
`python` over `tools/check-skills-spec.py` (imported, to use its own `front_matter`), one GitHub blob fetch, and
read-only `git log` / `rg` / `ls` / `python json` over `C:/Users/kevin/iimage`. Nothing written outside this repository.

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
run", and the counter missed runs that did), `02` (the routing hook went opt-in and the skill text was cut 76%),
`03` (the hook the lab kept was dropped on its own held-out numbers; plain notes beat every memory layer by 41
points), `04` (a budget guard censored 104 of 150 runs while $3.16–$25.66 was unspent).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/g-harness-evals/blob/main/docs/benchmarks/2026-12-review-proven-bugs/report.md ,
https://github.com/garrytan/g-harness-evals/pull/23 ,
https://github.com/garrytan/g-harness-evals/pull/28 ,
https://github.com/garrytan/gstack-evals/pull/531 ,
https://github.com/garrytan/gstack/pull/5069 ,
https://github.com/garrytan/gstack/pull/5070 ,
https://github.com/garrytan/gstack/pull/5072 ,
https://github.com/garrytan/gstack/pull/5090 ,
https://github.com/garrytan/gstack/pull/5091 ,
https://github.com/garrytan/gstack/pull/5093 ,
https://github.com/mattpocock/skills/pull/1553 ,
https://github.com/mattpocock/skills/pull/1554 ,
https://github.com/mattpocock/skills/pull/1556 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6994 ,
https://martinfowler.com/fragments/2026-12-05.html , https://newsletter.kentbeck.com/p/human-needs-genie-needs ,
https://agentskills.io/specification.md .

**The day in one sentence: the strongest positive harness result this queue has recorded — Claude Code with gstack
`/review` catching **+13.5** points more real, test-proven bugs on Opus 5.5 and **+11.3** on particle-1 — was
published as **INCONCLUSIVE** because the set of PRs it was supposed to be false-alarmed against was 52% bugs, and
the same day the product shipped a review-severity calibration plus a preregistration for the 30-PR confirmation
that would settle it.**

- `g-harness-evals` **#23** (`2026-12-05T04:53:50Z`): the review-proven-bugs eval. 141 bug PRs in 83 repos,
  gstack pinned `v1.105.4.0`. Told-minus-plain: H1 Opus 5.5 **+13.5 [+8.6, +18.5]** Holm p **0.00030**; H2 Codex
  Sol **+3.5 [-1.4, +8.7]** p **0.274**; H4 particle-1 **+11.3 [+5.3, +17.9]** p **0.0020**. All three planned
  verdicts **INCONCLUSIVE**: H1/H4 because the false-alarm checks needed **40** clean PRs and **25 of 48** "clean"
  PRs turned out to hold real, test-proven bugs; H2 because the catch gain itself did not pass.
- `gstack` **#5069** (`2026-12-04T19:55:08Z`): `/review` severity calibrated **symmetrically** — verified runtime
  defects stay `CRITICAL` (*"Never downgrade a verified bug to `INFORMATIONAL`"*), style/speculative stay
  `INFORMATIONAL` — with the deterministic precision gate made **mandatory** whenever a review raises any
  `CRITICAL`, and generic specialists skipped on diffs of **300 lines or fewer**. Core prompt still **1,999**
  estimated tokens.
- `gstack-evals` **#531** (`2026-12-05T12:10:58Z`): a **30-PR sealed held-out confirmation** of exactly that
  change, frozen before any paid run — arms `#5069`+`#5088` (`679b882`) vs `#5002` (`a7ae510`) vs two-pass plain
  Claude Opus 5.5, fresh random seeds, per-arm budgets, pilot lease headroom, deterministic grading, strict
  decision rules.
- `gstack` **#5091** (`12:22:18Z`): review prompts rewritten as **defensive verification** instead of exploit
  construction, because ordinary code review was tripping model safety refusals; verified by a **40-dispatch
  controlled replay** on Opus 5.5 and Sol: **100%** defect detection, **76/76 vs 38/38** control, **0** refusals,
  identical clean-branch blocker rate.
- `g-harness-evals` **#28** (`12:22:42Z`): the repair for `04`'s censoring — **serialized near-cap reservations**
  (15 s wait) with `lease_headroom_usd`, **499** on client abort, pre-ticket `spend_stop_usd`, and per-ticket
  feedback bounded to **20 items / 16 KiB** with the instruction mount read-only.
- `gstack` **#5072** (`2026-12-04T20:56:10Z`), **#5090** (`12:10:42Z`): an opt-in `/ci-audit` skill with an offline
  CLI, 8 static checks, and a **pre-merge self-test ratchet that runs with `--no-config --no-waivers`** so a pull
  request cannot weaken its own check; then retry-aware budgets, hash-stratified sampling and billing-CSV parsing.
- `mattpocock/skills` **#1554** (`07:40:38Z`): handoffs now carry **the date they were written** and a warning that
  every claim may have moved — from a note that *"listed eight PRs to merge after they had all been merged"*.
- `anthropics/skills` **c82f95b** (`2026-12-04T17:28:56Z`): `claude-api` rewritten (`SKILL.md` **+52/−47**, a new
  *harness audit* guide, image coordinates, SDK examples) — and its description is **still 1,068 chars** against
  the spec's 1,024, measured today at that commit, so a pin move does not fix it.

Commit counts in the window (`since=2026-12-04T16:15:00Z`): `amd/gaia` 20, `cursor/plugins` 20, `gstack` 17,
`inspect_ai` 14, `g-harness-evals` 7, `gstack-evals` 3, `mattpocock/skills` 3, `no-mistakes` 1, `anthropics/skills` 1;
**zero** in `vercel-labs/skills`, `EveryInc/compound-engineering-plugin`, `addyosmani/agent-skills`,
`obra/superpowers`, `agent-hooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`.

## 1. Review-proven bugs: the best positive result in the queue, and the control set that withheld its verdict

The design is the one this queue has asked for since `03`: a **bug PR** is a real merged PR that a later PR fixed,
with a test that fails before the fix and passes after it; the reviewer sees the PR at its head, offline, with no
sight of the fix; a comment counts only if it lands within **3 lines** of where the fix changed the code **and** a
judge from another model family rules it describes the same bug (Gemini 4 Neon judged every harness; no harness
under test uses a Google model).

| Harness | plain | told | told − plain | Holm p |
|---|---:|---:|---:|---:|
| H1 Claude Code, Opus 5.5 | 22.0% | 35.5% | **+13.5 [+8.6, +18.5]** | 0.00030 |
| H2 Codex, GPT-6.2 Sol | 27.0% | 30.5% | +3.5 [−1.4, +8.7] | 0.274 |
| H4 Claude Code, particle-1 | 20.6% | 31.9% | **+11.3 [+5.3, +17.9]** | 0.0020 |

- **The verdict is INCONCLUSIVE for all three, and the H1/H4 reason is the control set, not the effect.** The plan
  reads two false-alarm checks *"only with at least 40 clean PRs"*; **25 of 48** clean PRs were moved to "buggy"
  when their own reviewers' blocking comments produced a failing, twice-repeated, independently confirmed test, so
  **23** remained. On the 23 survivors H1 fails the *places* limit (+1.70 against +2.0 — inside) and passes
  blocking (0.00), H2 passes places (+1.09) and fails blocking (+0.13 against +0.3), H4 fails both (+1.65, +0.17).
  **A limit read on 23 of 40 units is being read at all only because nothing refused to.**
- **The contamination itself is the finding, and it is dated with examples.** **282** blocking comments on **36**
  clean PRs were executed: **84 confirmed** on **25** PRs, **52** reproduced but not confirmed, **141** not
  reproduced, **5** with a failed confirmer step. Six were read by hand in six different repos, all real:
  *k9s* sorts sub-unit capacities as ties so `750m` can sort before `500m`; *go-github*'s page iterator skips page 1
  when reused; *unpackerr* cannot be interrupted with Ctrl-C in `--webhook` mode. Merged PRs, 51–60 days without a
  follow-up fix, still carrying bugs their tests never showed.
- **The effect survives four tries at the baseline.** `told` costs **$6.02** per bug PR against **$0.34** for one
  plain pass; **four** plain Opus passes pooled cost **$1.39** and still catch **6.4 points fewer [+2.2, +10.7]**.
  The report states its own limit: *"No plain setup we ran cost as much as one gstack review, so this is not a
  same-budget match."* Cost per bug caught: plain **$1.55**, installed **$3.45**, told **$16.98**.
- **Installed but not told is the same 0-of-60 shape, on a different harness.** H1 opened the skill unasked in
  **33.5%** of reviews and gained **+3.5 [−2.1, +9.6]**; H2 opened it unasked in **99.4%** and gained **+0.7
  [−2.2, +3.9]**. Being told is worth more than being available, again — but only on Opus and particle-1.
- **Codex is the Why-null, and its mechanism is stated rather than hand-waved:** told Sol located the bug **+10.6
  points** more often, but the judge matched **31%** of told Sol's located comments (57 of 185) against **42%**
  plain (50 of 118) — *"gstack added comments at the bug's location about something else"* — and OpenAI's
  `cyber_policy` filter stopped **6 told** sessions against **1 plain** (dropping them: **+5.9 [+0.8, +11.5]**).
- The judge is a **model panel, not people**: GPT-6.2 Astra, Claude Opus 5.5 and Grok 4.7 labelled **297** of
  Neon's rulings blind, kappa **0.85** overall and **0.78–0.94** for each of the nine ways.

**Does it apply here?** Yes, at the one place the queue has never had a row: **a control corpus is a measurement
too, and an unverified one decides by absence.** Our gates carry a known-bad fixture
(`tools/fixtures/bad-skills/`) and **no verified-clean fixture at all**, so `protocol-check.ps1`'s cleanliness is
asserted, never proven the way its bad case is. **Files**: `tools/protocol-check.ps1` (a clean fixture that must
pass, beside the bad one that must fail); `docs/EVAL-CELL.md` (new), whose Stage-0 row from `04` gains a second
column: *"each control unit verified by execution before launch"*. **Instrument**: point the checker at a
hand-verified clean tree and require exit 0 **and** `errors=[]`; today nothing does. **Cost**: ~1 h for the fixture
pair, ~15 min for the eval-cell row.

## 2. The leader changed the review skill the same day the lab froze the plan that would judge it

`gstack` **#5069** is an unusual artefact: a skill-text change whose *reason* is a measured defect and whose *gate*
is deterministic. Its own words: severity guidance was *"uneven enough to either demote real bugs to informational
or let style and speculative remarks pass as blocking findings"*.

- **Symmetric calibration, stated as a rule with four gates.** *"Verified concrete behavioral defect =
  `CRITICAL` (`blocking: yes`) … **Never downgrade a verified bug to `INFORMATIONAL`**"*; `INFORMATIONAL` is
  defined as *"non-defect only: style, naming, refactoring, docs/comment polish, nice-to-have tests when code
  works, speculative hardening"*; one root cause is one finding at the highest severity.
- **The deterministic filter now runs whenever it matters:** *"Whenever a review reports at least one `CRITICAL`
  finding, the contract requires running `gstack-review-precision gate`"*, and `lib/review-precision.ts` keeps
  verified runtime, security/data-loss and contract breaks untouched *"even when a real bug mentions missing test
  coverage or speculative follow-up in the same prose"*.
- **Cost control by shape, not by budget:** generic backend security, simplification and maintainability
  specialists are skipped on diffs of **≤300 lines** unless security/auth/migration/data-model or complexity
  triggers actually match; the core prompt stays at **1,999** estimated tokens / **7,994** bytes.
- **And the confirmation was frozen before data.** `gstack-evals` **#531** pins `#5069`+`#5088` (`679b882`) against
  the previous review (`#5002`, `a7ae510`) and two-pass plain Opus 5.5 on **30 sealed PRs**, with the
  `prereg.json` sha256 `5ccd1447…8147` in the post, *"merge once checks pass to lock the plan before launching the
  pilot"*. Docs-only: *"No code or tests changed."*

**Does it apply here?** The transferable mechanism is the **deterministic precision filter in front of a
severity-judging model** — the same split our gate makes between `check-skills-spec.py`'s parsed verdict and a
human's judgement, except gstack pays it on the *finding* rather than on the *artefact*. The second transferable
thing is procedural and costs nothing: a change to a skill that a scan item proposes gets a **frozen confirmation
plan before the pilot**, or its result cannot be read. **Files**: `tools/check-skills-spec.py` (nothing to change
today) and `docs/EVAL-CELL.md` (new) — the *"preregistered before data"* header row. **Instrument**: none runnable
(paid sessions). **Cost**: zero to copy the rule; ~10 min to add the header row.

## 3. The review prompts were tripping the models' own safety filters, and the fix was a reword with a control

`gstack` **#5091** names a defect class this queue has not had: *"Review prompts instructing models to act like
attackers and produce exploit payloads caused false model safety refusals during ordinary code reviews"*. The fix
reframes security and red-team specialists as **defensive** verification of authorization, trust boundaries, input
validation and error handling across `review/specialists/{security,red-team,testing,api-contract}.md`,
`defensive-review.ts`, `outside-voice-steps.ts`, `review-army.ts` and `lib/review-brief.ts`.

- **Its evidence is a controlled replay, not a claim:** a **40-dispatch** replay across Claude Opus 5.5 and
  GPT-6.2 Sol gave **100%** defect detection, **76/76 vs 38/38** on the control, **0 refusals**, and an identical
  clean-branch blocker rate — plus a new `test/review-prompt-defensive-framing.test.ts` *"with a negative control"*.
- **The contract matcher had to move with the prose:** the `adversarial-pass` matcher became `defensive-security
  and chaos engineer` *"with exact legacy phrase compatibility in `lib/skill-contract.ts`"* so unrelated dispatches
  cannot satisfy the check while historical captured transcripts still pass. That is the `03` finding — a gate
  reading a *string* that the fix renames — handled in the same change instead of a week later.

**Does it apply here?** Two of our own carriers instruct a model to be adversarial (`security-and-hardening`,
`code-review-and-quality`) and none of the 61 has been replayed against a provider filter; but our skills are
consulted, not run as per-turn attack briefs, and `#23` measured these stops hitting **6.4–16.7% of trials in four
model families** — the exposure is real but not ours to pay for. **Files**: none. **Instrument**: none without paid
calls. **Cost**: zero.

## 4. `g-harness-evals` #28: the fix for yesterday's censor is a headroom and a bound, not a bigger budget

`04` §2 measured **79 of 150** week-runs stopped on *uncached worst-case* reservations with **$3.16–$25.66**
unspent, and **25 of 150** stopped by untruncated failing-test lists. The repair shipped the next morning:

- **Reservations serialized, not maximised:** near-cap reservations are serialized (default **15 s** wait), with
  `lease_headroom_usd` and pre-ticket `spend_stop_usd` enforcement, client-abort **499** cancellation, and a
  settlement fallback that **preserves overshoot** rather than rounding it away.
- **The prompt bound that caused `MAX_ARG_STRLEN`:** per-ticket feedback is bounded to **20 items / 16 KiB** and
  instructions are mounted **read-only** at `/run/week-instruction.md` — i.e. the fix for a runner whose argument
  list grew with the failing-test output.
- **Resume checks made strict:** torn-line-safe `spendOf` / `usageOf`, verified `--go` provenance (`commit`,
  `dirty`, `uncounted`, `fake_upstream`, `look_metered_usd`) and shard-manifest resume checks.
- **The claim is scoped, not universal:** the ship receipt reads **1,777** gate tests passed, **$125** spend,
  **41** calls, and the review rulings state the limit plainly — *"Multi-VM cross-shard coordination for
  `run_spend_stop_usd` is out of scope for PR #28; documented as single-host/controller-enforced."*

**Does it apply here?** It is `04` item 5's answer in code, and it is a **row for `iimage`, not an edit here**: our
driver's stop is a fixed 25-minute slot (`run-plan.ps1:2144`), and a slot is the worst-case reservation this
repair exists to replace — measured for us as **63 of 190** `plan-*.log` carrying `TIMEOUT:` with no spent/unspent
figure. **Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (other repo). **Instrument**: the four-field census
from `04` (minutes used, minutes refused, commits present, gate state) over the 190 logs. **Cost**: ~30 min, no
model calls.

## 5. `/ci-audit`: the check a pull request cannot weaken, plus 8 static rules — and our baseline that has already gone stale

`gstack` **#5072** is a skill plus an offline CLI (`gstack-ci-audit static|diff|init-config|schema`, exit codes
`0/1/2/3/4/70`), and the part worth copying is one sentence: its pre-merge self-test **"runs during `Free Tests`
to block new High/Critical findings without letting PR-local configs or waivers weaken the check"** — literally
`static --no-config --no-waivers`, plus base-branch-only configuration and offline `git` base-ref reads.

| check | what it catches |
|---|---|
| `CI-01` | explicit premium or `>=32 vCPU` runner labels |
| `CI-03c` | volatile per-run and commit-SHA cache keys |
| `CI-04` | wall-clock sleeps/polls on paid `>=8 vCPU` runners |
| `CI-05` | free-runner candidate inventory |
| `CI-06` | trigger-matched PR and branch concurrency cancellation |
| `CI-08` | CI script pagination and silent-zero checks |
| `CI-09a` | ephemeral cloud VM defaults |
| `CI-09c` | 90-day billing-alert attestation |

`#5090` then fixed five accuracy gaps in its first day — retry-weighted call budgets, hash-stratified sampling that
*"resist[s] periodic workloads"*, keep-file identifier normalisation, native billing-CSV joins, and a weekly delta
that fires on the **95% lower confidence bound** and isolates `actions_only` snapshots.

**Does it apply here?** The comparison is unwelcome and exact, and today it is *this repository's own* waiver list.
Our gate reads `tools/spec-baseline.txt` — the file whose header says *"Adding a line is a decision with a date and
a reason, not a mute"* — and today it printed:

```
note  spec-baseline.txt has 2 entries that no longer reproduce - delete them, or a future regression is accepted silently
```

Both entries are the two violations fixed yesterday in the vendor tree (§12), so **100% of our accepted violations
are now stale**. A waiver list with no expiry is a gap of exactly the kind `#5072`'s `--no-waivers` run closes: their
self-test cannot be weakened by the tree it grades; ours can be, because the baseline it accepts from is the same
tree. **Files**: `tools/spec-baseline.txt` (delete the two lines), `tools/protocol-check.ps1` (an expiry field that
fails once an entry stops reproducing, or reports the age of each accepted entry). **Instrument**: the gate already
computes it — the note above **is** the instrument, and nothing acts on it. **Cost**: ~5 min for the deletion, ~30 min
for the expiry rule.

## 6. `gstack` #5070: `/context-save` and `/context-restore` cut by half, and a checkpoint format of 20–30 lines

Two skills that exist to *carry context across sessions* were the largest single prompt in the catalog; the change
moves the plumbing into one helper (`bin/gstack-context-checkpoint` with `save|prep|stamp|duration|head-check|
restore|list`) and shrinks what is invoked.

| skill | metric | before (`bb49fa6`) | after (`c365fd87`) | change |
|---|---|---:|---:|---:|
| `/context-save` | invoked (+preamble) | 17,513 B (~4,186 tok) | 8.2 KB (~2,016 tok) | **−51.8%** |
| `/context-restore` | invoked (+preamble) | 22,054 B (~5,265 tok) | 11.6 KB (~2,853 tok) | **−45.8%** |
| `/context-restore` | full union (+transcripts) | 28,842 B (~7,005 tok) | 18.3 KB (~4,594 tok) | −34.4% |
| combined | invoked | ~9,451 tok | ~4,869 tok | **−48.5%** |

The format is the transferable part: a checkpoint of **~20–30 lines** with `Active Decisions`,
`Reversals / Do-Not-Repeat`, `Open Promises / Next Step`, `Workspace` — plus what makes it usable by a stranger:
project-identity verification, **commit-drift checks**, atomic non-overwriting writes, and CRLF frontmatter
normalization. **17** new tests cover the helper; the repo's token budget fixtures were tightened in the same
commit.

**Does it apply here?** Yes, and it is measurable today: our handoff is `iimage/docs/RESUME.md` at **856,952 bytes /
11,069 lines**, append-only, and its top block is what a session is told to read *"first after a reboot"*. A
20–30-line checkpoint with a **commit-drift check** would replace that read for the cost of one short section — and
§7 shows the drift check would fire immediately. **Files**: `C:/Users/kevin/iimage/docs/RESUME.md` (other repo — a
row). **Instrument**: bytes of the top block against the size of the file a session actually opens; ~15 min of
`python` over `~/.omp/agent/sessions/*/*.jsonl` for the read cost. **Cost**: ~30 min.

## 7. `mattpocock/skills` #1554: a handoff is dated, and the reader is told to check it — measured against ours

The defect is stated with its evidence: *"A handoff states things as facts, and they can be stale by the time the
next session reads them (#306). In the latest report, a note listed eight PRs to merge after they had all been
merged."* The fix is one line plus one sentence: the document **starts with when it was written**, and tells the
next agent *"that every claim may have moved on, so it should check branches, PRs and issues before acting"*. What
was deliberately left out is the heavier version — per-claim verified/unverified tags and a resume protocol —
because *"One date covers every claim, because they're all written at once."* Labelled *"Not yet tried on a real
run."*

**Does it apply here?** Measured, and it fires. `iimage/docs/RESUME.md`'s newest section is headed **"2026-12-03
(latest)"** and then says, in one line, *"**master `0.212.0`, 0 pending, 0 blocked** … Updated 2026-12-02"* —
while today:

| claim in the handoff | what the repo says now | source |
|---|---|---|
| `master 0.212.0` | **`0.218.0`** (eight releases after) | `Cargo.toml` |
| `0 blocked` | **3 blocked** of 177 | `docs/PLAN.json` |
| *"updated 2026-12-02"* inside a section headed 2026-12-03 | **44 commits** since 2026-12-03T15:00Z, newest `0692140` at 2026-12-04T16:48−08:00 | `git log` |
| *"Read `harness-lab/docs/STATE-2026-12-03.md` first"* | that file is dated 12-03 | `ls docs/` |

Three of the four claims are already false, which is #1554's exact shape (a fact written at time T, read at T+2).
**Files**: `C:/Users/kevin/iimage/docs/RESUME.md` (other repo — a row). **Instrument**: a `$0` diff of the note's
claimed version and counters against `Cargo.toml` and `PLAN.json`, run before the note is trusted. **Cost**: ~15
min, and it is the cheapest instrument in this report.

## 8. Sweeps

- **`UKGovernmentBEIS/inspect_ai` v0.3.295** (`2026-12-04T17:22:38Z`), 14 commits. The sharpest is **#6994**
  (`2026-12-05T13:41Z`): when a sentinel sidecar asked a person about a model call, the call *"keeps its slot in the
  model's connection pool for the whole wait, although no request is open"*, so with `max_samples` above
  `max_connections`, *"samples waiting on people keep the other running samples from calling the model, so the eval
  runs as slowly as its reviewers answer."* The slot now goes back while a person decides and is reacquired before
  lookup, resend, retry and after errors; the wait counts as the sample's time, not the call's `timeout`; a
  cancelled sample leaves the slot given. Tests are written as **known-bad cases** (one connection, two samples,
  the person answers only after the second calls). Also #6347 (exec_remote kill/output races), #7001 (a refusal
  hint naming a fallback the requested model forbids), and #6950's offline provider suite.
- **`amd/gaia`** 20 commits, **v0.27.2** (`2026-12-05T03:59:13Z`): #9907 fits cloud chat history to the model's
  *real* window; #9892 denies destructive git and credential reads in repo sessions; #9901 *"file one tracking
  issue when an audit night fails"* (the announce-the-stop rule from `30`, in CI); #9904 makes summary checks fail
  when a child job is cancelled or times out — the `04` shape, a green summary over a red child; #9900 stops
  superseded PR runs posting a red result. No title names a dated harness-improvement claim.
- **`garrytan/gstack`** 17 commits: v1.108.0.0 published `2026-12-05T00:14:44Z`; §1-§6 above; #5093 documents
  **when a plan is paused mid-build** — *"workers pause the affected slice and bring the owner a concrete
  choice"*, because *"completed runs refuse `revise` with `PHASE_NOT_AWAITING`"*, plus cross-repo `/spec` filing
  with `GH_REPO` and a `HOST_PUBLISH:` hand-off that preserves pending files; #5096 fixes flaky autoplan guard and
  test-settlement races; #5095 prevents JSONL append data loss.
- **`gstack-evals`** 3 commits: #531 above; #529 fixes the weekly-stable routing-hook smoke flag, raises Sol to
  high effort, adds an OpenRouter Neon wing and `task_set` v2; #530 adds the weekly MultiLang v2 manifest, an
  OpenRouter **cost floor** and weekly effort guards.
- **`cursor/plugins`** 20 commits: **12 hosted MCP plugins** added in one batch (Binance, Glassnode, SeatGeek,
  Wolfram, Redocly, Morpho, DEWA, Wego, Luxury Escapes, Vonage, Newegg, eSky) plus Webex and Orion Sleep. Plugin
  model unchanged; standing question 1 unchanged — and a marketplace that is now mostly MCP endpoints rather than
  hooks.
- **`mattpocock/skills`** 3 commits: #1554 above; **#1553** deletes the instruction not to wait for sub-agents
  before asking questions, because *"a sub-agent finished while the user was drafting answers, and the agent posted
  changes to questions it had already asked"*; **#1556** rewords one line so the parent *"delegate[s] all hands-on
  work, including debugging"*, after a report that the parent was *"writ[ing] and commit[ting] some code and
  debug[ing] a test-environment failure, which filled its own context"*. Release still **v1.3.2**.
- **`kunchenguid/no-mistakes`** 1 commit: #1881 checks a drafted PR title with a repository command before
  publishing. Release still **v1.111.0**.
- **`anthropics/skills`** 1 commit: §12 — the upstream `claude-api` rewrite, whose description is still over the
  spec limit.

## 9. People

Two rows: **the Böckeler outlet** (`martinfowler.com`) read; **Kent Beck** checked.

**Birgitta Böckeler's outlet — read, moved, and the movement is a claim against our strategy.** *"Fragments:
December 5"* (`2026-12-05T20:10:00+05:30`, i.e. `14:40Z`, in window) leads, after the Nvidia/politics items, with
a video by **Matt Pocock** that Fowler recommends *despite disliking videos* — for the *"care he puts into his use
of an Interrogatory LLM with his `grill-with-docs` skill"*, the vocabulary work as *"a great example of Ubiquitous
Language in action"*, and the retrospective at the end. The finding for us is not the video; it is the fragment
above it, **Chris Ford**:

> Most of the conversations I've read about scaling agentic engineering involve generic software factories.
> Most of the occasions I've seen teams actually achieve substantial autonomous development have involved
> sophisticated problem-specific harnesses … my advice is to focus on modelling the qualities you care about for
> your context and turning them into agent-legible feedback.

Fowler's gloss is that he is *"hearing increasing chatter about how teams shouldn't look to reuse harnesses from
general sources, such as downloading a bunch of skills"*, with *"harness templates"* as the middle ground. That is
a direct argument against this queue's own bias (61 vendored skills, 20,836 characters of descriptions, one
`AGENTS.md`), and against `#23`'s result being portable: gstack's `/review` is a **problem-specific** harness for
one quality (does this diff contain a bug), and it is the only arm in that eval with a positive, corrected effect.
It is a claim, not a measurement — but it is dated, it comes from a practitioner Fowler chose to quote, and it names
the counter-argument our shortlist has to answer. **What it would change here**: `docs/EVAL-CELL.md`'s Stage-0 row
gains a *"is this harness generic or specific to the quality being measured?"* field; no file changes today.
**Cost**: zero. `HARNESS-NEWS-2026-12-05.md` §9.

**Kent Beck — checked; nothing moved in the window.** His feed's newest post is *"Human Needs >> Genie Needs"*
(`2026-12-04T14:14:27Z`, free) — **two hours before the window opens**, so it is not a window finding, and it is
read here only because the row's question (*is "augmented coding" producing a measurable practice?*) is answered by
its **shape** rather than its numbers: `"End Of The Day Emptiness. I would get to the end of a day of augmented
development & feel empty … Then the genie would do something stupid or something deceitful & I would be right back in
fear, paranoia, frustration, anger, sometimes fury. Then I'd realize that what I had spent an hour trying to get the
genie to do I could have done with my meat fingers in 5 minutes."` No number, no control, and no instrument — the
same gap `04` §9 recorded for Ronacher (a reviewer's minutes) and `04` §2 measured for the lab (a `plain-told` arm at
**0.99x**). Its only transferable claim is the ratio itself: **an hour against five minutes** is a cost the ledger
this session writes to does not count anywhere.

## 10. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | Delete the 2 `spec-baseline.txt` entries that no longer reproduce — both were fixed yesterday in the vendor tree, so **100% of our accepted violations are stale** and the gate says so in a `note` nobody acts on (§5) | `tools/spec-baseline.txt` | `tools/protocol-check.ps1` already prints it; deleting must leave the note absent | ~5 min |
| 2 | A handoff's claimed state is checked against the files it names — measured today: note says `0.212.0` / `0 blocked`, repo is `0.218.0` / **3 blocked**, 44 commits since (§7) | `iimage/docs/RESUME.md` (**other repo — a row**) | `$0` diff of version + counters against `Cargo.toml` / `PLAN.json` | ~15 min |
| 3 | Record the pin that moved: `anthropic-skills` is at **`867f478`** (1 local commit, 2026-12-04T22:15Z), while `SOURCES.md` and `AGENTS.md` both still name `683bc88e` (§12) | `SOURCES.md` + `C:/Users/kevin/.omp/agent/AGENTS.md` (**other repo**) | `cd` + `git rev-parse` on each of the three trees; `git status -sb` shows `ahead 1, behind 8` | ~10 min |
| 4 | A control corpus is verified by execution before it decides — `#23`: **25 of 48** "clean" PRs held real bugs, leaving 23 of the 40 the check needs (§1) | `tools/protocol-check.ps1` (a clean fixture beside the bad one); `docs/EVAL-CELL.md` (new) | checker must exit 0 **and** `errors=[]` on the clean fixture; today only the bad case is proven | ~1 h |
| 5 | A gate must fail when it cannot see: empty repo **and** empty `notes/` both print green (`15`'s **twentieth** day) | `tools/protocol-check.ps1` | `-Repo <%TEMP% empty>` and `-Repo <%TEMP% with empty notes/>` must exit non-zero; both exit **0** today, measured | ~1 h |
| 6 | Replace the append-only handoff's first read with a 20–30-line checkpoint carrying a commit-drift check (`#5070`: **−48.5%** invoked tokens) | `iimage/docs/RESUME.md` or a template beside it (**other repo**) | bytes of the section a session reads against 856,952 B / 11,069 lines today | ~30 min |
| 7 | A per-skill description cap ratchet (unchanged from `04`: **51** of **61** over 160, total **20,836** chars) | `tools/check-skills-spec.py` (warning + `--max-description`) | run with the cap: **51** of **61** over 160, median **289**, max **1,017** | ~1 h |

Item 1 is free and the gate is already telling us; 2 and 3 are bookkeeping measured today and both leave a false
statement in a file a future session reads first. 4 and 5 are the same instrument seen from two sides — 5 is the
absence that reads green, 4 is the presence that was never verified. 6 and 7 are cost, not correctness: 6 is a
handoff that is 857 KB when 30 lines would do, 7 is 20.8 KB of passive surface against gstack's **8,702 B** whole
catalog (`04` §4).

Carried and not dropped: a malformed-frontmatter fixture for `tools/check-skills-spec.py` (`03` item 3,
`agent-skills` #812's comment-as-claim), the allowlist-expiry rule (`03` item 6 — now **fired**, see §5), a
good/bad fixture pair (`03` item 7 — now item 4), and the gate's borrowed interpreter at `tools/protocol-check.ps1:38`
(`04` item 2 — still `image-models-20261020\.venv\Scripts\python.exe`, re-read today).

## 11. Checked and nothing moved

- **Zero commits in the window**: `vercel-labs/skills` (release still **v1.10.1**, `2026-12-04T03:27:48Z`),
  `EveryInc/compound-engineering-plugin` (still **v3.40.0**, `2026-11-30T22:58:34Z`), `addyosmani/agent-skills`,
  `obra/superpowers`, `agenthooksprotocol/agent-hooks-protocol` (none since 2026-11-22), `dsifry/harnesseval`
  (2026-10-27), `asmartbear/asb-skills` (2026-10-22), `ai-evals-course/evals-skills` (2026-09-24).
- **Pins re-verified by `cd` + `git rev-parse`** (a `git -C <path>` from this repo's cwd fails on these trees, so a
  scan that used `-C` records an empty pin — established `04`): `agent-skills **1401c8b`**, `superpowers **8ca22db`**
  — both `git status --porcelain` empty; **`anthropic-skills` is `867f478`, not the recorded `683bc88e`**, one local
  commit ahead of an upstream that is **8 commits** further on (§12). This is the first time the pin column and the
  tree have disagreed; the pin was right, the tree moved.
- **`agentskills.io` specification**: re-fetched, unchanged — `description` *"Max 1024 characters"*, `name`
  *"1-1024 characters"*, `compatibility` *"Max 500 characters"*, `allowed-tools` *"(Experimental)"*, no
  `triggers:` key. Upstream `claude-api` at `c82f95b` **still 1,068 chars** > 1,024, so the violation is upstream's
  and a pin move cannot fix it (measured today against the blob).
- **`martinfowler.com`**: moved — §9.
- **`inspect_ai` releases**: **0.3.295** (`2026-12-04T17:22:38Z`), up from 0.3.294 on `04`. `no-mistakes` still
  **v1.111.0** (`2026-11-05T14:34:33Z`); `compound-engineering-plugin` still **v3.40.0**; `gstack` newest published
  release **v1.108.0.0** (`2026-12-05T00:14:44Z`), with 9 commits after it unreleased.

## 12. Measured here today: the two violations are fixed and the pin did not move, and the gate's waiver list is now entirely stale

Run in-window, on our own surfaces only. `iimage` was read, never written.

- **The gate is still RED on this repository, and correctly**: `FAIL note without a heading:
  2026-11-30-omp-prompt-loop-and-fleet.txt`, `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`,
  `protocol: 2 failure(s)`, exit **1**. `notes/` now holds **10** files (nine dated `-worker.txt` notes from
  2026-12-04) and still no `INDEX.md`.
- **`-Repo <empty %TEMP% dir>` still prints three `ok` absence lines and `protocol: all checks passed`, exit 0** —
  **twentieth** day of `15`'s finding, file unmoved.
- **New today: the gate's own note about its waiver list.** `note  spec-baseline.txt has 2 entries that no longer
  reproduce - delete them, or a future regression is accepted silently`. Both entries were fixed by a **local
  commit** in the vendor tree yesterday: `anthropic-skills` `867f478` (`2026-12-04T22:15:32Z`), *"spec: the two
  frontmatter violations a skills-spec gate finds, fixed in the vendored copy"* — `claude-api`'s description folded
  to **1,017** chars (was 1,068) and `template/SKILL.md`'s `name: template-skill` → `template`, so it equals its
  directory. The commit's reasoning is the part worth keeping: *"Upstream anthropics/skills (origin/main, c82f95b,
  8 commits ahead of our 683bc88) still breaks both rules, so a pin cannot fix them; this is the 'patched local
  copy' the row sanctions, committed rather than left as a dirty tree so the patch has a record and can be
  re-applied."*
- **The checker now reports `61 checked, 0 error(s) all accepted, 3 warning(s)`** — the warnings are body length
  (605, 568, 681 lines), unchanged. **Descriptions, folded by the checker's own imported `front_matter`: 20,836
  chars total, median 289, max 1,017 (`claude-api`), 51 over 160, 8 over 500, 0 over 1,024.** `04` recorded 20,887
  / max 1,068 / 1 over 1,024 — that difference is exactly the local commit above, not a parser change: the same
  parser reads **1,017** on today's file and **1,068** on upstream's `c82f95b`.
- **`omp --version` is `omp/19.4.4`** (19.4.2 on `04`, 18.18.3 on `09`). `~/.omp/agent/hooks` and
  `~/.omp/agent/extensions` still do not exist — **zero** hooks, **zero** extensions.
- **Always-loaded surface unchanged**: `AGENTS.md` **478 lines / 33,237 bytes** (identical to `03` and `04`).
- **`iimage` read only**: head `0692140` (2026-12-04T16:48−08:00) *"driver: an existing pull request is reused, so
  a passing row closes as review instead of blocking"*; `Cargo.toml` **0.218.0**; `docs/PLAN.json` **177** tasks,
  **174** `done`, **3** `blocked`, **46** `verified_commit`, **82** `minutes`; `logs/` **190** `plan-*.log`,
  **63** with `TIMEOUT:`; `docs/RESUME.md` **856,952 B / 11,069 lines**, newest section headed 2026-12-03, **118**
  rows named in it and all **118** `done`. The gate's interpreter is still borrowed:
  `tools/protocol-check.ps1:38` → `image-models-20261020\.venv\Scripts\python.exe`.
- **`image-models-20261020` and `local-llm-lab` were not re-read today**; no claim is made about either.

Token figures are approximate (chars/4) and are labelled as such wherever they appear; byte and char counts are exact.
