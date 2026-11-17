# HARNESS-NEWS-2026-11-17 — a plain request beat the engineered chain by 37.9 points, and both harnesses that gate on CI found they were reading the wrong attempt

**Scanned 2026-11-17**, window = `2026-11-16T16:15Z` → `2026-11-17T16:15Z` (since `16`'s last push `cd50af7`).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh release view`, `curl` over `raw.githubusercontent.com`,
`martinfowler.com`, `latent.space`, `simonwillison.net`, `ampcode.com` and four feeds, the `read` tool, `omp --version`,
`git -C` log/rev-parse over this repo, `C:/Users/kevin/.omp/vendor` and `C:/Users/kevin/iimage` (read only), and
`fd`/`grep`/`python` over the same trees. Nothing written outside this repository; temp files under `%TEMP%`.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose).

**Today the same lab published the result that finishes yesterday's arc, and it goes further than yesterday's did.**
`gstack-evals` **#358** (merged `2026-11-17T07:33:54Z`) put **30 real state bugs** in front of three models and asked
for a rerunnable check two ways: a plain request — *"write a test that catches this bug"* — caught the bug and tracked
the real fix about **70%** of the time, while **pstack's model-first chain managed 31%** (**P minus N −37.9 points, 95%
CI −50.0 to −26.1**), on 278 sessions. Verdict **CUT-CANDIDATE**. Yesterday a hook lost to the prose it duplicated; today
an engineered procedure lost to one sentence, on the same rig, with an interval that excludes zero. The same window
carried the second half of the lesson in three places: **#357** censused where each gstack skill has room and found
`/review`'s procedure ran **0 of 66** sessions without the contract Stop hook and **66 of 66** with it — while that hook's
switch is off by default; and `garrytan/gstack` **#4428** then *deleted* the hook item the last four reports had been
arguing about, leaving the rule as prose and adding a changelog entry the repo expects to the definition of the change.
Beside all that, **two harnesses found the same CI-gate blindness from opposite sides on the same day**: gstack **#4257**
and Compound Engineering **#2077** both learned that GitHub's check rollup is a *list of attempts*, not a verdict.

## 1. `gstack-evals` #358: the plain request beat the chain — 70% vs 31%, −37.9 points [−50.0, −26.1]

Results post `wiki/board/…-pstack-generated-checks-results/` (attachment bundle with the rescore analysis, per-arm
tables, the unit list with every cell, and `SHA256SUMS` of the private recount bundle). Setup: **30 real state bugs**,
**29 scored**, three models (Opus 5.5, GPT-6.1 Sol, particle-1), arms **P** = *"write a test that catches this bug"* and
**N** = pstack's generated-checks chain.

- **P caught the bug and tracked the real fix ~70%** of the time on each of the three models; **N managed ~31%**; the
  paired difference is **−37.9 points (−50.0 to −26.1)** for the chain.
- **Both scoring passes are reported, and the first was wrong.** The first pass omitted the section 6.5 tool mounts;
  all **278** sessions were rescored with the frozen flags and the post reports it as a deviation *after* scoring. The
  reanalysis reproduces `analysis-rescore.txt` and its JSON **byte for byte** from the private bundle at `eb4a525`.
- **Cost per catch went the same way**: summing unrounded `spend_micros` per test session (task plus wrap-up) with the
  rescored catches gives **16.8×** (Opus), **14.9×** (Sol) and **5.3×** (particle-1) the plain request's cost per catch.
- **Review corrected the shape of the claims rather than the verdict**: "of 30" became "20 or 21 of 29 scored bugs" per
  model, "3 units lost to harness gaps" became "3 sessions on one unit", and a file-name secondary was demoted to *a
  name match on new or edited files* with its denominators printed (27/17/26 and 28/27/26).
- **Same day, the same lesson from the other side of the ecosystem**: `cursor/plugins` **#1249** (2026-11-16T21:28:16Z)
  makes pstack's own skills **"shorter skill texts"** with worker.md and Opus-first routing capped at `xhigh`.

- **Applies here:** our vendored packs are the *chain* shape — 25 engineering skills that encode multi-step procedures,
  and `image-models`' gates are the plain-check shape. Nothing in our tree was measured against the alternative, and the
  only comparable published result now favours the plain check by more than ten-to-one on cost per catch. This is a
  reason to **stop adding steps to a skill when a one-line check would do**, and to say so in the skill's own text.
- **Which file changes:** no code. The rule belongs in whatever brief writes a new skill; the carrier is the vendored
  pack, which we do not edit (`C:/Users/kevin/.omp/vendor/agent-skills`). A dated note in
  `C:/Users/kevin/.omp/vendor/agent-skills/../AGENTS.md`-adjacent pin record is the honest place, not a rewrite of
  upstream text.
- **Instrument + cost:** the free, non-inferential half is the **two-arm plain-vs-chain cell** with a rescore after a
  deviation — $0 here, because the design is text. The paid half needs 30 harvested bugs and three models; not runnable
  on this box. What is cheap and directly usable: **print cost per catch beside every verdict**, because on this result
  the passes (−37.9) and the cost (5–17×) point the same way for once.

## 2. `gstack-evals` #357 (merged 2026-11-16T20:41:52Z): a room-and-exposure census of 13 skills — `/review`'s procedure ran 0 of 66 without a push, 66 of 66 with one

`wiki/board/2026-11-16-geva-544-skill-room-exposure-census.md`, built **only from sessions already held**: no new runs,
no model calls.

| skill / hook | room on a plain frontier model | did the procedure run? |
|---|---|---|
| `/review` | 3.6% of planted blocking bugs found | **0 of 66** without gstack's contract Stop hook, **66 of 66** with it (42 of those after a block) — and that hook's switch is **off by default** on gstack main |
| `office-hours` | most room measured: plain Opus let the founder answer first in **0 of 69** sessions | **0 of 18** as prose — no route that works |
| `/investigate` | told, it raised repro-before-first-edit from **39.2% to 79.5%** (**+39.9, CI +21.7 to +58.4**) | ran — but the published *pass* result for the same sessions is **+2.8 (−5.8 to +11.4)** |
| `/verify` + its Stop hook, plan-eng-review, plan-design-review, plan-devex-review, autoplan, `/learn` | no room on Opus where measured | — |
| `/ship` exposure, `/qa`, the judgment hook's room | no data | — |

Two reporting rules the post had to settle, both transferable:

1. **A per-task mean and a pooled difference are different numbers and both must be named.** Review flagged `+39.9`
   against a pooled recount of `+40.24`; the census thread ruled that `+39.9` is the mean of per-task differences over 18
   tasks (**95% bootstrap CI +21.7 to +58.4**) and stands. Our reports print one number and rarely say which.
2. **Exposure belongs in the verdict's row.** A skill that ran 0 of 66 sessions has no effect to measure — that is the
   same rule `15` §5 (gstack-evals #349) put in a preregistration, now applied retroactively to a whole catalogue.

- **Applies here:** this is the instrument we have never had and can have for free at the *design* level: for each of
  our skills, (a) what a plain model already does without it, (b) how often the procedure is observable in a transcript.
  Our driver already records a per-task transcript (`scripts/doc-counts.ps1` reads it), so (b) is a reading rule, not a
  new run. (a) is not measurable here at all — no paid arms, no benchmark — and that half should be stated as untested.
- **Which file changes:** `docs/EVAL-CELL.md` (still not written; `15` §13, `16` §4). Cheapest content now: *every cell
  states room, exposure and cost-per-outcome; a null below 80% exposure is "not exercised", not a result.*
- **Instrument + cost:** zero inference for the census half. The one thing that would break it here is pretending (a)
  exists: we have no plain-model arm, and a census without it is an exposure table, which is still worth having.

## 3. `garrytan/gstack` #4428 (merged 2026-11-17T11:13:48Z): the hook item is *deleted*, not weakened — and the skill that survives now says the opposite about CHANGELOG

The optional Stop hook (`./setup --skill-contracts`) **no longer stops a run for missing a test after the last edit**.
The reasons are yesterday's numbers, quoted in the PR: *"With /verify loaded, Opus 5.5 ran that test in 96% of runs and
GPT-6.1 Sol in 89% without the hook"* and *"the hook added between −0.5 and +2 points, with every interval crossing
zero (gstack-evals#356)"*. Three details that matter more than the removal:

- **The replacement is text plus a scope correction**: `/verify` now asks for the full check after the last edit — and
  *"a changelog entry the repo expects with a change is part of the change"*, undoing the old line that forbade `/verify`
  from editing CHANGELOG. That correction comes from #357's post-hoc lead: told to use `/verify`, **Sol wrote the expected
  changelog entry in 0 of 58 tasks against 32 of 58 untold**. A skill's text can make a model measurably *worse* at
  something the task defines.
- **The blast radius is a compatibility break, disclosed**: the checker loses that item kind and the shell-write parser
  only it used; a custom skill that still lists it reads as an invalid contract — softened the same day by **#4439**,
  which keeps the other checks and prints `SKILL_CONTRACT_SKIPPED` naming the file until it is deleted.
- **#4387 (same release) pays for discoverability with prompt budget**: *"Claude Code's skill list now says when to use
  each gstack skill … The list grows by about 840 tokens per session."*

- **Applies here:** the 840-token number is the one to hold against our own tree. Measured today: our **60** vendored
  `SKILL.md` files carry **20,445 characters of `description`** — **≈5,100 tokens** if the index is loaded whole — so one
  extra sentence per skill is roughly **+900 tokens per session**, the same order as gstack's measured cost. A "when to
  use this" line is not free; it is a permanent per-session tax on every task.
- **Which file changes:** nothing today. If our index ever grows a routing sentence per skill, the arbiter is
  `tools/check-skills-spec.py`'s catalogue measurement (shortlist item 2 in `16`, still unbuilt) — a rate bound, not a
  total, for the reason `amd/gaia` #8289 gave.
- **Instrument + cost:** a character count, ~1 minute, zero inference. The rule: **state the token cost of any index
  change in the same commit that makes it.**

## 4. The day's gate finding, twice: a check rollup is a list of attempts, not a verdict

Both harnesses gate on GitHub's checks feed and both were wrong in the same way, in opposite directions.

- **`garrytan/gstack` #4257 (merged 2026-11-17T10:03:20Z, GST-2252) — the *false green*.** *"gstack-evals#303 went
  ready with its `checks` job red, because GitHub's rollup (`gh pr checks`) and its default check-runs list only show
  each check suite's latest attempt. A rerun that creates no jobs hides the failed run before it, and a workflow run
  that fails before creating a job never appears as a check run."* `gstack-pr-wait`, `gstack-ci-gate` and the stable
  release cut now also read CI **at the commit** through the adapter `lib/ci-head-checks.ts` and **keep the worse bucket
  per check name**. Three probes at `b86d26d` confirm an unreadable read is never green. Costs, disclosed: ~6 list reads
  per poll instead of 2, and a permanent error such as a >1000-entry listing is retried as transient for ~10 minutes.
- **`EveryInc/compound-engineering-plugin` #2077 (merged 2026-11-16T21:53:55Z) — the *false red*.** The mirror image:
  `ce-babysit-pr` counted a failed first run as actionable **while its rerun was still queued or in progress**, so the
  loop sent a fix before the rerun finished; now a failed run is *held* while any run of the same check key is unfinished,
  and counts again once every run completes. Test covers IN_PROGRESS, QUEUED and the reverse case, and *"failed on the
  old script"*.
- **gstack #4434 (merged 2026-11-17T11:12:52Z) — a result cannot be un-blocked by a later line**: once any result line in
  the docs check says "blocked", no later line and no resent answer turns it into a pass, with one gap disclosed: a
  blocker written only in plain text after a passing line still depends on the resend reporting it.

- **Applies here:** our `tools/protocol-check.ps1` has no notion of attempts, so it cannot show either bug *today* — but
  the shape it does have is the *accepting* one: `tools/spec-baseline.txt` is a list of declarations that turn a measured
  violation into a pass, and an entry that stops reproducing is a **note**, not a failure. That is "keep the better
  answer per check name" with a person's signature on it. The rule from #4257 to borrow is mechanical: **when a check has
  more than one source, keep the worse answer per name**; the rule from #2077 is **hold a failure while its retry is
  unresolved, and release it when every attempt is terminal**.
- **Which file changes:** `tools/protocol-check.ps1` (the arm that reads `tools/spec-baseline.txt`: keep the worse of
  *listed* and *re-measured*, and fail on absence — the same edit `16` §10 item 1 asks for, now with the attempt rule
  beside it).
- **Instrument + cost:** ~20 minutes, zero inference. Known-bad case already exists: the accepted `description 1068 >
  1024` entry — edit the file to 1000 characters and the gate must announce the entry stale, which `15` records it does;
  the missing half is that nothing *re-measures* the number it accepted.

## 5. `garrytan/gstack` #4262 (merged 2026-11-17T09:05:25Z): `mkdir` stopped being a lock on Ubuntu 26.04, and 132 of 300 races admitted two holders — our driver's lock is the same primitive

*"Ubuntu 26.04 ships Rust coreutils (uutils) as `mkdir`, and GitHub's `ubuntu-latest` does too from 2026-11-09. That
`mkdir` exits 0 even when another process created the directory a moment earlier, so two processes could both think they
held a lock. With the real uutils 0.8.0 `mkdir`, the old pattern let two holders in on **132 of 300 races**. The helper
let in exactly one on every race. Eight parallel `gstack-config set` calls lost keys on main in **2 of 5 trials, and in 0
of 5** with this change."* The fix is one helper (`bin/gstack-lock.sh`, `gstack_lock_take`): `mkdir` is used only to make
the directory and **its exit status is ignored**; the holder is whoever creates the owner file with noclobber (`O_EXCL`);
return codes distinguish taken / held / cannot-create / cannot-write, and rc 3 removes the file and directory again. All
**26** lock sites call it, and a **source guard fails on any new lock that trusts a bare `mkdir`**.

- **Applies here:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` locks by **directory creation** —
  `New-Item -ItemType Directory -Path $path -ErrorAction Stop` at **:227**, under the comment at **:221** that says
  *"Directory creation is atomic on Windows, so it is the lock; a lock older than two minutes is stale and is cleared"*.
  That comment is the exact assumption gstack measured failing one coreutils swap away. On NTFS `CreateDirectory` fails
  with `ERROR_ALREADY_EXISTS`, so the claim is not wrong today; what #4262 shows is that **the safety of the whole claim
  rests on a property of a primitive outside our control**, and that the second half — the two-minute stale sweep — is
  the part that lets two holders through when a holder is slow rather than dead.
- **Which file changes:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` — make the owner explicit (write an owner file
  with create-new semantics, or record the holder's pid inside the directory and treat "directory exists, owner file
  absent" as *held*, never as free), and add the source guard: a new lock that does not use the helper fails.
- **Instrument + cost:** ~1 hour, no inference, no dependency. The known-bad case is a fixture that races two claims
  behind a shim which reports success on a lost create, exactly as gstack's test does; on our tree the measurable
  consequence is a **lost ledger entry**, which is the failure our own note of 2026-11-10 already describes.

## 6. `gstack-evals` #360/#361/#362: one null with a re-run harness fix, one plan that is exactly our standing question 4, one $4,680 preregistration

- **#360 (merged 2026-11-17T10:05:29Z) — the viral "state machines" prompt fixed nothing.** *"The prompt fixed no real
  bugs we could measure, and its restructuring made the next real fix slightly less likely to go through on Opus 5.5,
  GPT-6.1 Sol and particle-1, with no gain on any of them"*; verdict **CUT-CANDIDATE**, carried with a merge commit
  because *"the counted runs ran from 2b1b676 and ae596a0 … and the run records name those commits"* (a provenance rule
  we would need if we ever re-run a cell). Two harness bugs the run found were fixed in the same PR: a follow-on strip
  now removes a memory file **only if the first stage's patch created that exact file**, and *refuses* a strip path with
  a symlink in its parent chain; the base filter reads git's blob stream with `grep -a` so a binary blob can no longer
  hide base markers. **Recount over 1,482 follow-on records: nine follow-ons stripped a path, every one a top-level
  memory file, none a base file, folder or symlink path, so no published number moves.** One informational note is the
  class we keep meeting: *a strip refusal exits 3 with `E_SM_STRIP`, but callers report any nonzero exit as
  `E_SM_HISTORY`* — the outcome distinction exists and is thrown away one layer up (our `run-plan.ps1:1026` exactly).
- **#361 (merged 2026-11-17T13:59:55Z) — "which way of handing an agent test-first steps gets them followed"**, four
  arms: not at all, a skill found by its description, a gstack-shaped skill with setup first, and a **typed command that
  is only the steps**; 60 SWE-rebench bugs from 60 repositories; per-item caps $90/$170/$230/$70, launch guard stops at
  $930 all-in. No paid call runs until the caps are in approvals. **The detector is the useful artefact**: it decides
  "did the session follow the steps" from the transcript, and its named-notes list is a catalogue of the ways that
  question can be answered wrongly — *a background test run counts only once the model reads its result*; *a pass must
  select the same test the failing run selected*; *Read's line-number prefixes must come off output read through Read*;
  a bare directory operand is a selection for `pytest` but not for `unittest`; `bash -c`/`sh -c`/`docker exec` wrapped
  runs are false negatives only; `pathlib`/`shutil`/`awk -i inplace` writes are invisible. Admission after the final
  fixes moved **three sessions** — two lost a "followed" because their passing run did not select their test.
- **#362 (merged 2026-11-17T15:08:52Z) — a day-one usefulness eval preregistered at $4,680 all-in**: four planning arms
  (plain Opus, a day-one pass, a **review-only control**, `/autoplan --full`), Opus builds each plan once, Sol tries each
  hidden day-one task in a real browser. `REVIEW_LOOP: passes=4 blocking_found=12 deferred=0 noted=35 fixed=16` and three
  CRITICAL findings shipped as **named notes** under a recorded ruling, including a bearer token visible on the runner
  host's `docker exec` command line.

- **Applies here:** #361 is the closest published design to standing question 4 ("make task briefs cheaper to write
  without making outcomes worse") — it varies *how a fixed set of steps is handed over*, which is what a brief is. The
  detector catalogue is directly reusable: our `doc-counts.ps1` and any future compliance reader over transcripts must
  carry at least the background-read, same-test-selection and output-normalisation rules, or it will score honest work as
  missed.
- **Which file changes:** `docs/EVAL-CELL.md` for the design; `C:/Users/kevin/iimage/scripts/doc-counts.ps1` only if we
  ever ask it a compliance question (it currently answers "does a document's stated test count match").
- **Instrument + cost:** the detector rules are text, zero inference; the eval itself is $930–$4,680 plus Docker and
  three models — not runnable here.

## 7. `gstack-evals` #359 (merged 2026-11-17T08:03:04Z): our own pack, measured by someone else — the entry route decides whether a skill runs at all

A 282-line research post mapping gstack against **`addyosmani/agent-skills`** — our vendored pack — capability by
capability, *with file and line references at both pins* (`agent-skills 39b723ce`, `gstack main 5b4fa9ea`,
`Superpowers 22f0b463`):

- *"On Opus 5.5 a pack got used when the prompt named its command. agent-skills' bug-fix command lists its steps up
  front, and both of its smoke bug sessions wrote and ran a failing test first. Superpowers, which waits for the model to
  pick a skill, ran in **0 of 3**."* — labelled a hypothesis on 5 sessions, which is the right label.
- **19-row capability map**: entry route, gate or advice, the artifact each side leaves, and **always-loaded size
  (estimated)**. Five rows have a fair gstack-side test under their evidence bar; **none has one on the agent-skills
  side yet** — our pack is currently unmeasured by anything published.
- **What gstack should take**: *"checkable steps first in routed skills, Prove-It only after it is measured, proving
  checks can fail."* **What it should keep**: hooks, short descriptions, `/review`'s specialists.

- **Applies here:** this is the first time a third party has enumerated what our pack *is*, and the two claims that land
  are both about structure rather than content: **a skill that waits to be chosen may never run** (0 of 3), and **a
  skill whose steps are listed up front is the one that ran**. Our index already lists skills by description; the
  question this raises is whether `using-agent-skills` should hand over the *first checkable step* rather than a pointer.
- **Which file changes:** `C:/Users/kevin/.omp/vendor/agent-skills/skills/using-agent-skills/SKILL.md` if we act on it —
  which is a vendored file we deliberately do not edit; the honest place is a decision note in the pin record, once a
  measured result exists. `SOURCES.md`'s vendor surface row should name `39b723ce` as the upstream HEAD against our
  `1401c8b8`.
- **Pin correction measured today (§11):** GitHub's compare API reports our pin to upstream HEAD as **210 commits ahead,
  134 files changed** — not the **803** commits `06b` recorded on 2026-11-06. A dated correction is appended to `06b`;
  the pin is a month stale either way, and `0.6.16` (2026-11-14T04:33:58Z) is two releases past our reading.

## 8. `UKGovernmentBEIS/inspect_ai`: a zero must come from the task's own scorers, an eval log was leaking MCP credentials, and a skill installer now runs inside a sandbox

17 commits, no release (still **0.3.290**, 2026-11-14T21:14:27Z).

- **#6579 (2026-11-17T02:53:59Z)** — step 3 of `design/zero-and-exclude-samples.md`: `empty_attempt()` (a solver that does
  nothing, so `Task.setup` still runs) plus `zero_samples(log, empty, samples, provenance)`, which copies the empty
  attempt's scores onto the target sample with reason `"zeroed"`, keeps the earlier score in `Score.history` and
  recomputes metrics from the header. *"What a failure is depends on the task's scorer … so the zero has to come from the
  task's own scorers."* Every refusal precedes the first edit: an empty attempt that errored or hit a limit, a value or
  answer equal to `"UNCHANGED"`, and — the sharp one — a score name the target holds and the empty attempt does not
  produce. `inspect log zero` writes in place under `if_match_etag`.
- **#6492 (2026-11-16T22:02:53Z) — a credential in the record, three times per sample.** With `execution="remote"` MCP,
  `authorization=`/`headers=` were written in plaintext to the eval log in `ModelEvent.tools[].options.headers`, in
  `StateEvent` tool snapshots, and in the recorded provider request (`mcp_servers[].authorization_token`); *"Anyone who
  receives a log from such a run … gets a working token for that MCP service."* Since **0.3.123**. Now redacted to
  `"<redacted>"` with names kept, a `"<redacted>"` value is refused if passed back to a provider, and **logs written
  before this change still contain the credentials — users who shared them should rotate them.**
- **#6519 (2026-11-17T02:55:45Z)** — a sentinel sidecar can escalate a tool call **to a person**; the question appears in
  Inspect's approval UI, the judged reply is fetched under the same `x-irid` so the provider is not called twice, and
  *"the time a person takes to answer is not counted toward the call's `timeout`. The sample's `time_limit` still counts
  it."* Working time is the model's sends; a person and the sidecar's judging count as waiting.
- **#6583 (2026-11-17T13:53:02Z)** — `install_skills()` exists and now works inside a `sandbox_identity()` scope on
  images whose `WORKDIR` the member cannot enter. **The eval harness has first-class skill installation into a sandbox**
  (the module has moved since at least #5909, 2026-10-23).

- **Applies here:** three rules, no code. (i) #6579: **a zero needs an instrument that could have produced a non-zero** —
  the same rule `16` §5 took from `EVAL_REPORT_UNPLANTED_ZERO`, here implemented as "reuse the task's own scorers".
  (ii) #6492: our reports and ledgers are the shared artefact; a token in a committed note is the same defect, and the
  honest remedy is the one printed there — **rotate, do not redact retroactively**. (iii) #6583: the missing half of
  "grade a skill pack" is now plumbing that exists in the runner we would use.
- **Which file changes:** `tools/protocol-check.ps1`'s baseline arm (i); nothing for (ii) but the rule in `README.md`
  rule 5's neighbourhood — a scan may quote a path, never a value; `docs/EVAL-CELL.md` (iii).
- **Instrument + cost:** (i) ~20 minutes; (ii) a grep for key-shaped strings in a report is not a gate worth writing —
  the durable fix is that we never paste a value; (iii) still needs tasks and paid models, so design only.

## 9. `amd/gaia` v0.26.0, Compound Engineering's two nulls with eval cells, and catalogue churn

- **`amd/gaia` #8403 (2026-11-17T09:52:01Z)** merges **"Release v0.26.0"** after 32 release candidates; the releases API
  still lists `v0.26.0-rc32` (2026-11-16T20:21:10Z) as newest, so the tag's page has not published yet — recorded as a
  stamp without a page, the same lag `14` §8 documented for gstack. Flagship agent **0.3.6** (#8404, hashes #8410).
  **#8330 (2026-11-17T00:32:11Z)** is the day's clean containment fix: file tools already refused a file that *is* a
  credential file under another name, but the shell's checks went by **name and symlink target only**; they now compare
  the file itself, so a hard link to `~/.ssh/…` is refused, with *"a 21,000-file recursive search costs 0.16 s to check
  instead of 0.14 s"* and six of seven new tests failing on main. **#8365** replaces a transport error with *"say Node.js
  or uv is missing"* — a fallback that announces itself.
- **`EveryInc/compound-engineering-plugin`, 5 commits, no release (v3.38.1).** **#2078 (2026-11-16T21:52:51Z)** — *"When
  a property depends on more than one guard in the code … count a check or regression test as proven only after it fails
  with **each guard broken alone**."* Its own eval is an honest null: six rows, pre `8d2a49cd8` vs post on Claude and
  Codex, one trial each, *"no regression, and no proven improvement"* — because *"both models catch the uncovered coupon
  guard without the rule"*, and *"a fixture where a capable model misses the second guard unaided is still open
  follow-up"*. **#2080 (2026-11-17T01:11:03Z)** — `ce-debug` now fixes *every* site repeating the root-cause mistake:
  **0 of 2 → 3 of 3** on Claude, 2 of 2 → 3 of 3 on Codex, and a look-alike that is correct must stay unchanged. The
  fixture itself had to be rebuilt: *"A first fixture put the siblings beside `orders.js` with the identical
  expression. The pre arm passed on both hosts because agents read every file in that small directory."* All 37
  existing rows re-ran: **73 of 74 graded cells pass**, the one failure being an exact-match grade rejecting a right
  answer with its reason on the same line.
- **`cursor/plugins`, 16 commits, catalogue churn plus pstack #1249** (shorter skill texts, worker.md, Opus-first routing
  capped at `xhigh`). Plugin model unchanged; standing question 1 unchanged.
- **`vercel-labs/skills`, 1 commit** (`#2765`, refactor); release still **v1.9.0** (2026-11-16T10:28:13Z).

- **Applies here:** #2078's rule is exactly what our `tools/check-skills-spec.py` and `protocol-check.ps1` need — *one
  broken guard is not a proof* — and its null is the reason to state it as a rule rather than a new instrument. #2080's
  fixture lesson is the fixture-space form of `08`'s disease: **a fixture small enough that the agent can read everything
  cannot show a difference.** Our `tools/fixtures/bad-skills/` is 2–3 files, which is fine for a *parser* test and
  useless for any behavioural one.
- **Which file changes:** `tools/fixtures/` (a note in its README-ish comment: behavioural fixtures need enough
  surrounding code that an agent cannot pass by reading it all).
- **Instrument + cost:** text only. The measured cost of a fixture that cannot fail is a shipped rule that changes
  nothing, which #2078 paid for and reported.

## 10. People: two rows read — the Böckeler outlet (`martinfowler.com`) and Latent Space

### Böckeler row — "which practices are *holding*?"

**Moved: Unmesh Joshi, "Deterministic Simulation Testing", `martinfowler.com`, published 17 November 2026** (reviewed by
Martin Fowler, Rebecca Parsons, Will Wilson, Joran Dirk Greef). Not an AI article, and the transferable part is the
*enforcement design*, not the technique:

- The method: replace clocks, network and disk with simulated components under one single-threaded loop, seeded fault
  injection, and *"every execution reproducible"* — against chaos engineering, whose question is availability, not
  correctness: *"A system can restart pods, keep serving traffic, and stay within latency limits while still violating
  the semantics the client depends on."*
- **Six strict coding rules** (no system clock, no unseeded randomness, no threads or standard futures, no direct network
  or disk I/O, no iteration over unordered collections — hence `LinkedHashMap`/`LinkedHashSet`, no cross-thread callbacks
  across the seam) and the sentence that makes it a harness rule for us: *"Because even a single usage of `HashMap` or
  `System.currentTimeMillis()` inside a message handler will silently break the replayability guarantee when a rare fault
  sequence hits that code path later — **relying on developer discipline or code reviews to enforce these rules does not
  scale.**"*
- The enforcement is two layers: a **static fitness function** (`DeterminismRulesTest` with ArchUnit, run every build, for
  the five rules bytecode can see) and a **runtime thread-confinement check** for the one it cannot.
- On LLMs, the claim that lands on us: the deterministic harness is *"a harness that allows using LLMs as a natural-
  language interface to build and explore systems"* — an LLM translating a book diagram into an executable scenario. The
  scenario is checkable *because* the harness is deterministic; the generated test is not trusted, the harness is.

**Answer to the row's question:** what is holding is not a testing practice but the **seam plus the fitness function** —
the rule enforced statically, because prose and review do not scale. **What it changes here:** our own determinism
preconditions are unguarded — a report that stamps local time, a checker whose output depends on a terminal colour
(`16` §1.1), a path that resolves differently under PowerShell 5 vs 7. Each is a one-line static check away from being
caught, and none exists. Cost: ~1 hour for a `tools/check-determinism.ps1` over `tools/*` with a fixture that trips it.

### Latent Space row — "which harness patterns are being productised?"

**Read, intro only, and recorded as such:** "Cloudflare Joins the Jevolution and Labels Itself a Neolab"
(2026-11-17T15:00Z) is paywalled past the first paragraph, which reports a talk at the AI Engineer Code Summit by
Michelle Chen (Cloudflare's AI Platform) launching two **System One** models — `Clef`, *"a decision model directly
inspired by TypeSafe AI's revolutionary Jev model"*, and `Clairic`, an extractor. **Answer, from what is readable:** the
pattern being productised is the **decision model as infrastructure** — routing and classification in milliseconds — which
is the same shape `13` §1 measured as a 29.7% cost *increase* in front of an agent and `16` §1.3 measured as a KEEP when
used as a fast judgment hook (0.163× the hook time, 361 ms vs 2,090 ms). **No claim beyond the intro is recorded.**
`newsletter.pragmaticengineer.com` published twice in the window ("Inference engineering for software engineers",
2026-11-17; "Software engineering after code becomes cheap" with Satya Nadella, 2026-11-16) and neither was read — the
two-person budget is spent, and the first is about serving rather than harness shape.

## 11. Ranked shortlist (7)

Ranked by (value to our harness now) ÷ (cost), with the evidence that justifies each.

1. **Make the gate fail on absence, re-measure every baseline entry, and keep the worse answer per check.**
   Now three sources agree: `15` §1's empty-repo pass (`tools/protocol-check.ps1:27,40,96`, unchanged since `4f7bed2`),
   gstack **#4384**'s disclosed bypass, and today's **#4257** (*"keep the worse bucket per check name"*) with **#2077**'s
   converse (*hold a failure while its retry is unresolved*). **Files:** `tools/protocol-check.ps1`,
   `tools/spec-baseline.txt` (`measured by: <command>` per entry), `tools/fixtures/no-instruments/`. **Cost:** ~30 min,
   no inference. Every other gate here is only as good as this one.
2. **An owner file inside the plan lock, and a source guard against bare `mkdir` locks** (gstack **#4262**, 2026-11-17:
   132 of 300 races admitted two holders under uutils `mkdir`; 2 of 5 trials lost keys, 0 of 5 after). Ours is
   `New-Item -ItemType Directory` at `run-plan.ps1:227` with a two-minute stale sweep. **Files:**
   `C:/Users/kevin/iimage/scripts/run-plan.ps1`. **Cost:** ~1 h + a race fixture behind a shim; the failure it prevents
   is a lost ledger row, not a crash.
3. **State room / exposure / cost-per-outcome in every cell, and cost per catch beside every verdict** (gstack-evals
   **#357**, **#358**). Cheapest content for the still-missing `docs/EVAL-CELL.md`, and the rule that would have stopped
   `06d`'s headline: a null below 80% exposure is "not exercised". **Files:** `docs/EVAL-CELL.md`. **Cost:** text, 1 h.
4. **One broken guard is not a proof — and a behavioural fixture must be big enough to fail** (CE **#2078**, **#2080**).
   Applies to `tools/check-skills-spec.py` and `tools/fixtures/`. **Files:** the checker's self-test and
   `tools/fixtures/bad-skills/`. **Cost:** ~30 min for the rule and a note; the behavioural half needs tasks, so it stays
   a rule.
5. **An outcome class on `run-plan.ps1:1026`, not just an exit code** — still open from `16` §10 item 4, and today
   gstack-evals #360 shipped the same defect as an informational note (*a strip refusal's `E_SM_STRIP` reported by callers
   as `E_SM_HISTORY`*). **Files:** `C:/Users/kevin/iimage/scripts/run-plan.ps1`. **Cost:** ~1 h + two fixtures; the risk
   is the exit line's callers.
6. **A determinism fitness function over `tools/*`** (Joshi/Fowler, 2026-11-17: *"relying on developer discipline or code
   reviews to enforce these rules does not scale"*; enforcement is a static ArchUnit suite plus one runtime check).
   Ours: no local-time stamps in verdicts, no terminal-colour-dependent parsing, no encoding-dependent reads.
   **Files:** a new `tools/check-determinism.ps1` + a fixture that trips it + a line in `protocol-check.ps1`. **Cost:**
   ~1 h, no inference.
7. **A machine-readable vendor lock pinning the installed commit** — unchanged from `16` §10 item 6, and today's
   measurement gives it teeth: our pin is **210 commits** behind upstream (`39b723ce`), not the 803 `06b` recorded, and
   two releases (`0.6.15`, `0.6.16`) past it. **Files:** `C:/Users/kevin/omp-config/sync.ps1` + a lock file. **Cost:**
   ~30 min.

Not on the list, with the reason: **#361's delivery-route eval** ($930 all-in) and **#362's day-one eval** ($4,680) are
preregistrations, not results, and neither is runnable here. **#358's pstack cell** needs 30 harvested bugs and three
paid models. **#359's capability map** is a reading of two packs, not an instrument. **#6519's human-review path** has no
counterpart: our driver asks nobody and blocks instead.

## 12. Checked and nothing moved

| source | what was checked |
|---|---|
| `addyosmani/agent-skills` | **0 commits** in the window; HEAD `39b723ce` (2026-11-17); compare pin→HEAD = **210 commits, 134 files** (correction to `06b`'s 803, appended there today); release still **0.6.16** (2026-11-14T04:33:58Z) |
| `anthropics/skills` | 0 commits; pin `683bc88e` now **6** commits behind; no licence change |
| `obra/superpowers` | 0 commits; pin `8ca22db` (2026-09-25) unchanged; still unregistered |
| `mattpocock/skills` | 0 commits (newest `4ae2317d`, 2026-10-31) |
| `kunchenguid/no-mistakes` | 0 commits; release still **v1.111.0** (2026-11-05) |
| `ai-evals-course/evals-skills`, `asmartbear/asb-skills` | 0 commits |
| `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals` | 0 commits (reference only) |
| `agenthooksprotocol/agent-hooks-protocol` | 0 commits; `turn.finish.before` still observation-only |
| `dsifry/harnesseval` | 0 commits (no commit after 2026-10-27) |
| `multica-ai/andrej-karpathy-skills` | 0 commits; dormant since 2026-04-20 |
| `georgewangyu/GeorgeCodingAgent` | 0 commits |
| `affaan-m/ECC` | ≥100 commits (API page cap); the five most recent are all its own hook linter (`validate-duplicate-hook-events`, matcher IDs in unwrapped hook maps, context-gate cwd fixtures), which is not the row's question, so nothing was read in full |
| `agentskills.io` + `skills-ref` | **not re-read today** — no commit to the spec since 2026-08-04 and the last four scans found it byte-identical; our three measured violations stand, two accepted in the baseline |
| `simonwillison.net` | **checked, no instrument**: newest entries are releases (`llm 0.37.3`, 2026-11-16T23:57Z; `datasette 1.0a43`, 2026-11-15) and *Quoting Go Proverbs* (2026-11-17T06:16Z), which is a quotation, not a tool |
| `itamargilad.com`, `reforge.com`, `svpg.com`, `lennysnewsletter.com`, `shreyasdoshi.com`, `producttalk.org`, `asmartbear.com`, `tidyfirst` | not re-read this scan; their rows' questions are answered in `09`–`16` and no queue row flagged movement |
| `thorstenball.com` / `ampcode.com` | **checked, nothing for the row's question**: newest Amp item is **"Boxes"** — always-on VMs you deploy to, *"no containers or other abstractions involved. A box truly is… just a computer"*, billed per minute from $18/30 days. Productisation of deployment, not a claim about what a loop must not do; no date printed on the page |
| `openai`/`anthropic` first-party skill repos beyond `anthropics/skills` | not on the queue, not swept |

**Measured here this scan** (not from any queue row): `omp` is still **18.19.0**; the vendored tree is unchanged — **60**
`SKILL.md` files, the same single duplicate `name:` (`test-driven-development` in `agent-skills` and `superpowers`), all
three HEADs matching the prose pins (`agent-skills 1401c8b8`, `anthropic-skills 683bc88e`, `superpowers 8ca22dba`), and
**20,445 characters of frontmatter `description`** (≈5,100 tokens) across the 60, which is the number gstack's +840-token
measurement (§3) is comparable to. `tools/protocol-check.ps1` is still `4f7bed2` (2026-11-09) with its three
`Pass`-on-absence branches at **lines 27, 40, 96**; `tools/spec-baseline.txt` still holds **2** entries; `tools/fixtures/`
holds `bad-skills/` and `not-a-skill-name/` and **no `no-instruments/`**; `docs/` still holds four files and
`docs/EVAL-CELL.md` still does not exist; `scripts/run-plan.ps1` still `83bc7df` (2026-11-14), its lock still
`New-Item -ItemType Directory` at **:227** under the *"Directory creation is atomic on Windows"* comment at **:221**, and
its exit path still `"session exited $($process.ExitCode)"` at **:1026**.

## 13. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, 13 commits — the day.** **#358** (07:33Z) pstack generated-checks: plain request ~**70%**, chain ~**31%**, **−37.9 (−50.0..−26.1)**, 278 sessions, **CUT-CANDIDATE**; cost per catch 16.8×/14.9×/5.3×; first pass omitted section 6.5 mounts and all 278 were rescored, reanalysis byte-identical. **#357** (2026-11-16T20:41Z) census: 13 skills, `/review` procedure **0 of 66** without the contract hook / **66 of 66** with it (42 after a block, hook off by default), office-hours 0 of 69 room and 0 of 18 as prose, `/investigate` repro-first **39.2→79.5%** (+39.9, +21.7..+58.4) against a **+2.8** pass result, no room for `/verify`+hook/plan-*/autoplan/`/learn`, per-task mean vs pooled recount ruled +39.9. **#360** (10:05Z) state-machines prompt null, **CUT-CANDIDATE**, plus two harness fixes and a recount over 1,482 follow-on records moving no published number. **#361** (13:59Z) delivery-route prereg: four arms for handing over test-first steps, 60 units, caps $560 / $930 all-in, detector with ~15 named false-positive classes. **#362** (15:08Z) day-one usefulness prereg, $4,680 all-in, review-only control, 12 blocking found / 16 fixed / 35 named notes. **#359** (08:03Z) gstack-vs-agent-skills map at pins `39b723ce`/`5b4fa9ea`/`22f0b463`, 19 rows, entry route decides usage (Superpowers 0 of 3), five testable rows, none on our pack's side |
| `garrytan/gstack` | **moved, 29 commits; v1.100.0.0 published 2026-11-17T14:10:34Z.** **#4428** deletes the Stop hook's test-after-last-edit item (Opus 96% / Sol 89% without it; hook −0.5..+2 crossing zero) and makes an expected changelog entry part of the change (Sol 0/58 told vs 32/58 untold); **#4439** keeps other contract checks and prints `SKILL_CONTRACT_SKIPPED`. **#4257** reads CI every attempt at the commit and keeps the worse bucket per check (a jobless rerun hid a red check; ~6 reads/poll now). **#4262** `mkdir` is not a lock on Ubuntu 26.04 (132 of 300 races; 2 of 5 trials lost keys → 0 of 5) via `bin/gstack-lock.sh` + a source guard. **#4434** blocked cannot be overridden by a later line. **#4387** when-to-use per skill, **+840 tokens/session**. **#4273** three-line report headers |
| `amd/gaia` | **moved, 23 commits.** `#8403` merges **Release v0.26.0** (2026-11-17T09:52Z) after 32 RCs — the releases API still lists `v0.26.0-rc32` as newest; flagship agent 0.3.6 (#8404/#8410). **#8330** shell searches now compare the file itself, so a hard link to a credential file is refused (7 tests, 6 failing on main; 21,000-file search 0.16 s vs 0.14 s). **#8365** names the missing runtime instead of reporting a transport error |
| `UKGovernmentBEIS/inspect_ai` | **moved, 17 commits, no release (0.3.290).** **#6579** step 3 of zero-and-exclude: `empty_attempt()` + `zero_samples()`, reason `"zeroed"`, history kept, refusals before the first edit, `if_match_etag`. **#6492** remote MCP `authorization`/`headers` were written in plaintext to eval logs 3× per sample since 0.3.123 — now `"<redacted>"`, `"<redacted>"` refused as a credential, old logs still leak (rotate). **#6519** a sentinel sidecar can ask a person about a tool call; the person's time is not the call's timeout, the sample's `time_limit` still is. **#6583** `install_skills()` works inside a sandbox identity scope (first-class skill install in the eval harness) |
| `EveryInc/compound-engineering-plugin` | **moved, 5 commits, no release (v3.38.1).** **#2077** holds a failed check while its rerun is queued/in progress (IN_PROGRESS + QUEUED tests, failed on the old script). **#2078** a property resting on several guards is proven only if each guard broken alone fails the check; its eval is an honest null (6 rows, "no regression, no proven improvement"). **#2080** `ce-debug` fixes every site repeating the root-cause mistake (0/2→3/3 Claude, 2/2→3/3 Codex; look-alike must stay unchanged; fixture rebuilt because agents read the whole small directory; 73 of 74 cells pass) |
| `cursor/plugins` | **moved, 16 commits** — Close, FactSet, SAP S/4HANA, Uber Courier, Hospitable, Google Search Console, Redo plugins, plus **pstack #1249** shorter skill texts + Opus-first routing capped at `xhigh`. Plugin model unchanged; standing question 1 unchanged |
| `vercel-labs/skills` | **moved, 1 commit** (`#2765` refactor); release still **v1.9.0** (2026-11-16T10:28Z) |
| `addyosmani/agent-skills` | **0 commits**, but the pin comparison is corrected: **210 commits / 134 files** ahead of `1401c8b8`, not 803 (see `06b`) |
| `anthropics/skills` | **0 commits**; pin `683bc88e` 6 behind |
| `martinfowler.com` (Böckeler outlet) | **read, moved** — Unmesh Joshi, "Deterministic Simulation Testing" (**17 November 2026**): simulated clock/network/disk under one loop, seeded faults, replayable executions; **six strict coding rules**; *"relying on developer discipline or code reviews to enforce these rules does not scale"*, so ArchUnit `DeterminismRulesTest` runs every build plus a runtime thread-confinement check; and the LLM claim — the deterministic harness is what makes an LLM's generated scenario test checkable |
| `latent.space` (swyx row) | **read (intro only, paywalled)** — "Cloudflare Joins the Jevolution and Labels Itself a Neolab" (2026-11-17T15:00Z): Clef (a decision model inspired by Jev) and Clairic (an extractor) at the AI Engineer Code Summit; the productised pattern is the decision model as infrastructure. Nothing beyond the intro recorded |
| `simonwillison.net` | **checked, no instrument** — releases only, plus a quotation entry (2026-11-17T06:16Z) |
| `ampcode.com` (Ball row) | **checked, no finding for the row's question** — newest item "Boxes" (no printed date): always-on VMs, *"no containers … just a computer"* |

## 14. What this scan did not do

No clones, no installs, no builds, no third-party code run, no inference, no benchmark. `gstack-evals`' paid results
were read from their PR bodies and published posts, never re-run. `gh` was used read-only. Nothing was written outside
`C:\Users\kevin\harness-lab`; `%TEMP%` held fetched HTML/markdown for reading only. No instrument was re-run to confirm a
recorded result — `15` already measured the empty-repo pass, and the gate's `Pass`-on-absence lines were **re-read, not
re-executed**. The one measurement this scan made and `06b` did not is the pin comparison in §7, taken from GitHub's
compare API today; it is a correction of an arithmetic claim, not of a verdict.
