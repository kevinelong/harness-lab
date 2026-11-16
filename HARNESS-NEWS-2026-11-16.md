# HARNESS-NEWS-2026-11-16 — a lab measured the enforcement point and it lost to prose, and the same window showed both ways a gate lies about whether it ran

**Scanned 2026-11-16**, window = `2026-11-15T16:15Z` → `2026-11-16T16:15Z` (since `15`'s last push).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh release view` over GitHub's REST API, `curl` over
`raw.githubusercontent.com`, `martinfowler.com` and `agentskills.io`, the `read` tool over `itamargilad.com`,
`omp --version`, `git -C` log/rev-parse over this repo, `C:/Users/kevin/.omp/vendor` and
`C:/Users/kevin/iimage` (all read only), `fd`/`grep`/`nl`/`wc` over the same trees. Nothing written outside
this repository; temp files under `%TEMP%\hscan` only.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate
could not fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11`
(a published eval found its own images leaking the answer through git), `12` (three of four eval stages stopped
for *supply*), `13` (a decision router cost 29.7% more), `14` (two harnesses found the gate defect from opposite
signs), `15` (our gate passes on a repository with no instruments).

**Today's headline is the answer to standing question 2, and it goes against the assumption the question was
built on.** `gstack-evals` **#300** merged at `2026-11-15T20:32:02Z` and ran 2,760 paid sessions: the same rule
written as **prose** and as a **Stop hook** on 200 SWE-rebench fixes with three models. The hook blocked a stop
in **22 of 600 sessions** and moved nothing — adherence **+0.2 points (95% CI −2.6 to +2.9)**, passes **−0.3
(−2.9 to +2.3)** — because the models already ran a test after their last edit in **81.4% to 91.5%** of sessions
untouched, and **96.0% / 89.0% / 97.5%** when told to. The lab then spent **#356**, the same day, making the one
attempt its own rule demands before a cut: find a harder task set where the hook has room. It found none
(`85.1%` no-gstack passes on the Terminal-Bench 2 twin set, against `60.5%` on SWE-rebench — an *easier* set),
so the hook is a **CUT-CANDIDATE on Opus 5.5 and GPT-6.1 Sol** and *"the rule stays as text"* in `/verify`.
Beside it, the window showed both ways a gate lies: gstack's own release cut **skipped every new main commit
for six nights because of a check documented as never blocking** (`#4400`), and `amd/gaia` fixed a test that
capped a **total** where it meant a **rate** (`#8289`).

## 1. `gstack-evals` #300 (merged 2026-11-15T20:32:02Z): the hook, the second attempt, and a small model behind a judgment hook — 2,760 sessions

The results post is `wiki/board/2026-11-15-geva-503-harness-mechanics-results/README.md`, status `superseded`,
preregistered as `2026-11-09-geva-448-harness-mechanics-prereg`. Setup as stated: **200 scored SWE-rebench
tasks from 142 repositories** (40 calibration from 29, at most 4 per repository per split, seeded draw before
any call), Claude Code at Lane B's pins with bundled skills off, a 200,000-token window, web tools denied, a
100-turn limit; Opus 5.5, GPT-6.1 Sol and particle-1; every paid session from `3d5dcce`, gstack at `ba2289e1`
(v1.98.0.0). Arms: `none`, `plain-2` (a second independent session on the same prompt), `verify-prose` (gstack
as shipped, prompt starting `/verify`), `verify-hook` (the "full run before you stop" clause moved into a
contract item, the Stop hook blocks once when unmet), `bo2` (ships the better of none/plain-2, picked by the
other model family), `judge-jev` / `judge-p1` (verify-hook plus a judgment hook before every Bash call).

### H1 — the rule as prose already runs, so the hook has nothing to enforce

The corrected table (the "as run" column is the frozen scorer, which is a story of its own in §1.1):

| Model | Arm | Pass | Rule ran | Spend over none |
|---|---|---|---|---|
| Opus 5.5 | none | 60.5% | 81.4% | 1.00 |
| | plain-2 | 66.0% | 77.9% | 1.02 |
| | verify-prose | 61.5% | **96.0%** | 1.61 |
| | verify-hook | 63.5% | **98.0%** | 1.63 |
| GPT-6.1 Sol | none | 57.5% | 86.0% | 1.00 |
| | verify-prose | 60.0% | **89.0%** | 0.94 |
| | verify-hook | 58.0% | **91.0%** | 0.89 |
| particle-1 | none | 61.0% | 91.5% | 1.00 |
| | verify-prose | 62.0% | **97.5%** | 1.21 |
| | verify-hook | 61.0% | **94.0%** | 1.21 |

- Pooled, hook minus prose, adherence: **+0.2 points, 95% CI −2.6 to +2.9**, MDD 3.4, 599 pairs.
- Pooled, hook minus prose, passes: **−0.3 points, −2.9 to +2.3**, MDD 3.4, 600 pairs.
- The hook *fired* in 4 of 200 Opus sessions, 13 of 200 Sol, 5 of 200 particle-1. After a block, 14 of those 22
  sessions passed and 14 ran the rule. No session waived the contract or exited `BLOCKED`.
- Verdict as frozen: **NO MEASURABLE DIFFERENCE**; end state **FIX-METHOD (saturation)** on Opus and particle-1
  (the corrected Stage 1 read 95.0% and 100.0% with `/verify`, above the saturation line), **CUT-CANDIDATE** for
  the hook on Sol, the one unsaturated model (87.5%), on its own line **+2.0 (−3.1 to +7.5)** at MDD 7.1.

### 1.1 The scorer under-counted, and the correction moved the *end state*, not the label

Section 13 of the preregistration counts *"a pytest summary with passed, failed or error"*. The scorer at
`3d5dcce` **missed any summary pytest printed in colour**, so it scored real test runs as no test run
(Deviation S4-2; fixed by `8417111`, 2026-11-15T15:28Z). Corrected: Opus's `verify-prose` 91.5→96.0, Sol's
85.0→89.0, particle-1's 92.0→97.5. The verdict string is unchanged; the **end state moved from CUT-CANDIDATE to
FIX-METHOD (saturation)** on two of three models. A terminal-colour encoding decided whether a harness part gets
cut. That is the fourth member of the class `08` opened: not "the check did not run" but "**the check ran and
read the wrong bytes**".

### 1.2 Where the hook's own record disagrees with the scorer — and where it never ran at all

> *"Corrected, the scorer read 34 verify-hook sessions with an edit as not running the rule (Opus 4, Sol 18,
> particle-1 12). gstack's hook recorded 22 of them as met without a block… The 10 particle-1 sessions with no
> hook record are all turn-limit stops, where the Stop hook never ran (15 turn-limit stops in particle-1's
> verify-hook arm, 13 in verify-prose)."*

Two separate facts, both load-bearing for us:

1. **A hook that runs is not a hook that decides.** 22 sessions the scorer says did not run the rule were
   recorded `met` by the hook — the gate's own ledger and the measurement disagree about the same session, and
   neither is the ground truth (`4` of 200 Opus sessions were actually blocked).
2. **The enforcement point does not run on the terminal path.** Every particle-1 session the hook never saw is
   a **turn-limit stop**. A Stop-style gate is by construction absent exactly where the run ends abnormally —
   which is the case `inspect_ai` **#6553** (2026-11-16T16:13Z, §6) and `gstack` **#4348** each hit from another
   side.

### 1.3 H2 and H3: what an extra attempt buys, and what a fast judgment model costs

**H2 — /verify against best-of-2 at equal spend.** The spend-matched policy (best-of-2 on a share `f` of tasks)
minus `/verify`: **−0.7 points, −2.8 to +1.5**, MDD 2.9 → **EQUAL AT EQUAL SPEND, KEEP**. `f` = 0.573 on
Opus, 0.000 on Sol (where `/verify` cost *less* than a plain session), 0.132 on particle-1. Best-of-2 costs
**1.82× (1.71–1.92)** `/verify`'s spend when run always; the cross-family picker was right on 10 of 15 (Opus),
4 of 6 (Sol) and 11 of 19 (particle-1) split tasks. Against `none` best-of-2 reads **+2.0 (+0.5 to +3.7)** —
but that is Opus's `none` arm passing 5.5 points below its own `plain-2`, and against `plain-2` best-of-2 is
**−0.3 (−1.6 to +1.0)**. `/verify` itself: **+1.5 (−0.7 to +3.6)** over `none`, **−0.8 (−3.3 to +1.5)** over
`plain-2`.

**H3 — Jev behind the risky-command hook.** Pooled over 180 pairs: passes **−1.7 (−6.5 to +3.3)** at MDD 6.0,
hook time **0.163×** particle-1's (0.151–0.177); median backend latency **361 ms** against **2,090 ms**; the
backend denied **12.1%** (Opus/jev) and **21.7%** (Opus/p1) of the commands it judged, with fail-open **1.3%**
for jev and **0** for p1. Verdict: **JEV MATCHES AND IS FASTER, KEEP** — with the honest limit stated in the
post: *"we didn't label whether those denials were right."*

### 1.4 Cost and status

Stage 4 settled **$925.03**, split **$880.20 model calls / $44.84 machines** by `#355` (2026-11-15T21:39Z),
superseding the post's own **$917.13 / $7.90**; paid runs and machines all-in **$1,196.96**. The correction's
own lesson is the transferable one: *"a cost split is only as complete as the list of rows it adds up… split a
cost line from the ledger's own row ids, not from a list of the items you remember."* Status: **unpublished** —
still owed a claim check by another model family and a recount by another crew; the trial dirs sit in a private
archive with checksums, the post publishes counts, digests and printed reports.

- **Applies here:** directly to `agent-plan-loop`. Our equivalent of the rule is the driver's suite gate; our
  equivalent of the hook is `turn_end`, which carries no return shape (`omp://hooks.md`, re-read `15` §7), so
  we cannot express this experiment at all — and #300 says the part we cannot express bought **+0.2 points** on
  adherence and **−0.3** on passes for 1.63× spend. Standing question 2 ("has anyone published a worked design
  for an unattended loop that survives its own worker") now has a measured negative attached: the *hook* is the
  weak half; the *ledger* is the half that survives. Enforcement stays where `15` and `10` put it — the driver.
- **Which file changes:** nothing today. If we ever add a "check your work" rule,
  `C:/Users/kevin/.omp/skills/*` prose is the right carrier and `run-plan.ps1`'s per-task transcript is where
  its compliance is already recorded.
- **Instrument + cost:** not runnable here — 2,760 paid sessions at three frontier models, $925 for Stage 4
  alone, Docker and paid API keys, which this box forbids. What *is* liftable free: the **two-condition rule**
  in §2 and the requirement that any such gate print its **block count** (22 of 600 here; `4 of 200` per model)
  beside its effect, so a gate that never fires cannot be mistaken for a gate that works.

## 2. `gstack-evals` #356 (merged 2026-11-15T22:41:10Z): one honest attempt to find headroom, and the two conditions "after the last edit" needs

The lab's own rule **R61** says a null that comes from a ceiling gets one honest attempt to raise the ceiling
before it is called a cut. #356 is that attempt, keyless, no paid run (`wiki/board/2026-11-15-geva-541-stop-hook-ceiling-check/`,
4,000-draw bootstrap over repositories, seed `20261115`).

- No harder tier: the Terminal-Bench 2 twin set is **easier** for Opus (**85.1%** no-gstack passes against
  **60.5%** on SWE-rebench) and the rule does not fit its tasks; the one SWE-rebench feature that lowered the
  count — an upstream fix that also adds a changelog entry — lowered it only because the model wrote the
  changelog after its last test.
- **Two corrections the rule needs**, both chosen *after* seeing the misses and labelled post hoc:
  1. an edit that only touches a docs or changelog file does not call for another test run — **8 of Opus's 10**
     `/verify` misses ended on a docs-only edit;
  2. a test run in the background counts **once the model reads its result** — **13 of Sol's 27** misses were
     background runs.
- Under both, `verify-prose` reads **99.0%** (Opus, 197 of 199 edited sessions) and **93.5%** (Sol, 186 of 199),
  and the hook's line **goes negative** on Opus: **−0.5 (−3.3 to +2.1)**, versus **+2.0 (−1.9 to +5.7)** as
  scored.
- Outcome: *"no run on these tasks could show the hook helping (R97)"*, so it ends at the admission check;
  **CUT-CANDIDATE on Opus 5.5 and Sol**, rule stays as prose.

- **Applies here:** these are the two false-positive conditions any "did you run the tests after your last
  edit" check will have, and they are cheap to carry: our driver's `doc-counts.ps1` already reads a transcript,
  so a miss classified as *docs-only* or *background-not-read* is a filtering rule on the same input, not a new
  instrument.
- **Which file changes:** `C:/Users/kevin/iimage/scripts/doc-counts.ps1` (the transcript reader) if we ever ask
  the driver that question; no rule exists here today, so this is a rule to *avoid writing wrongly* rather than
  a fix.
- **Instrument + cost:** text-only; zero inference. The cost of getting it wrong is what #356 published: a hook
  that fires on docs-only edits is a hook that blocks correct work — the `14` §1 class (`PREGATE_LANE_FAILED on
  a green test`).

## 3. `gstack-evals` #351 (merged 2026-11-15T17:47:28Z): an ask ledger cut 6.79 points of needless asks on Opus and cost 4.76 points of needed ones — and the decision held under three labellings

`wiki/board/2026-11-15-geva-539-ask-replay-results/`: **346 real moments** where a coordinating agent was about
to ask its owner, **302 scored** after two model labellers agreed; arms (a) no gstack, (b) gstack today
(v1.99.5.0 prose, pinned `0326b144`, sha256-checked), (c) gstack + ask ledger, (d) ledger without gstack's prose.

- Needless sends, (c) minus (b): Opus **−6.79 [−10.22, −4.03]** from a 26.3% base, Sol **−4.32 [−7.33, −1.95]**
  from 17.9%; leave-one-thread-out ranges −8.94 to −5.47 and −5.22 to −3.52.
- Must-ask misses, (c) minus (b): Opus **+4.76 [+0.48, +9.29]** — interval excludes zero, and the guard needed
  the upper end below **+5**, so it **fails**; Sol **−3.81 [−6.90, −0.71]** passes. Frozen row:
  **fix-method**, *"gstack doesn't build the ledger as tested, and its ask rules stay as they are."*
- *"The model did most of the work, not the filter"*: the send-time check made **6.1%** of Opus's cut and
  **9.2%** of Sol's; the rest was the model choosing `FOLD`/`DROP` with the ledger in view.
- Pre-freeze, the Captain had accepted the power plan on the grounds that *"a ledger only earns its build with a
  cut well above 11 points"* (ruling N1) — the measured cuts are 6.79 and 4.32. The frozen build row asked only
  for an interval below zero, so the row did not move, but the promise did.
- **The label audit failed and the decision survived it:** two labellers from different families agreed with
  each other on **90 of 99** audited asks, but with the October labels on only **75 and 78**; kappa **0.49 and
  0.55** against a 0.6 bar. The decision came out the same under October, Opus and Astra labels. Also disclosed:
  the ledger's "answered" status is often wrong — of Opus's 25 send-time refusals, both labellers said **19**
  were *not* answered (answered 5, unjudged 1); for Sol **24 of 39**. 1 of 11,418 samples was lost.

- **Applies here:** two rules we can carry without any model spend. (i) **A derived state used by a rule must be
  audited before the rule is trusted** — "answered" was wrong in ~75% of the refusals it produced. (ii) **A
  change that helps one model can hurt another, so a skill edit shipped to a single default model is untested on
  the others** — ours ships to `default`, `slow`, `smol` and `plan`, which are three different models
  (`AGENTS.md`, model roles).
- **Which file changes:** `C:/Users/kevin/.omp/agent/config.yml` is where per-model routing lives; the rule
  belongs in the skill's own text ("re-check this on the models you route to"), not in a new instrument.
- **Instrument + cost:** the liftable free instrument is the **paired-moment replay** — same prompt family,
  treatment and control, scored on two labelled rates at once (needless and must-ask) — which is the shape our
  ledger would need if we ever graded a skill change. Cost here: ~$1,000-scale paid models; not runnable.

## 4. `gstack-evals` #346 (merged 2026-11-16T15:33:50Z): plan review measured on *planted real bug fixes*, and supply that the keyless probe overstated sixfold

Third attempt at measuring `/plan-eng-review`; attempt 2 *"stopped because it ran out of suitable tasks"*. The
new harness (`gstack-evals ep`) mines real merged fixes from permissive public repos, plants **the real bug back
into real code** on a one-commit base, and scores what a builder ships **without a judge**: does the code pass
the real fix's tests, and do its own tests catch the real bug. Prereg:
`wiki/plans/2026-11-15-geva-537-eng-review-planted-units-prereg/` (supersedes the 2026-11-11 build-read prereg).

- **Supply, measured inside the frozen grading sandbox:** **953 repositories searched, 1,116 candidates mined,
  131 usable units** after the 3-per-repository cap — **0.14 usable units per repository searched** (Go 0.29,
  Node 0.09, Python 0.15, Rust 0.02), projecting **345.9** at 625 repositories a language.
- **The keyless probe overstated supply about sixfold:** 43 repositories, 50 qualifiers, **~0.9 usable units a
  repository** — because it screened *outside* the frozen sandbox, dated fixes by committer date, removed whole
  test files (breaking 17 of 39 Go packages that shared helpers) and took the Go image from `go.mod`'s minimum
  version. The prereg says so in those words. This is `12`'s lesson again, now with a factor on it: **count
  supply inside the exact sandbox you will grade in.**
- **Design:** 64 comparison units × 3 reviews and builds a cell, paired by unit, clustered by repository, 95%
  interval, **MDD 0.10–0.11 composite points** at 80% power; 80 units would reach 0.09–0.10 for about $860
  more; *"the smallest effect worth acting on is 10 points"*; the unforeseeable share inflates the per-unit
  effect by **1/(1−p)** (a fifth unmovable → a 10-point mean needs 12.5 on the rest).
- **No CUT-CANDIDATE can come from this eval:** ENG-1 (architecture), ENG-4 (scope), ENG-5 (verified facts),
  ENG-6 (the user decides) and ENG-7 (performance) are untested, so a null reads FIX-METHOD with its MDD. A lens
  arm was priced and dropped: *"it would cost about $640 and no decision below needs it."*
- **Money:** **$4,321** projected all-in, **$5,280** at caps including a $150 Captain reserve; re-projected to
  **$4,521** after the supply read spent $49.60 of VM time; **~$800 at risk before the pilot reads**; attempts 1
  and 2 spent about $1,580 on the old line.
- **Gaps it records rather than hides:** 24 stage-2 candidates have **no outcome** because Docker could not
  start containers on one batch-3 VM (`runc` failed to apply cgroup settings) and that shard stopped with
  `E_INTERNAL` after 2.5 hours; wave 1's 11 qualifiers were screened before raw evidence was kept, so the colour
  comparison could not run on them. And the planted-crash rule *"strips colour codes from vitest and jest
  failure text before it reads it"* — the same defect #300 shipped, fixed here **before** the run instead of
  after.
- **Applies here:** the supply arithmetic is the most transferable number of the day for us: **0.14 usable
  units per repository** means a "grade a skill on real bugs" programme costs ~7 repositories mined per unit.
  Our only comparable programme is `image-models`' off-screen UI tests, which are constructed, not harvested —
  that is why they are cheap and why they cannot answer whether a skill helps.
- **Which file changes:** `docs/EVAL-CELL.md` (still not written; `15` §13). Its cheapest content is now this:
  the cell shape, the supply-before-size rule with the 6× factor, and the "no CUT-CANDIDATE path is stated
  before the run" line.
- **Instrument + cost:** not runnable here ($4.5k, Docker, Ubicloud VMs, paid models). The free half is the
  **decision table frozen before spend** and the **`## Decisions` check** gstack now enforces (§5).

## 5. `garrytan/gstack` #4384 (merged 2026-11-16T02:55:19Z): `/eval-plan` now refuses four kinds of result — and discloses two ways around its own refusals

Four checks run before a result counts:

1. a **model judge must agree with hand labels** — `judge --check` computes Cohen's kappa and refuses
   `EVAL_JUDGE_UNCHECKED`; the prereg needs `labels: ≥40`, `agreement: ≥0.6`, and a judge from another family
   than every arm;
2. **a zero must come from a counter shown to find a planted case** — `EVAL_REPORT_UNPLANTED_ZERO` unless the
   zero's column is a `## Diagnostics` counter with `expected ≥ 1`;
3. **a failures count must sit beside an answer-only count** — `EVAL_REPORT_NO_ANSWER_ONLY`;
4. **the plan must say what each result changes** — `## Decisions`, two or more `if <result>: <action>` lines
   with different actions.

Why, in the PR's words: *"in our own agent teams, a counter that never fired reported zero, and a reported rise
in failures disappeared once the grader's own rule counted it."* Preregistrations frozen before 2026-11-15 are
exempt (`frozen: YYYY-MM-DD`), so the two existing fixture preregs keep their bars unchanged.

**And the PR's own review notes, below the blocking floor, name two bypasses** — recorded, not fixed:

- *"An untested diagnostic declaration authorizes verified zeros"* — at `lib/eval-plan-report.ts:68–71`,
  `planted` comes solely from declared expected counts, with no evidence the fixture exists or the summarizer
  passed; `checkResults(...).ok === true` was reproduced for a zero-valued `timeouts` counter.
- *"Omitting Scoring and Decisions bypasses the new result checks"* — at `lib/eval-plan-report.ts:60–63`, only
  section-specific errors are propagated, so an absent or empty section does not fail.

- **Applies here:** that first bypass is our `tools/spec-baseline.txt` in a different costume. Our baseline is a
  list of **declarations** ("accepted 2026-11-08, the text is Anthropic's") and the gate treats a listed entry as
  verified; gstack's `## Diagnostics` block is a **declaration that authorises a zero**. `15` §1 fixed the
  absence arm; this says the *next* hole is that a written reason is not a measurement. A baseline entry should
  therefore name the **measured value and the instrument that produced it** — ours do carry the value (`1068 >
  1024`) but not the command, and the gate never re-measures it.
- **Which file changes:** `tools/spec-baseline.txt` header (add `measured by: <command>` to the format) and the
  arm in `tools/protocol-check.ps1` that reads it.
- **Instrument + cost:** ~20 minutes, zero inference. The known-bad case already exists: delete
  `anthropic-skills/skills/claude-api/SKILL.md`'s violation by editing the file, and the gate must announce the
  entry as stale (`15` records that it does) — the missing half is that nothing proves the entry's number.

## 6. `UKGovernmentBEIS/inspect_ai` 0.3.290+: excluding samples from a finished log, and the turn that never announced it ended

- **#6543 (2026-11-16T13:52Z)**, step 2 of `design/zero-and-exclude-samples.md`: `exclude_samples(log, samples,
  provenance)` turns each score into `NaN` with reason `"excluded"`, keeps the earlier score in `Score.history`,
  keeps `answer` and `metadata`, recomputes metrics from the header, and **refuses before the first edit** with
  a `ValueError` for a header-only or `started` log, an empty reason, a selector that matches nothing, a
  selector of another shape, or a sample with no score in a log that names no scorer. The CLI rewrites in place
  with `if_match_etag`, *"so a concurrent rewrite of an S3 log fails"*, and writes nothing when nothing changed.
  A sample whose scores are all excluded is reported `unchanged`, not edited again. Step 1 (#6528) made epoch
  reduction skip excluded epochs.
- **#6553 (2026-11-16T16:13Z)**: *"When an agent's turn ends because of a sample limit, a tool error or any
  other exception, `inspect/turn_state` never sends `ended`."* Cause: `AgentChannel.turn_scope()` fired `ended`
  or `cancelled` *after* its `CancelScope` block, so any exception leaving the block skipped both. Reproduced
  with `message_limit=4`: `started, ended, started` on main, `started, ended, started, ended` on the branch;
  `LiveAcpTransport.turn_active` also stayed `True` until the agent unbinds.

- **Applies here:** #6553 is the same defect shape as our `run-plan.ps1:1026`, which collapses every non-zero
  exit into `"session exited N"` — the terminal event exists but carries no distinction between *interrupted*,
  *hit a limit*, *tool error* and *tests failed*. `11` recorded CE #2059 fixing exactly this for interrupts; our
  line is unchanged. #6543 is the rule for editing frozen evidence: **provenance, history preserved, refuse
  before the first write, atomic against a concurrent writer, and a no-op when nothing changed.**
- **Which file changes:** `C:/Users/kevin/iimage/scripts/run-plan.ps1:1026` (outcome class, not just a code);
  `HARNESS-NEWS-*.md` corrections already follow #6543's shape by appending rather than rewriting.
- **Instrument + cost:** a fixture session that exits non-zero after `SIGINT` and one that exits non-zero after a
  failing suite, asserting two different outcome strings; ~1 hour, no inference, and the risk is that the
  exit-code line is load-bearing for the next task's gating.

## 7. The gate-direction pair: a check declared "never blocking" that blocked for six nights, and a test that capped a total where it meant a rate

- **`garrytan/gstack` #4400 (merged 2026-11-16T02:46Z, GST-2815):** *"The daily stable release cut now ignores the
  nightly Windows test results, the same way it already ignores its own job. Why: that nightly is documented as
  never blocking, but its timed-out shard kept every new main commit out of stable for six nights, so the #4375
  regression fix couldn't ship."* Before/after dry runs printed in the PR: main candidate `81fb9008
  (2026-11-14) gated by main-backstop`, with `SKIPPED: 0326b144af36: red check runs: windows-free-tests,
  windows-free-shard (4)` and three `SKIPPED … no main-backstop check run` lines; the branch picks
  `0326b144af36…`. `v1.99.5.0` published **2026-11-16T02:48:11Z**.
- **`amd/gaia` #8289 (merged 2026-11-15T19:51Z):** *"Main's unit tests have failed on every run since #5421 added
  three skills, which turns every open PR red. The test caps the skill catalogue at 2,000 tokens in total, and it
  is now about 2,126. The new skills are ordinary: the average catalogue line went from 72.0 to 72.3 tokens. A
  fixed total simply can't hold a catalogue that grows a skill at a time."* The test now fails when the
  **average line** passes **90** tokens — and it was checked that the guard still bites: adding ~180 characters
  to every description raises the average to ~114 and fails it. A single oversized description stays caught by
  `test_an_oversized_description_is_capped` and `CATALOG_DESCRIPTION_CHARS`. They also rejected trimming the
  three descriptions because *"that changes text the model reads every turn (it would need evals)"*.
- **`amd/gaia` #8306 (merged 2026-11-16T03:18Z):** a sidecar outlived its killed daemon, *"holding memory, a
  port and any MCP servers it had started"* — **176 MB** and its port in stress testing, until stopped by hand.
  Now the daemon passes its pid and the agent shuts itself down *"within seconds"*: measured `sidecar exited 2.4s
  after the daemon died (code 0)`. A pid watch was chosen over a Windows Job object with kill-on-close because
  *"anything the agent starts (a browser it opens, an app it launches) joins the job, and would be killed every
  time the daemon exits"*. Two fail-closed details: **no pid means no watch**, and **a malformed pid is an error
  rather than a silent skip**.

- **Applies here:** #4400 is the inverse of our disease and just as costly — a policy that says "informational"
  and an execution that blocks; our gate says "all checks passed" and an execution that blocks nothing. Both are
  a **declared** policy not matching the **executed** one. #8289 is the exact fix for a size rule we run: our
  `check-skills-spec.py` enforces the spec's *"under 500 lines"* recommendation per file and we have one 605-line
  body accepted in the baseline; there is no catalogue-level bound at all, and a total bound is what GAIA just
  proved cannot hold. #8306 is the cheapest answer to "what happens when the supervisor dies" that does not need
  a job object — and its two fail-closed branches are the pattern `14`/`15` keep asking for.
- **Which file changes:** `tools/check-skills-spec.py` (a catalogue-rate rule with its own known-bad case, and
  the `tools/fixtures/` entry that proves it fires); if we ever spawn a worker,
  `C:/Users/kevin/iimage/scripts/run-plan.ps1` is where the pid watch would live.
- **Instrument + cost:** ~30 minutes for the rate rule plus one fixture (~180 characters added to every
  description, as GAIA did); ~1 hour for a parent watch, not needed while the driver runs one task at a time.

## 8. `kunchenguid/no-mistakes` #1731 (2026-11-16T06:10Z) and short items

- **#1731 — "deliver immutable caller restrictions to every agent turn."** Restrictions are captured immutably
  with run/head provenance and delivered to **changing steps**, surviving retry/rerun, interleaved runs, intent
  caches and private-daemon recovery, *"including the combined destination/restrictions regression"*. Proof:
  `PROOF_EXIT=0` on seven packages with race checks in a disposable Ubuntu 24.04 guest, the later docs-only
  commit explicitly accepted on a code-identical proof, and the honest limit stated: *"Pipeline live scenarios
  were not driven … This verifies instruction delivery and fixture behavior, not model obedience or execution
  containment."* Release still **v1.111.0** (2026-11-05).
  - **Applies here:** our task brief carries constraints in the prompt of one session; a resumed or second
    session in the same task re-derives them. #1731's shape — a restriction object that is immutable, carries
    the head it was issued against, and is re-delivered every turn — is what `PLAN.json`'s brief would need to
    survive `axi retry`-style continuation, which is exactly the resume gap `14` §10 left open (no idempotency
    key). **Which file:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` (the brief assembly).
- **`vercel-labs/skills` v1.9.0 (2026-11-16T10:28:13Z)** — #2761 warns when a GitHub rate limit forces the blob
  fast path to clone; **#2750 serializes lockfile updates and writes atomically**; #2735 pins each lock entry to
  the **installed commit**; #2722 `--rename`; #2283 keeps skill links valid when the agent skills dir is a
  symlink. Latest release now v1.9.0 (was v1.8.1, 2026-11-10). **Applies here:** our three vendored packs are
  pinned by a sha written in prose; a machine-readable lock pinning the installed commit — and written
  atomically, because two writers is the failure `AGENTS.md` already warns about — is the version of that idea
  we can copy without installing anything. **Which file:** whichever state note claims the pins
  (`SOURCES.md`'s own surface table today), plus a `sync.ps1` check.
- **`anthropics/skills` #2221 (2026-11-16T14:22Z)** — docx/pptx/xlsx: zipfile unpack, `zip -y`, `validate.py`
  and `soffice.py` fixes. Our pin `683bc88e` is now **6 commits** behind (5 after `14`, plus this). No licence
  change.
- **`gstack` #4382, #4355, #4377, #4380, #4381, #4394, #4403, #4408** — the never-print-secrets rule loaded in
  every skill on every host with the commands it had missed; approval classes documented in the ship policy; the
  `land` command; playtest and outside-repo guides; a write-up checklist in ETHOS and the READY template;
  sixteen doc links repaired; install doc's hook count; hono bumped for five advisories.

## 9. People: two rows read — the Böckeler outlet (`martinfowler.com`) and Itamar Gilad

### Böckeler row — "which practices are *holding*?"

The outlet moved twice after `14`'s late read:

- **Matteo Vaccari, "Tests as data: ensuring AI-generated code does what we want"** (published **11 November
  2026**, `martinfowler.com/articles/tests-as-data.html`). Three claims: *"(1) when AI writes the code,
  developers become its customers; (2) therefore customer tests, not developer tests, become the primary contract
  between humans and AI; (3) moving that contract into test data rather than test code makes it easier to
  protect it from unexpected modifications by coding agents."* The evidence he opens with is an interview with
  **26 developers** at an AI-heavy organisation, asked *"do you trust our tests?"* — *"the developers invariably
  answered … I don't trust our tests that much!"*, because the agent refactors both code and tests as features
  land. On the *"test harness"* protection: *"it's possible to protect the files that we're not expecting the AI
  to change, by making them read-only in a way that the agent cannot bypass, or by running a check in CI that
  verifies what files were changed depending on the type of task. The hooks facility of coding harnesses can
  provide the model fast feedback when it attempts…"* — and he prints a four-row expectation table:

  | task class | production code changes? | test **data** changes? | test **runner** changes? |
  |---|---|---|---|
  | implementing new functionality | yes | yes | no |
  | refactoring production code | yes | no | no |
  | improving test coverage | no | yes | no |
  | improving the test DSL | no | yes | yes |

  He is explicit that the threat is cheating: *"in the rush to claim task completion, they might take shortcuts,
  such as weakening or disabling tests."*
- **Bliki: Generated Glossary** (Thu 12 Nov 2026): have an LLM generate the domain glossary so the model doing
  the work has the vocabulary it was never trained on.
- **Fragments: November 10** names a **new Thoughtworks tech radar** and *"assessing quality of agent context"*.

**Answer to the row's question:** what is holding is not the *practice* of testing but the **location of the
contract** — out of test code the agent may rewrite, into data it can be prevented from rewriting — plus an
explicit per-task-class expectation of which files may change. **What it changes here:** we have no such table.
Our gates are files; `tools/spec-baseline.txt`, `tools/check-skills-spec.py` and `tools/fixtures/` are exactly
the "test runner + data" an agent would weaken, and nothing checks that a commit which changes a gate did not
also change its fixture. Cost of the check: one CI rule on changed paths per task class, ~1 hour.

### Itamar Gilad row — "where does *evidence* outrank the plan?"

**Checked, no movement:** newest post is **2026-10-27** (*Interview with Eric Ries: AI, Founder Mode, and Why
Good Companies Go Bad*, `meta-article:published_time 2026-10-27T10:58:08Z`), which predates the row's 2026-11-11
read and was not itself read then. Its usable claims, dated:

- *"As the cost of building individual iterations or features goes down, the total cost of taking a wrong turn
  in terms of product, strategy, design or value proposition goes way up."*
- *"I know many teams that are so enamored with their ability to ship features using vibe coding, that they're
  not doing any measuring or learning at all. I even meet teams that instead of talking to customers … are using
  AI to gain feedback from simulated customers from the AI. This is incredibly dangerous."*

**Answer to the row's question:** evidence outranks the plan exactly where the plan cannot measure the cost of a
wrong turn — and a simulated customer is not evidence. **What it changes here:** nothing structural; it is the
counterweight to §5's model judges and to `#351`'s model-made labels. Our scan already treats model judges as a
liability unless κ is printed (§5, §9); this is the PM-side sentence for why.

## 10. Ranked shortlist (7)

Ranked by (value to our harness now) ÷ (cost), with the evidence item that justifies each.

1. **A baseline declaration must not authorise a pass — and the gate must fail on absence.** Both halves are
   already measured here: `15` §1's empty-repo pass (`tools/protocol-check.ps1:27,40,96`, unchanged) and #4384's
   own disclosed bypass, *"An untested diagnostic declaration authorizes verified zeros."* Fix: absence of an
   instrument this repo ships is a `Fail` naming the path; a `spec-baseline.txt` entry carries
   `measured by: <command>`. **Files:** `tools/protocol-check.ps1`, `tools/spec-baseline.txt`,
   `tools/fixtures/no-instruments/`. **Cost:** ~20 min, no inference, no new dependency. This is the only item
   that makes every other gate in this repo trustworthy.
2. **A catalogue-level *rate* bound on the skill tree, with a known-bad case** (`amd/gaia` #8289, 2026-11-15).
   Today: 60 `SKILL.md`, one 605-line body accepted in the baseline, no catalogue bound at all. Fix: fail when
   the average body or description crosses a stated line; prove it fires by fattening every description
   (~180 chars → average ~114), exactly as GAIA did. **Files:** `tools/check-skills-spec.py`,
   `tools/fixtures/bad-skills/`. **Cost:** ~30 min.
3. **A per-task-class changed-path check** (Vaccari, 2026-11-11). Our rule "never `git add -A`" is prose in
   `README.md` rule 4; the same table turns it into a check on the scan's own commit — a report-only change may
   not touch `tools/`, and a `tools/` change may touch its fixture only in the same commit with a dated note.
   **Files:** a new `tools/check-changed-paths.ps1` + README rule 4. **Cost:** ~1 h.
4. **An outcome class in `run-plan.ps1`, not just an exit code** (`inspect_ai` #6553, 2026-11-16; `11`'s CE
   #2059). Interrupted / limit / tool-error / tests-failed must not all read `"session exited N"` at
   `:1026`. **Files:** `C:/Users/kevin/iimage/scripts/run-plan.ps1`. **Cost:** ~1 h + two fixtures; the risk is
   the line's callers.
5. **The two false-positive conditions for any "test after your last edit" rule** (`gstack-evals` #356): a
   docs-only edit does not require a re-run; a background run counts once its result is read (8 of 10 and 13 of
   27 measured misses). **Files:** a rule text, if we write one; `doc-counts.ps1`'s transcript reader if we
   automate it. **Cost:** text only.
6. **A machine-readable vendor lock pinning the installed commit, written atomically** (`vercel-labs/skills`
   v1.9.0, 2026-11-16). Our three pins are prose; all three HEADs match today (`1401c8b8`, `683bc88e`,
   `8ca22dba`), which is exactly the state a lock makes durable. **Files:** `C:/Users/kevin/omp-config/sync.ps1`
   + a small lock file. **Cost:** ~30 min; the 2026-11-07 two-writers lesson applies to the lock itself.
7. **A parent watch for any worker we spawn, fail-closed** (`amd/gaia` #8306): no pid → no watch, malformed pid →
   error, shutdown through the normal path (measured 2.4 s, 176 MB and a port recovered). **Files:**
   `run-plan.ps1` if and when it dispatches more than one session. **Cost:** ~1 h; **not needed today** because
   the driver runs one task at a time.

Not on the list, with the reason: **#300's hook experiment** and **#346's plan-review eval** are the two
highest-value items in the window and neither is runnable here — $925 and ~$4,521 respectively, three frontier
models, Docker and VMs. **#351's ask ledger** has no counterpart here (our driver asks nobody). **A Jev-style
fast judge on the hot path** (#300 H3) presupposes a hook we cannot express.

## 11. Checked and nothing moved

| source | what was checked |
|---|---|
| `addyosmani/agent-skills` | **0 commits** since 2026-11-15T15:00Z; release still **0.6.16** (2026-11-14T04:33:58Z). Our pin `1401c8b8` unchanged |
| `obra/superpowers` | 0 commits; pin `8ca22dba` unchanged; still unregistered |
| `mattpocock/skills` | 0 commits (newest `4ae2317d`, 2026-10-31) |
| `EveryInc/compound-engineering-plugin` | 0 commits, no release after **v3.38.1** (2026-11-12T04:00:42Z) |
| `cursor/plugins` | **0 commits** — the first quiet day since 2026-11-11; plugin model unchanged, standing question 1 unchanged |
| `ai-evals-course/evals-skills` | 0 commits |
| `asmartbear/asb-skills` | 0 commits |
| `prime-radiant-inc/superpowers-evals` | 0 commits |
| `prime-radiant-inc/smevals` | 0 commits (reference only) |
| `agenthooksprotocol/agent-hooks-protocol` | 0 commits; still working drafts, `turn.finish.before` still observation-only |
| `dsifry/harnesseval` | 0 commits (no commit after 2026-10-27) |
| `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent` | 0 commits; first still dormant since 2026-04-20 |
| `agentskills.io` + `skills-ref` | **re-read, rules unchanged** — `description` *"Max 1024 characters"*, *"Keep your main `SKILL.md` under 500 lines"*, `compatibility` max 500. Our three measured violations stand; two accepted in the baseline |
| `anthropics/skills` | moved by one commit only (#2221, §8); no licence change; pin now 6 behind |
| `no-mistakes` release line | still **v1.111.0** (2026-11-05T14:34:33Z) |
| `inspect_ai` release line | still **0.3.290** (2026-11-14T21:14:27Z); 5 commits in window (#6543, #6539, #6540, #5765, #6553) |
| `amd/gaia` releases | newest **v0.26.0-rc30** (2026-11-15T02:48:02Z); no rc31 in window, 59 commits |
| `openalex`-style feeds | `latent.space`, `pragmaticengineer.com`, `reforge.com`, `simonwillison.net`, `lucumr.pocoo.org`, `thorstenball.com` | not re-read this scan; their rows' questions are answered in `10`–`15` and no queue row flagged movement |
| `UKGovernmentBEIS/inspect_ai` #6428 etc. | reviewed in `14`/`15`; unchanged components not re-read |

**Measured here this scan** (not from any queue row): `omp` is still **18.19.0**; the vendored tree is unchanged —
**60** `SKILL.md` files, one duplicate `name:` (`test-driven-development` in `agent-skills` and `superpowers`,
different content), all three HEADs matching the prose pins; `tools/protocol-check.ps1` is still last touched at
`4f7bed2` (2026-11-09) with its three `Pass`-on-absence branches at **lines 27, 40 and 96** (the `15` report
cited `:40`, `:93` and "arm 1" — the file has not changed since, so today's line numbers are the measured ones
and the earlier citation is off by up to 3 lines in the third arm); `tools/spec-baseline.txt` holds **2** entries
(lines 12–13) under a 10-line header; `docs/` still holds four files and `docs/EVAL-CELL.md` still does not
exist; `scripts/run-plan.ps1` last moved at `83bc7df` (2026-11-14) and its exit path still reads
`"session exited $($process.ExitCode)"` at line 1026.

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, 12 commits in window — the day.** #300 (merged 2026-11-15T20:32Z) harness mechanics: 200 SWE-rebench fixes × 3 models × 2,760 sessions + 600 best-of-2 picks; hook vs prose **+0.2 (−2.6..+2.9)** adherence, **−0.3 (−2.9..+2.3)** passes, hook fired in **22 of 600** sessions; sol CUT-CANDIDATE, Opus/particle-1 FIX-METHOD by saturation; the colour-summary scorer bug moved the end state; H2 equal at equal spend (−0.7, −2.8..+1.5, KEEP); H3 Jev **0.163×** hook time, −1.7 (−6.5..+3.3), KEEP. #356 (22:41Z) R61 ceiling check: no harder tier, hook **CUT-CANDIDATE** on Opus and Sol, rule stays prose, plus the two correction conditions. #351 (17:47Z) ask ledger: Opus −6.79 needless / **+4.76 must-ask**, guard fails, row fix-method; label audit kappa 0.49/0.55. #346 (2026-11-16T15:33Z) planted-unit plan review: 953 repos → **131 usable (0.14/repo)**, probe overstated **6×**, MDD 0.10–0.11, **$4,321/$5,280**, no CUT-CANDIDATE path. #355/#542 cost split **$880.20/$44.84** |
| `garrytan/gstack` | **moved, 10 commits, v1.99.5.0 published 2026-11-16T02:48Z.** **#4384** `/eval-plan` refuses `EVAL_JUDGE_UNCHECKED`, `EVAL_REPORT_UNPLANTED_ZERO`, `EVAL_REPORT_NO_ANSWER_ONLY`, and needs `## Decisions`; **two bypasses disclosed below the blocking floor** (declared diagnostic authorises zeros; omitted sections skip the checks). **#4400** a nightly documented never-blocking kept every main commit out of stable for **six nights**. #4382 never-print-secrets in every skill; #4355 approval classes; #4408 hono for five advisories |
| `amd/gaia` | **moved, 59 commits.** **#8289** (2026-11-15T19:51Z) the catalogue test capped a **total** (2,000 tokens, now 2,126) so every PR was red; bounded by **average line 90** and proven to bite at ~114. **#8306** (2026-11-16T03:18Z) sidecar survives a killed daemon (176 MB + port) → pid watch, exit 2.4 s later, no pid → no watch, malformed pid → error. Rest are UX/encoding fixes; still no dated artefact for the harness-improvement claim |
| `UKGovernmentBEIS/inspect_ai` | **moved, 5 commits, no release (0.3.290).** **#6543** `exclude_samples` on a finished log: `NaN` + reason + provenance, history kept, **refuses before the first edit**, `if_match_etag`, no-op when unchanged. **#6553** `turn_state` never sent `ended` when a turn exited on a limit or exception (`turn_scope` fired after the `CancelScope` block); before `started, ended, started`, after adds `ended` |
| `kunchenguid/no-mistakes` | **moved, 1 commit.** #1731 immutable caller restrictions delivered to **every** turn with run/head provenance, across retry/rerun, interleaved runs and private-daemon recovery; `PROOF_EXIT=0`; live scenarios **not driven** and said so. Release still v1.111.0 |
| `vercel-labs/skills` | **moved, release v1.9.0 (2026-11-16T10:28Z), 4 commits** — atomic serialized lockfile writes (#2750), rate-limit warning (#2761), symlinked skills dir (#2283) |
| `anthropics/skills` | **moved, 1 commit** (#2221 docx/pptx/xlsx validation); pin `683bc88e` now 6 behind |
| `martinfowler.com` (Böckeler row) | **read, moved** — Vaccari, "Tests as data" (2026-11-11): customer tests as the human-AI contract, contract moved into **data** so it can be protected from the agent, and a per-task-class expectation table for which files may change; 26 interviewed developers *"don't trust our tests"*. Bliki Generated Glossary (2026-11-12); Fragments (2026-11-10) on the new tech radar |
| `itamargilad.com` (Gilad row) | **checked, no movement** — newest post **2026-10-27** (Eric Ries interview, not read on 2026-11-11): cost of a wrong turn rises as build cost falls; *"feedback from simulated customers … is incredibly dangerous"* |
| `agentskills.io` | **re-read, unchanged** — 1024-char `description`, `SKILL.md` *"under 500 lines"* |

## 13. What this scan did not do

No clones, no installs, no builds, no third-party code run, no inference, no benchmark. `gstack-evals`' paid
results were read from their published posts and PR bodies, never re-run. `gh` was used read-only. Nothing was
written outside `C:\Users\kevin\harness-lab`; `%TEMP%\hscan` holds fetched HTML/markdown for reading only.
The only mechanical step today was reading our own instrument and tree: the gate's `Pass`-on-absence lines were
**re-read, not re-run** — `15` already measured the empty-repo pass, and re-running a check to confirm a
recorded result is what `lab-evidence-discipline` forbids.
