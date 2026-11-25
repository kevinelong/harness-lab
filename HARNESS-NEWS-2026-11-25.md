# HARNESS-NEWS-2026-11-25 — every judged number was checked against labels other models made, and the two that failed took their results with them

**Scanned 2026-11-25**, window = `2026-11-24T16:15Z` -> `2026-11-25T16:15Z` (since `24`'s report was written).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack-evals`, `garrytan/gstack`, `garrytan/g-harness-evals`,
`amd/gaia`, `UKGovernmentBEIS/inspect_ai`, `kunchenguid/no-mistakes`, `EveryInc/compound-engineering-plugin`, `cursor/plugins`,
`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`, `mattpocock/skills`,
`agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`,
`prime-radiant-inc/*`; `curl` over eleven feeds/pages (Willison's post, Ronacher's post, Fowler, Gilad, SVPG, Latent Space,
Pragmatic Engineer's essay page); `omp --version`; `find`/`grep`/`python` over `C:/Users/kevin/.omp/vendor` (60 `SKILL.md`
frontmatter) and `C:/Users/kevin/iimage` (read only); `powershell -File tools/protocol-check.ps1` twice, once against a
throwaway empty directory inside this repo (removed). Nothing written outside this repository.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images leaked the
answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two harnesses found the gate
defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point lost to prose), `17` (a plain
request beat the chain), `18` (the described route measured 0 of 60), `19` (the route is a line before the turn), `20` (the
route improved, the outcome did not), `21` (the front page lost the claim), `22` (an ordering description over-fires), `23`
(a helper's refusal scored as non-exposure), `24` (the repair ran in 104 of 104 and named fewer flaws).

Pages read first-hand, one per claim family below: https://github.com/garrytan/gstack-evals/pull/452 ,
https://github.com/garrytan/gstack-evals/pull/453 , https://github.com/garrytan/gstack-evals/pull/454 ,
https://github.com/garrytan/gstack-evals/pull/458 , https://github.com/garrytan/gstack-evals/pull/459 ,
https://github.com/garrytan/gstack-evals/pull/455 , https://github.com/garrytan/gstack-evals/pull/461 ,
https://github.com/garrytan/gstack/pull/4824 , https://github.com/garrytan/gstack/pull/4797 ,
https://github.com/garrytan/gstack/pull/4793 , https://github.com/garrytan/gstack/pull/4826 ,
https://github.com/amd/gaia/pull/8963 , https://github.com/amd/gaia/pull/8959 , https://github.com/amd/gaia/pull/8971 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6771 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/6769 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6751 , https://simonwillison.net/2026/Nov/24/llm-inflection-points/ ,
https://lucumr.pocoo.org/2026/11/25/poisoning/ .

**The day is one question asked four ways: what was the judge checked against, and by whom?** `gstack-evals` **#452**
(merged `2026-11-25T03:31:09Z`) marks every judged number in the lab's posts that no person has checked: quality numbers
"now read 'one model's opinion, unchecked'", known-answer numbers read "judge checked against model labels only". It also
fixes three claims that said a judge was hand-checked when the labels came from a model — *"the day-one post's 'blind hand
labels' were made by a Claude Opus 5.5 subagent"*, and the eng-review stage-1 "FLOOR on a checked judge" rested on gold
made by GPT-6 Astra and Opus 5.5, with Astra also the judge. **#453** (04:21:25Z) then makes a new plan name its label
source, and its own review found the check was *a word list*: `particle-ai/particle-1`, `DeepSeek V4.1 Flash`, `ChatGPT`,
`gpt5`, `o3` and "an AI" all still pass while a correct line that mentions "the model" fails closed. **#454** (05:01:49Z)
replaces it with one fixed word (`people`, `construction`, `rule`), drops the model-name list, and adds `scripts/wiki.ts`
to the risk paths that force a full-depth review — *"a change to the code behind wiki:check ... gets a full-depth review"*.

**Then the same morning the checks landed, and two of them failed.** **#458** (07:09:47Z) had Gemini 4 Neon, a third lab,
check each judge: R2's same-bug matching passed at **kappa 0.95 (0.85-1.0)**; **R2 adjudication scored 0.0**, so the new
blocker +0.64, the false blockers, the 49 upheld findings and the adjudicator table are **withdrawn**; R1 adjudication
narrow-passed at 0.65; stacks round 1 adjudication scored **0.254**, withdrawing tstack's 0.78-against-0.25. **#459**
(08:35:20Z) extended the check to three more result sets: trust-but-verify's Opus judge passed at 0.771; its **Sol judge
failed at 0.52 as frozen** and reached 0.774 only after rerunning ten empty or unparseable replies, *"decided after the
fact"*, so every Opus row carries both readings; Jev's relationship labels matched one person at 1.0 on 40 items, while
its recommendation judge at 0.619 on **37 items, under the stated minimum of 40, is not counted**. Neon's calls cost
$6.78 for #458 and $25.03 for #459, $31.81 of a $150 cap in all, and **Neon did not rescore any arm** — this is a check of
the instrument, not a rerun of the comparison.

**And one number in that correction does not match its own diff**: #452's summary says *"18 merged posts move to status
superseded"*, while its documentation section says the correction post *"lists 24 superseded posts"*. Both are in the same
merged PR. Nothing in this scan resolves which is right; what it shows is that a provenance change is exactly the kind of
edit a count-check should cover, and no count-check ran on it.

## 1. What the anchors caught that kappa alone hid

`gstack` **#4824** (merged `2026-11-25T09:04:04Z`) lets `/eval-plan` accept labels made blind by a third-family model — but
only with anchors the labeller must clear first. The ruling it implements (R126, Garry, 2026-11-25): *"Nah let's just use
Gemini neon as another model here and don't use humans"*. The reason anchors exist is a measured failure on the /cso
check: Neon said yes on **only 1 to 2 of 12 oracle anchors** and "can't tell" on **25 to 32 of 104** reports, *"while
agreeing on the reports it answered: agreement alone hid the failure and the anchors caught it"*.

The mechanics are worth copying exactly: `labels-by:` takes `people` (default), `construction`, `rule`, or
`provider/model`; a model needs `label-kind: code`, `blind: yes`, `anchors: <n>`, `anchor-pass: <k>`,
`anchors-digest: <hex>`, and a family shared by neither the judge nor any arm; `anchors --hash` prints the digest of the
frozen `{"id","expected"}` rows; labels count only when the anchors hash to the frozen digest, number exactly `anchors:`,
and at least `anchor-pass:` are right — *"a 'can't tell' is a miss"*. `results --check` refuses a model-labelled judge
whose report omits *"judge checked against <model>, a third model, not against people"*. Count and bar unchanged (100
labels, kappa 0.6). Recorded notes: anchor answers are compared as exact strings, `--anchors` is silently ignored when the
plan has no model labeller, and `label-kind`/`blind` are taken on the plan's word.

**Does it apply here?** Yes, and it names a hole we have: our gate checks a **known-bad** fixture and has no known-good
anchors, so a checker that rejects everything and a checker that rejects the right thing are indistinguishable to it. The
anchors are the missing half, and they cost nothing to add: three files we already trust (`tools/fixtures/bad-skills` must
fail, an unchanged vendored skill must pass, the baseline's two accepted rows must be reported as accepted *not* as new).

**Files**: `tools/protocol-check.ps1` (a `anchors: 3/3` line printed with the summary); `tools/fixtures/good-skills/`
(the known-good anchor tree, one file).
**Instrument**: `protocol-check.ps1 -Repo <this repo>` must print how many anchors ran and how many passed; today it prints
neither.
**Cost**: about an hour, no model spend.

## 2. A stop is a finding, and it carries its supply

`gstack-evals` **#455** (merged `2026-11-25T06:24:20Z`) is a write-up of an eval that never ran a paid call: State
Machines review stopped on **supply**. The detector fires on **3 of 36 confirmed state bugs (95% interval 3-22%)** and on
**6 of 222 candidate changes**; the projected counted run is **19 units against a preregistered floor of 20**; GPT-6.2 Sol
cannot be tested at the gstack pin (`review-army.ts:343`); the parent PR **#451 closed unmerged** and its branch is kept for
the reusable `bic.ts` fixes. Its open notes say what the post cannot: *"dispatch when the detector can't tell was never
measured"*, and the rebuild lesson does not warn that a stale `.rej` beside a patched file is treated as a fresh reject.

**#461** (merged `2026-11-25T13:22:35Z`) is the confound check on every skill result already published: split finished
skill-versus-plain comparisons by each task's public date against documented training cutoffs. The finding is a limit, not
a result — *"Only two Opus 5.5 comparisons have usable strata on both sides of the cutoff, and they disagree, so these
results can't tell whether tasks were in a model's training data"* — with post-cutoff strata holding 1 to 7 discordant
pairs each and particle-1 having *"no verified exposure split"* (a preregistration is not a call). Its review trail ends
with a line worth quoting: *"No person has read any head."*

**Does it apply here?** Two things, both cheap:

1. **Our queue records no stops.** A source we check and find nothing in is recorded as "checked, zero commits"; a source
   we could not evaluate has no row shape at all. `#455`'s shape is a row that says what was tried, what the supply was,
   and what would reopen it.
2. **The training-cutoff question has never been asked of our own lab numbers.** Our local-model comparisons
   (`local-llm-lab`) and our skill-lift readings are all on tasks written on this machine, which is the *good* case — but
   our report list quotes external evals whose tasks predate model cutoffs, and no row carries that caveat.

**Files**: `SOURCES.md` (a `stopped on supply` state for a queue row, distinct from `checked, nothing moved`);
`HARNESS-NEWS-<date>.md` template in `README.md` (a one-line `cutoff:` field in the shortlist template).
**Instrument**: none; it is a record shape.
**Cost**: minutes per scan.

## 3. `gstack` #4797 / #4793 / #4826: the identity of what is scanned, and the flag that was removed rather than repaired

- **#4797** (merged `2026-11-25T13:00:02Z`): `/cso --comprehensive` now **refuses** an npm app whose installed packages do
  not match `package-lock.json`, *"naming the package and what differs"*, because *"the dependency scanners read package
  versions from the lockfile"* and a drifted tree makes them report packages that are not there. It compares name and
  version the way npm records versions (`v1.2.3` matches `1.2.3`), walks each package's own `node_modules` including
  bundled ones, refuses an unlisted directory or symlink, allows a lock entry npm skipped (a platform-specific optional
  dependency), and cuts the printed installed values to 80 characters. 165 focused tests pass; the fixture that moved its
  helper under `node_modules/.cache` is the tell that the check is real.
- **#4793** (merged `2026-11-24T18:45:34Z`, Windows): a `python3` that is the **Microsoft Store alias exits 49**, so
  `gbrain-refresh` read a healthy brain as missing and **deleted the brain-aware skills on every update**; it now takes the
  first of `python3`/`python` that actually runs, and when state cannot be read at all, leaves the existing render exactly
  as it is. Same PR: *"Git Bash keeps only the first 8,186 characters of a `bash -c` argument"*, the reporter's measurement
  on Git for Windows 2.53, and gstack states it has *"no Windows machine to confirm it"*; long test lists are split to fit
  and an over-length command is refused with *"argument list too long for Git Bash"*.
- **#4826** (merged `2026-11-25T14:36:32Z`): the bought extra review rounds are **deleted**, not repaired — `round-grant`,
  `receipt claim`, `--grant`, `--round-grant`, `--stop`, `--fix-checks`, `--fix-check-prompt`, `--last fix-check`,
  `--review-loop-exception` and `--trail` are gone, each removed flag refusing with a message that names its replacement,
  because *"these paths were switched off last release and kept breaking; four PRs in one day tried to repair them"*. One
  rule replaces them: *"After two review rounds, a blocking finding ships only as an owner's recorded ruling, or the PR
  waits."* Open: **GST-2204** — the receipt carry still accepts a head whose product diff is unchanged, *"so a test-only
  change after review can carry"*.

**Does it apply here?** Three transfers, in descending value:

1. **#4797 is the question our gate cannot ask**: is the tree being checked the tree we pinned? Our vendor pins are a sha
   written in prose (`agent-skills 1401c8b8`, `anthropic-skills 683bc88e`, `superpowers 8ca22dba` — all three still match
   today) and nothing re-derives them, so a checkout moved under the prose would be scanned as if pinned.
2. **#4793 is our platform.** We run Windows, our scan wrapper is a `.cmd` that holds a log file open, and our skill
   tooling is Python. A `python3` alias and an 8,186-character `bash -c` limit are both live hazards here, and neither is
   tested.
3. **#4826 is the shape to copy when a switch is deprecated**: delete the flag, and make the deletion refuse loudly. Our
   `run-plan.ps1` has no deprecated flags, so this one is a rule, not a task.

**Files**: `tools/check-skills-spec.py` (assert the three pack HEADs against the prose pins and print `pins: 3/3`);
`tools/daily-harness-scan.cmd` (a comment naming the log-lock limit and the `bash -c` ceiling — the wrapper already
documents the log collision).
**Instrument**: `check-skills-spec.py` exits non-zero when a pack's `git rev-parse` differs from the pin in `SOURCES.md`.
**Cost**: about 40 minutes.

## 4. `amd/gaia` #8963 / #8959 / #8971: the three ways a finished run reaches into a live one

All merged 2026-11-24, and each is a defect class our driver has:

- **#8963** (21:13:09Z): pressing Esc twice and resending could still be hit by the first turn's **late reply** — *"its event
  stream replaced the new turn's, and when it closed the new turn was cut off as finished"*. `channelReadyMsg` now carries
  `turnSeq`, mismatches and 0 are dropped like late errors, and the stale channel is drained.
- **#8959** (21:28:51Z): a timed-out pipeline (`npm test | tail`) killed *"only the last stage's whole process tree and just
  the top process of earlier stages"*, so runners and servers kept running. `_run_pipeline`'s timeout handler and the
  cancel path both now call `terminate_process_tree` per stage.
- **#8971** (20:58:28Z): `gaia mcp stop` signalled whatever number was in `gaia.mcp.pid` — *"a file holding `-1`, or a pid
  that had since been reused by another program, could terminate the wrong thing"*, and on Windows `str(pid)` was matched
  as a substring of `tasklist` output. It now refuses non-positive pids and only stops a process whose command line is the
  MCP bridge; an unreadable command line *"fails loudly and keeps the file"*.

**Does it apply here?** Yes, all three. Our driver's ledger merges whatever exit it observes into `done`; `run-plan.ps1:1026`
returns `"session exited N"` with no sequence, and nothing checks that the session that wrote a result is the session the
driver started. The pid half is already a rule on this box (*"a service pid is the wrapper, not the process tree"*,
`AGENTS.md`) and is not yet a check. The late-reply half is the one with a concrete symptom: 61 of 114 driver logs carry
`TIMEOUT:` and 54 of those carry no commit count, so "did the run die after finishing its work?" is unanswerable for 88.5%
of timeouts — a late write from the timed-out session would look exactly like a completed one.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (a `run_id` written into the log's first line and matched on every
result row; `TIMEOUT:` gains the commit count it already computes).
**Instrument**: a planted run — start a task with a 30 s budget, let it write its result after the timeout, and assert the
ledger records a timeout, not a done.
**Cost**: about two hours, no model spend.

## 5. `inspect_ai` #6771 / #6769 / #6751: a missing value counted as zero, and a run's model left in the caller

Release **0.3.292** was yesterday's; the 20 commits in today's window are all post-release.

- **#6771** (breaking, merged `2026-11-25T12:16:19Z`): a `None` under a dictionary score key was counted as **0** by
  per-key metrics and by `max`, `mode`, `majority`, `at_least`, while `mean`/`median`/`pass_at` skipped it since #5769. For
  `[1, 0, None, NaN]` the metric read `mean=0.333` with `scored=3, unscored=1` where `aggregate(..., on_missing="skip")`
  read 0.5. Now every built-in reducer leaves `None` out, per-key metrics count it as unscored, and results change only in
  the printed cells. Known limitation kept: live progress metrics reduce partial epoch groups, so a key that is `None` so
  far *"can abort a valid multi-epoch eval"* (pre-existing, #6775).
- **#6769** (12:14:39Z): `eval_set()` set the active model, generate config and model roles **in the caller's context** and
  left them there — *"a sync test that runs `eval_set(..., max_connections=1)` leaves that model and config active for the
  rest of the test"*. It now runs in `contextvars.copy_context()`, the pattern `enqueue_task()` already used.
- **#6751** (2026-11-24T21:21:43Z): a `<name>-recovered.eval` beside `<name>.shards/` was being treated as a **second
  merged log**, forcing rules in three places; now only `<name>.eval` is the merged log and the recovered file is an
  ordinary log. The merge accepts it, prints `ShardSetIncomplete` unless it is `success`, and checkpoints keep their rule.

**Does it apply here?** #6771 is our gate's own disease in a scoring library: **a missing value counted as a pass**. Our
arm-1 `Pass`-on-absence (`:27`, `:40`, `:96`) makes "no instruments" print as "all checks passed", which is the same
sentence as "a `None` is a 0". #6769 matters the moment `docs/EVAL-CELL.md` exists: an eval cell that runs two arms in one
process must not inherit the first arm's model. #6751 is the identity rule from `AGENTS.md` (*ids for entities*) landing
as a filename rule — a `-recovered` log was being read as a different entity's merged output.

**Files**: `tools/protocol-check.ps1` (absence prints `SKIPPED: <what is missing>` and the summary states `arms=N of M`);
`docs/EVAL-CELL.md` (one arm per context, stated).
**Instrument**: `protocol-check.ps1 -Repo <empty dir>` must exit non-zero — measured today it exits **0**.
**Cost**: about an hour for the gate.

## 6. People: an instrument-less essay, and a flag that stays set

**Simon Willison**, "Three LLM inflection points in twelve months" (`2026-11-24T23:02:07Z`, in window). The row's question
is *any new instrument* — the answer is **no**: this is an annotated keynote, three dated capability steps (Opus 4.5 and
the GPT-5.1 family, November 2025; the *Fable class* definition — *"If you can define a goal and provide necessary tools,
they can solve your problem with brute force"*, June 2026; 3D modelling and game work, September-October 2026). One line is
a harness claim worth keeping: Fable 5.2's appeal is *"if you can imagine and then clearly describe a piece of software,
Fable can build it"* — i.e. the bottleneck he reports moving is **description**, which is what our task briefs are. No
control, no measurement, so it changes nothing here beyond a reason to keep briefs short.

**Armin Ronacher**, "Abolish Lock Poisoning" (`2026-11-25T00:00:00Z`, in window). The row asks how he keeps agent output
checkable; the post is about Rust's `Mutex` poisoning and answers **nothing** about agents. It does carry one structural
claim that lands on us, with evidence: a recovery path that does not clear its flag turns one failure into a permanent
slow path — `into_inner()` *"stays set and every later access takes the recovery path again"*, and *"not clearing the flag
means that potentially expensive side effects will happen from that point onwards"* (goose-in-a-pond rebuilding decoder
state on every transcription, librefang logging the same warning on every access, ox-embed-server throwing its model away on
every return). His other measured claim — a poisoned lock *"does not fail fast and done wrong, it fails forever"*, with
Mozilla ranking `PoisonError` fifth in crash stats and moving to `parking_lot` — is the argument for **failing closed and
loudly** over "carry on and ignore".

**Does it apply here?** Yes, and it is measurable in our own ledger today: **45 of 110** tasks in
`C:/Users/kevin/iimage/docs/PLAN.json` still carry a `claimed` timestamp, and **all 45 are `done`**. The claim stamp is
never cleared, so it cannot distinguish a live claim from a finished one — every later reader of that field takes the same
"is this claimed?" path and gets a false yes. That is Ronacher's un-cleared flag in our data, and it is the same defect
`gstack` #4712 fixed on 2026-11-23 by recording the lock's owner and announcing a takeover.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (clear `claimed` on finish, or record `claim_released`; print a
takeover line, never a silent `Remove-Item`).
**Instrument**: `PLAN.json` query — `claimed` set on a `done` task. Today: 45.
**Cost**: about 30 minutes.

## 7. Release identity, observed while marking the queue

`kunchenguid/no-mistakes`' latest **pre-release** is `v1.111.0` (2026-11-05T14:34:33Z), and `releases/latest` answers
`v1.106.1` (2026-10-31T05:17:34Z) because the newer tags are marked pre-release. Both numbers are "their latest release";
which one is right depends on a flag the question did not name. This scan's own queue rows said "release still v1.111.0"
for nine days while the API said v1.106.1 — neither was wrong, and a check that compares one against the other would
report a phantom. Cheap rule for the queue: state the endpoint (`releases/latest` vs `releases[0]`) beside the number.

## 8. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | Absence must fail and the summary must count arms (`#452`/`#453`/`#454`, `inspect` `#6771`) | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; today exit 0 | ~1 h |
| 2 | Known-good anchors beside the known-bad fixture (`gstack` `#4824`) | `tools/protocol-check.ps1`, `tools/fixtures/good-skills/` | prints `anchors: n/N`; today prints neither | ~1 h |
| 3 | The claim stamp is cleared or announced (`#8963`, Ronacher) | `iimage/scripts/run-plan.ps1` | `PLAN.json`: `claimed` set on `done` — **45 today** | ~30 min |
| 4 | Pins verified from the tree, not prose (`#4797`) | `tools/check-skills-spec.py` | `git rev-parse` vs the three pins — matches today (3/3) | ~40 min |
| 5 | A result carries the run that wrote it (`#8963`, `#8959`) | `iimage/scripts/run-plan.ps1` | planted late write after a 30 s timeout must read as timeout | ~2 h |
| 6 | A stop is recorded with its supply (`#455`) | `SOURCES.md` row states, README template | a queue row can say `stopped: supply` and name what would reopen it | minutes |
| 7 | Release rows name their endpoint (`§7`) | `SOURCES.md` | re-read the four rows whose release number came from `releases/latest` | minutes |

Items 1-2 are the same file and should land together; items 3 and 5 are the same file and should not be attempted in one
session (one writer, one change).

## 9. Checked and nothing moved

- `addyosmani/agent-skills` — **0 commits** in the window; newest release still **0.6.18** (`2026-11-24T07:11:18Z`), head
  `e997ac5b`.
- `EveryInc/compound-engineering-plugin` — **0 commits**; head `fcb5e3ad` (2026-11-23T23:50:38Z), release `v3.38.3`.
- `anthropics/skills` — **0 commits**; head `e4bb5d96` (2026-11-16T14:22:47Z), **6 commits** past our pin `683bc88e`
  (compare API: `ahead_by 6`, `behind_by 0`).
- `vercel-labs/skills` — **0 commits**; head `57217cf8` (2026-11-17), release `v1.9.0`.
- `kunchenguid/no-mistakes` — **0 commits**; head `ae5285f9` (2026-11-23T01:50:44Z); latest pre-release `v1.111.0`.
- `obra/superpowers`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `prime-radiant-inc/superpowers-evals`,
  `prime-radiant-inc/smevals`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills` — **0 commits** each.
- `garrytan/g-harness-evals` — **0 commits**; newest `74f0de63` (2026-11-22T17:14:34Z), so H10's placement table is
  unchanged for a third day.
- `cursor/plugins` — 2 commits, **catalogue churn only** (`#1337`, Jobber, 2026-11-24T23:17:04Z). Plugin model unchanged;
  standing question 1 unchanged.
- `mattpocock/skills` — 2 commits, `#1485` (2026-11-25T12:08:23Z) expressing term relationships inside definitions in
  `domain-modeling`; no brief-writing claim, so nothing on standing question 4.
- `agentskills.io` + `skills-ref` — not re-read today; last read 2026-11-24, unchanged (`description` max 1024,
  `compatibility` max 500, "under 500 lines", **0** `triggers`). Our three measured violations stand.
- Feeds, no movement on their row's question: Fowler 2026-11-20; Gilad 2026-11-17 ("5 Ways You're Misusing ICE Scoring");
  Cagan 2026-11-06; Torres feed returned nothing; Beck feed returned nothing; Latent Space only `[AINews]` roundups in the
  window (2026-11-24, 2026-11-25) — its **2026-11-20** post "The War Against Slop ... Formal Verification" is outside the
  window and is queued for the next scan; Orosz 2026-11-24 is *"The Pragmatic Engineer Essay Challenge: Category Winners
  (Part 1)"*, excerpts from an essay contest whose $10,000 grand prize went to *"How software engineering changed: a tale
  of two eras"* by Neil Kakkar — anecdotes, no cost or return claim, so **no finding** on his row's question; Reforge and
  `asmartbear.com` returned no dated entries; Doshi nothing new.

## 10. Measured here this scan

- **Gate**: normal run unchanged — `61 checked, 2 error(s) all accepted, 3 warning(s)`, fixture rejected, `protocol: all
  checks passed`, exit **0**. Against an empty throwaway directory inside this repo it printed three `ok` absence lines
  and `protocol: all checks passed`, exit **0** — the defect `15` found on 2026-11-15 holds on its tenth day, and
  `Pass`-on-absence is at **`:27`, `:40`, `:96`**. `tools/spec-baseline.txt` still holds 2 entries, each carrying a date
  and a reason; no `tools/fixtures/no-instruments/`; `docs/` holds 5 files and `docs/EVAL-CELL.md` is absent.
- **Runtime**: `omp` is **19.1.1** (was 19.1.0 yesterday). No `~/.omp/agent/hooks`, no `~/.omp/agent/extensions`, no
  `.omp/hooks`. So every entry-route finding in `19`-`22` remains unapplied here, and there is still no turn gate.
- **Vendor tree**: **60** `SKILL.md`; pins `agent-skills 1401c8b8`, `anthropic-skills 683bc88e`, `superpowers 8ca22dba`,
  each matching its prose pin; one duplicate `name:` (`test-driven-development` in two packs); descriptions **20,450**
  characters in total, max **1,068** (`anthropic-skills/skills/claude-api`, the accepted baseline entry), **8** over 500
  characters, **44 of 60** containing "use when", **0** `REQUIRED`, **0** `triggers:`, **0** `allowed-tools:` — the shape
  `#432` measured at 2 of 160 loads, unchanged.
- **Driver**: `run-plan.ps1:232` still clears a lock by **age only** (`$age.TotalMinutes -gt 2` -> silent `Remove-Item`)
  with no owner recorded; `:1025` writes `exit=` and `:1026` returns `"session exited N"`; `TIMEOUT:` at `:1020`. **61 of
  114** `iimage/logs/plan-*.log` files carry `TIMEOUT:`.
- **Ledger**: `PLAN.json` has **110** tasks, **110** `done`; **45** carry a `claimed` timestamp and **all 45 are done**,
  so `claimed` cannot separate a live claim from a finished one (§6). The lean rows carry only
  `acceptance, finished, id, note, origin, size, status, title` — no cost, model, harness or outcome field.
- **`tools/verify-scan.ps1`, read today**: it rejects a report with fewer than **3** dates or fewer than **3**
  `http(s)://` links. Counted over the five reports before this one: **0, 0, 0, 1, 0** links. So the wrapper's own
  acceptance check would have failed every report written since 2026-11-20 — either `RUNVERIFY` has been off for them or
  the check's report shape is one no report has met. This report carries the links to satisfy it; the mismatch is recorded
  rather than resolved, because the fix is a decision about the check, not about the report.
