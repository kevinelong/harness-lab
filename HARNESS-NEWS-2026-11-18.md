# HARNESS-NEWS-2026-11-18 — the only skill-entry route we own was measured at 0 of 60, and three of today's fixes are the same "zero" in three shapes

**Scanned 2026-11-18**, window = `2026-11-17T16:15Z` → `2026-11-18T16:15Z` (since `17`'s last push `f8e6931`).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh release view` / `gh auth status`, `curl` over
`simonwillison.net`, `martinfowler.com`, four feeds and the GitHub commits/releases APIs, the `read` tool, `omp --version`,
`git -C` log over this repo and `C:/Users/kevin/iimage` (read only), and `grep`/`python` over
`C:/Users/kevin/.omp/agent`, `C:/Users/kevin/.omp/vendor`, `tools/` and `scripts/run-plan.ps1`. Nothing written outside
this repository; temp files under `/tmp`.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the engineered chain by 37.9
points).

**Today's headline is a number for a defect we have carried as a hypothesis for three scans.** `gstack-evals` **#366**
(merged `2026-11-18T12:15:15Z`) published the delivery-route results: on Claude Opus 5.5, a skill that is merely *listed
with a description* got a fixed set of test-first steps followed in **0 of 60** bug fixes — the post's own words are
*"0/60 (skill never loaded)"* — against **46 of 60** when the pack shaped the entry route and **39 of 60** when the steps
came as a typed command. `17` §7 carried the same claim at **0 of 3** sessions from a third party's read of our own
vendored pack; it is now 0 of 60, on the *decision* model, with an interval.

**Measured here against that result**: our harness has exactly that route and one other. `C:/Users/kevin/.omp/agent/AGENTS.md`
is **362 lines / 23,683 characters**, it names **2** skills by handle out of the 60 we vendor
(`skill://using-agent-skills`, `skill://lab-evidence-discipline`), and it contains **no** sentence that names an
executable check of any rule it states. Everything else reaches a skill by description — the arm that just measured 0 of
60. The fix #366 tests next is one sentence, and #367 preregisters it.

The rest of the window is the same "zero" in three other shapes: a run record that wrote **zero blockers** while a
blocking finding had stopped the run (`gstack` **#4485**), a published eval whose **preregistered second reading was never
printed** and whose "broke a test" verdicts include **6 of 62** that are log lines a parser read as test results
(`gstack-evals` **#363**), and a sandbox timeout that cannot say whether the command or the sandbox died (`inspect_ai`
**#6308**). Beside them, two deadline fixes and one collision fix that corrects a recommendation `17` made.

## 1. `gstack-evals` #366: no route → 0 of 60, a shaped skill → 46 of 60, and the model that needs no route at all

Results post `wiki/board/2026-11-18-geva-548-delivery-route-results/`, 720 session rows. Four arms on a fixed set of 60
SWE-bench-style bug fixes, steps identical in every arm, only the delivery route differs: **none** (no route), **described**
(the skill listed with its description), **gstack-shaped** (a routed skill with the checkable steps up front), **command**
(the steps as a typed command).

| Model | none | described | gstack-shaped | command |
|---|---|---|---|---|
| **Opus 5.5 (decision arm)** | **0/60** | **0/60** — *"skill never loaded"* | **46/60** | **39/60** |
| GPT-6.1 Sol | 48/60 | 59/60 | 60/60 | 60/60 |
| particle-1 | 1/60 | 4/60 | 53/60 | 49/60 |

- **The decision the eval existed for is answered, negatively for the mechanism**: *"On this evidence it shouldn't: steps
  first did no better on any model."* Command minus gstack-shaped on Opus is **−11.7 points (−24.1, +1.1)**. The frozen
  reading is *"no route reaches the bar: keep hooks for steps that must run"* — nothing hit the 80% line.
- **A deviation was declared before the counted sessions, not after.** D1 (in `lanes/delivery-route/README.md`, made
  before any counted session) also reads a passing run per test-runner command when runners and summaries pair one to one;
  the rule as merged survives in every row as `followed_as_merged` and prints beside each primary. That is the opposite of
  `17` §1, where the first pass's error was found *after* scoring and all 278 sessions were rescored.
- **The blind hand reading agrees with the scorer within its error and never replaces it**: two readers, **κ 0.86**, puts
  Opus at about **47** (gstack-shaped) and **44–48** (command) of 60 — *"undecided on the bar"* beside the frozen reading.
- **Cost, fully disclosed**: **$283.03 of $560** approved (smoke 3.23, Opus 93.13, Sol 144.70, particle-1 41.97), every VM
  destroyed. Review stopped after round 2 with the ruling *"A finding about the scorer's logic becomes a limit or note, not
  a code change: the counted runs are done"* — so the scorer was not edited after the fact.
- **Two limits worth carrying verbatim**, because they are the same class we keep meeting: `detect.ts:424` — a piped filter
  that reads its own file (`| cat old.log`) plus `echo`/`printf` can supply a summary, *"so D1 can pair a runner with text
  it never printed"*; and `detect.ts:408` — unittest's `OK (skipped=N)` with every test skipped counts as a pass.

**`gstack-evals` #367 (merged `2026-11-18T14:27:57Z`) is the follow-up that matters more to us than the result**: a
preregistered eval of **prose routes** — gstack's routing block in `CLAUDE.md`, versus a prompt-routing hook changed in one
statement to name `/prove-it` on every prompt — on the same 60 bugs. The stated reason is ours exactly: *"B1 found Opus
follows the steps in 46 of 60 sessions when the skill is typed, and never loads a listed skill by its description alone;
**unattended sessions don't type**, so gstack needs to know which prose route works before it picks its routing
defaults."* Primary outcome: did the skill load (a Skill call or a read of its `SKILL.md`), 80% bar, with a paired guard
of hook minus `CLAUDE.md`. Caps $40 smoke / $130 for 120 Opus sessions / $250 all-in stop. **The keyless check already
found a defect in the shipped product**: *"as shipped, gstack's hook names no skill on any of the 62 prompts; the arm's
hook names /prove-it on all of them."*

- **Applies here:** this is the strongest published evidence that our skill index — a description list in the system prompt
  — is not an entry route on the model we actually run. `17` §7 hypothesised it from 3 sessions; it is now 0 of 60 with a
  named mechanism (*never loaded*). Two consequences: (i) every brief that wants a specific procedure must **name the
  handle** (`skill://…`), which is the "command/typed" shape that measured 46–39 of 60, not the "described" shape; (ii) a
  "when to use" sentence per skill is the *described* route again and buys nothing on this evidence.
- **Which file changes:** nothing in the vendored pack (we do not edit it). The carrier is whatever writes a brief —
  `C:/Users/kevin/iimage/scripts/run-plan.ps1`'s task brief assembly, and `C:/Users/kevin/.omp/agent/AGENTS.md`'s
  "read skill://using-agent-skills" line, which is already the right shape and is the only one we have.
- **Instrument + cost:** the free half is a **census over transcripts we already hold** — for each session, was a named
  skill actually opened (a `SKILL.md` read or an index hit)? That is `17` §2's instrument (gstack-evals #357), and our
  driver already writes a per-task transcript that `scripts/doc-counts.ps1` reads. Zero inference. The paid half
  (arm × model) is not runnable here.

## 2. Three zeros, three shapes — and one of them is a *write*

The day's gate story is not "a check missed a failure"; it is three different mechanisms that each produce a number that
reads as *nothing to see*.

**(a) `gstack` #4485 (merged `2026-11-18T12:51:15Z`) — the record wrote zero blockers while a blocker was open.**
*"When /ship stopped on a second-model review finding marked 'Blocks: yes', the record it left on the PR said no blockers
were found"* — and *"`ready` and the merge step trust that record, so an undercount let a blocked PR look clean."* The fix
is not a better count; it is a **refusal**: `gstack-ship-receipt write` now fails closed with `RECEIPT_BLOCKER_OPEN` while
such a blocker remains and no owner-ruled note covers it, and Step 11's row is written with `via: ship` at the point the
run stops. Evidence rung: `test/ship-receipt-voice-blockers.test.ts` **fails on main and passes here**. Two existing tests
had encoded the old behaviour (*"a `via: ship` adversarial-review row's blocker was ignored"*) and were changed — which is
the honest part: the gate had a test agreeing with the defect.
**(b) `gstack-evals` #363 (merged `2026-11-17T19:23:24Z`) — a preregistered reading was never printed, and a parser
counted log lines as tests.** The preregistration said the second reading is *"reported beside every strict number"* and
the published page gave only the strict one in all three places it shows first-stage outcomes; under the second reading the
state-machines prompt broke tests on **4 of 52, 5 of 49, 7 of 54** units (Opus 5.5 / Sol / particle-1). Because merged
posts are immutable (`bun run wiki:check`, 227 posts, immutability checked), the correction is a **new post** and the
original's status moves to `superseded`, body untouched. The two post-hoc caveats are the transferable half: **6 of the 62
"broke a test" verdicts are pytest log lines that the dataset's parser read as test results**, and dropping one unit
(`apache/paimon`) whose restructured tree counted a test the untouched tree did not moves the next-fix difference from
**−7.1 to −5.2** (Opus), **−5.6 to −3.5** (Sol), **−3.8 to −1.9** (particle-1) — *"No model gains"*.
**#364** (19:23:41Z) supplies the mechanism from 18 of 161 sampled sessions: *"All 18 rewrote production code, none only
documented state machines, and 16 changed observable behaviour, 13 of them while saying they had fixed bugs along the
way."*
**(c) `inspect_ai` #6308 (merged `2026-11-18T11:57:56Z`) — §5 below**, because the design is the reusable part.

- **Applies here:** (a) is our `tools/protocol-check.ps1` baseline arm with a signature on it: an accepted entry *is* a
  written zero. The borrowing is mechanical — **a record that would say zero must be refused while its own source says
  otherwise**, and a test that agrees with the defect has to be changed, not trusted. (b) is `17` §9's fixture lesson in
  production: a text match counted as a measurement. Our `scripts/doc-counts.ps1` counts what a document *states* against
  what the suite *measured*; a grep that matches a line for any other reason is exactly the 6-of-62 defect.
- **Which file changes:** `tools/protocol-check.ps1` (the baseline arm, unchanged since `4f7bed2`); a note in
  `tools/fixtures/bad-skills/` and in `doc-counts.ps1`'s header that **a match is not a measurement** (a fixture where the
  count appears in prose, in a log line and in a result line, and only the last counts).
- **Instrument + cost:** ~20 minutes for the refusal; a known-bad case already exists — the accepted `description 1068 >
  1024` entry in `tools/spec-baseline.txt` (2 entries, lines 12–13), which the gate already announces as stale when it
  stops reproducing but never **re-measures**.

## 3. A deadline must clamp every deadline nested inside it

`amd/gaia` **#8424** (merged `2026-11-17T17:26:56Z`) is the cheapest fix in the window and it names a failure we have
already paid for: *"A turn run with `--time-limit` could spend most of its time inside one command and end with nothing
written. A script left at its 600 s default timeout ran straight past a 720 s limit's stop point; the turn was then killed
before it wrote its result."* Now a shell or Python command gets a timeout no longer than the time left before the stop
point, a command with under 5 s left is **refused** with a message to write the result instead, and it was checked end to
end: under `--time-limit 120`, a command sleeping 600 s was cut at **110 s** and the agent still wrote its result file.
**#8429** (2026-11-17T19:54:08Z) is the other half — *"a turn with a time limit tells the model so with the request"* —
and **#8446** (21:25:04Z) makes a model that goes quiet mid-reply retry **twice** instead of ending the turn, with
`failure_kind` still reading `timeout` and not `backend_crash`.

The measurement that makes this a rule rather than taste is `gstack` **#4451** (merged `2026-11-17T16:44:07Z`): *"measured
/ship runs made 121 to 308 calls where the driver plans 9 to 12, and **10 of 12 ran past the 100-minute stop while those
limits were only prose**."* The fix makes each phase one command, counts calls (`SHIP_RECEIPT: calls=<n>`) and prints
`STOP: past 100 minutes …` into `stop.json`. It also discloses its own single data point honestly — its own run printed
`calls=44` and *"that's one data point, not a measured saving"*, because the baseline counted every turn and the new log
counts only gstack calls.

- **Applies here:** our own history is in `scripts/run-plan.ps1`'s comment at **:446–448**: *"five smalls died at exactly
  15 minutes with their work finished and no number recorded"*. The fix landed was *after the fact* (`Set-MeasuredMinutes`
  at `:469`, `minutes_source = 'measured'` at `:485`). What is still missing is what gaia fixed: the session is **never
  told** how much of its 25-minute slot is left, so it cannot write its result first, and the outer clock can only kill it
  (`TIMEOUT: <id> after N minutes, <k> commit(s) on the branch`, `run-plan.ps1:1020`). A 25-minute clock with no
  in-session deadline is exactly the shape #8424 documents.
- **Which file changes:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` — pass the remaining budget into the child (prompt
  line and/or env), refuse to start a step with under a minute left, and print the stop reason the way #4451 does rather
  than only into the log. **Cost:** ~45 min, no inference; the risk is the prompt growing by one line per session.
- **Instrument + cost:** the ledger already records `minutes`/`minutes_source`, so the test is a re-read, not a run: for
  every task that ended `timed out`, was the result written? Zero inference; one `jq` over `PLAN.json`.

## 4. Two instruction carriers disagreed, and the outcome depended on which one the model read

`gstack` **#4484** (merged `2026-11-18T11:29:02Z`) is the sharpest prose finding since `16`: **the same rule lived in two
files and they contradicted each other.** *"Before, autoplan/SKILL.md said 'never approve' while autoplan/DRIVER.md said to
record the relayed reply, so the outcome depended on which file the model followed."* The evidence is two real sessions
from one relayed `"rec"` at GEVA-549: an **A** session followed DRIVER.md, recorded `--by agent:claude-opus-5-5
--owner-reply-file …`, **APPROVED, status=complete**; an **S-full** session followed SKILL.md, refused, told the owner to
run the command themselves and **stayed `gate_pending`**. The fix is the transferable design: **one gate rule, rendered
word for word into both files** from a single constant (`AUTOPLAN_UNATTENDED_GATE_RULE`), with a test that the rule appears
verbatim in both renders, a negative control that the detector catches the two old sentences, and a check that no
"never approve" sentence survives without its own-judgment condition.

Two mechanical details worth taking:

- **The fix was paid for inside an existing byte cap, not by raising it.** The rule adds **282 bytes**; autoplan's parity
  cap (*SKILL.md* plus sections, `1.1804 × 101,979`) had ~1 byte of room, so **294 bytes** were cut from `SKILL.md` with a
  reason per cut, and 12 per-host size pins were **lowered** (`test/fixtures/skill-md-size-allowlist.json`) — *"pins only
  go down."* That is the shape `17` §3 asked for (state the token cost in the same commit) and it is a better shape: the
  budget is enforced, not described.
- **`gstack` #4490 (merged `2026-11-18T15:08:18Z`) is a correction to a fix `17` recommended.** `17` §5/§11 item 2 said
  our directory-creation lock should become *"an owner file with create-new semantics"*. #4490 measured that form's own
  window: the winner creates the row file with `O_EXCL` **and then writes it**, so the loser read an empty file and
  reported `OWNER_ANSWERS_CONFLICT` — **22 of 200** concurrent pairs failed on main, **0 of 300** after. The missing half
  is *"the loser now waits up to 2 s for the file to hold JSON before comparing; a row file that stays empty is still a
  conflict"*. The second race is the same disease one call further on: `realpath` then `lstat`, so a folder created by the
  other writer between the two calls was refused as *"a link that cannot be resolved"*.

- **Applies here:** our rules are carried by `AGENTS.md`, by skills, and by each driver's brief. We have no parity check
  that the same rule in two carriers says the same thing, and no byte cap on `AGENTS.md` (362 lines / 23,683 chars ≈
  5,900 tokens, loaded every session). The concrete risk is #4484's: our `AGENTS.md` states the per-turn commit rule, the
  state-note rule and the "never `git add -A`" rule; `harness-lab/README.md` rule 4 restates three of them. If those ever
  diverge, the outcome depends on which file the model read.
- **Which file changes:** `C:/Users/kevin/.omp/agent/AGENTS.md` + `C:/Users/kevin/harness-lab/README.md` — one constant
  rendered into both is not available here (they are separate repos and one is not ours to edit per-file), so the cheap
  honest move is a **cross-reference**, not a copy: the duplicated paragraphs become a pointer with the canonical file
  named. **Cost:** ~30 min. For the lock, `run-plan.ps1:227` gains the wait-for-content half before any owner-file change
  ships.
- **Instrument + cost:** a parity check is ~20 lines (`grep` the rule's first clause in both carriers, fail when one is
  missing) and it needs a known-bad fixture — the two GEVA-549 sentences are it. Zero inference.

## 5. `inspect_ai` 0.3.291: a timeout gets a *reason* field, and the design argument is the reusable part

**29 commits, release 0.3.291 (2026-11-17T22:04:08Z).**

- **#6308 (2026-11-18T11:57:56Z)** — `SandboxTimeoutError` gains a keyword-only `reason:
  Literal["command", "no_response", "unknown"]`, `None` meaning the provider supplied no classification. Docker reports
  `"command"` when its in-container timeout ended the command (exit 124, or 137/143 at or past the deadline) and
  `"no_response"` when its host-side wait on the daemon expires; the local sandbox reports `"command"` because its single
  timer runs on the same machine. **The review rejected a `SandboxCommandTimeoutError` subclass** — *"timeout information
  has several independent dimensions and a subclass hierarchy would turn each into public catch behaviour"* — and the docs
  ship the scorer pattern (score `"command"` and `None`, raise on `"no_response"` and `"unknown"`) so providers can adopt
  the field one at a time. The migration note is the part I would copy: adopting the pattern **changes which samples enter
  its denominator**, so it bumps the task version and pins the release.
- **A measured cost of the instrument itself**, from the same PR's downstream experiment: a 1.7-second program under a
  2-second budget returned in **1.79–1.82 s** through plain `exec` against **5.90–5.91 s** through the initialized remote
  helper (three measurements each). The helper was 3.3× slower than the thing it measured.
- **#6616 (2026-11-18T15:49:42Z)** — `multiple_choice`'s `parse_answers` backtracked super-linearly on raw model output:
  the strict `ANSWER:` pattern put a space class between two `\s*`, so `"ANSWER:" + " "*N + "!"` took **cubic** time —
  *"about 20 s at N=2,000, and hours at 16 KB"* — and **matching runs on the event loop, so one such completion froze
  every sample in the eval**. Now linear (possessive quantifiers), validated on **800k fuzzed inputs** with no difference
  in parsed answers, and the new test *"passes on the new code and hangs on the old code (killed at 60 s)"*.
- Also in the window: **#6605** `eval_set` selection workers can run their tasks with `empty_attempt()` for
  `zero_samples()`; **#6290** a design for *one* task queue and dispatcher for every run with handles for added tasks;
  **#6615/#6617/#6596/#6446/#6598** the sentinel/human escalation series continues (a person can be asked about a
  request, a model's whole turn, or a tool step, and a replayed call id gets the model call that proposed it).

- **Applies here:** `run-plan.ps1:1026` still returns `"session exited $($process.ExitCode)"` — the exact collapse #6308
  fixes one layer down, and `17` §11 item 5 (`16` §10 item 4) is still open. #6308 also supplies the *schema* I had not
  had: **a field with an `unknown`/`None` value, not a subclass and not a re-used string**, plus the rule that adopting
  it is a task-version bump because it changes the denominator. And #6616 is our own class: `check-skills-spec.py` and
  `doc-counts.ps1` parse agent-written text with regexes on a single thread; one pathological input is a hang, not an
  error, and a hang in the daily scan reads as a missing report.
- **Which file changes:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` (the outcome field); `tools/check-skills-spec.py`
  and `tools/daily-harness-scan.cmd`'s wrapper (a bound on input size, and `timeout` on the checker so a hang becomes a
  failure with the file named).
- **Instrument + cost:** ~1 h for the field + two fixtures (a deadline, an unresponsive sandbox ⇒ here: a clock and a
  killed process). For the regex bound: ~15 min and a fixture of 100 KB of spaces, which is exactly #6616's test.

## 6. `amd/gaia`: the tool-result envelope was 30% of every result, measured

**20 commits; `Release v0.26.1` merged (#8438, 2026-11-17T17:34:39Z), releases API still newest `v0.26.1-rc2`
(22:08:17Z) — a stamp before its page, the same lag `14` §8 recorded.**

- **#8428 (2026-11-17T20:29:01Z)** — *"Each shell command result the model read repeated the command it had just written,
  twice, plus a dozen fields that are empty or default on almost every call. **Over 466 real calls that wrapper was about
  30% of every result, and on a short command it was bigger than the output itself.**"* The model's copy now holds only
  what it cannot already know (output, exit code, folder, and anything that says something); a typical short result drops
  **480 → 170 characters**; the UI, the checks and the saved conversation keep the full result, via a general
  `@tool(model_view=…)` hook.
- Also: **#8429** the time limit is stated to the model with the request; **#8430** a reply that was all thinking is told to
  act, not to continue; **#8391** a reply the agent crashed on reads as withdrawn to the model; **#8382** an overlap of 0
  repeats nothing between chunks.

- **Applies here:** this is the first *measured* number for the tax `17` §3 could only estimate (our 20,445 characters of
  frontmatter `description` ≈ 5,100 tokens). It also gives the right unit: **the overhead is measured against the payload
  it wraps, on real calls**, not against a token budget. Our per-session tax candidates are the `AGENTS.md` body (~5,900
  tokens), the skills index (~5,100) and the brief; nobody has measured what fraction of a task's spend they are, and
  `PLAN.json` has the spend to divide by.
- **Which file changes:** nothing today. The rule: **express any always-loaded text as a fraction of the session it rides
  in**, and if it cannot be measured, say so.
- **Instrument + cost:** our ledger records `minutes` and the reports record token counts per session; a one-off `jq` over
  existing records gives the fraction. Zero inference. If the fields are not there, that is itself the finding.

## 7. `gstack`: a reused CI pass that only passed on a re-run is now marked, and a public PR body stops naming exposures

- **#4473 (merged `2026-11-18T03:47:26Z`)** — the third turn of the attempts arc (`17` §4): a CI run that went green only
  because someone re-ran its failed jobs looked exactly like a clean first-attempt pass when `/ship` reused it. Now a
  reused run prints `rerun=<files> attempts=<list>` on the CI line, the stored record and the summary; runs without the
  record print byte-for-byte as before; a malformed record is refused with `CI_CARRY_RERUN_MALFORMED`. The upstream
  dependency is named: *"gbrain's CI now records which test files passed on a re-run (gbrain#9690), and a pass on a re-run
  must read as flaky, never as clean."*
- **#4486 (merged `2026-11-18T12:57:25Z`)** — a security finding that an owner ruled a note, or that review deferred, now
  prints in a PR body as *"security finding, details recorded privately"* with an opaque id, because *"on a public
  repository the old lines named the file, line and reason of a live exposure outside the PR's change"*. The reasoning to
  keep: *"Redaction applies on every repository, whatever its visibility … **A private repository can also go public with
  its PR history.**"*
- Also in the window, all measured and all in the same family: **#4485** (§2a); **#4484** (§4); **#4490** (§4);
  **#4458** `/ship` stops asking owners to clear base-side merge text and reviewers' confirmation prose (a human step the
  tool could compute); **#4461** reuses CI's passing run when a base merge changed no file and **stops** before long local
  test runs or an unknown base; **#4467** checks a question against the owner's earlier answers before asking it again;
  **#4466** tests and scratch repos can no longer write approval rows into a real Capy Drive.
- **Release state:** `v1.100.0.0` (2026-11-17T14:10:34Z) is still the newest published release; 32 commits in the window,
  a stamp not yet a page.

- **Applies here:** #4486 is the rule for our own notes, and it is stricter than `17` §8(ii) recorded: **the decision is
  not "we are private, so we may quote it" — it is that visibility is a one-way door.** Our reports already quote paths
  and never values; the exposed surface is the *finding text* in `notes/` and in a report's gate sections.

## 8. `agentskills.io` governance, plugin catalogue, and the hooks protocol: nine commits of auth, no turn boundary

- **`agenthooksprotocol/agent-hooks-protocol` — 11 commits, all in one subject: authentication and configuration
  lifecycle.** `#46` *"add OAuth client registration with CIMD and DCR"* (2026-11-17T22:53Z); token-response scope
  handling (`single-SP separators`, *"treat blank or null token-response scope as omitted"*); `#47` *"define blank token
  scopes and skipped configuration backends"* (2026-11-18T07:35:58Z) with *"diagnose and retry skipped configuration
  backends"* and *"limit configuration backoff retry to retryable causes"*; SDK 0.12.0 pins (`#45`). **No commit in the
  window touches a turn or tool boundary**, so `turn.finish.before` remains observation-only and standing question 1 is
  unchanged (read from commit titles; the catalogue files were not re-read).
  The one transferable rule is the "skipped configuration backend" handling: a backend whose configuration was *skipped*
  is now classified, diagnosed and retried by cause — the announced-fallback rule, in the protocol's own vocabulary.
- **`cursor/plugins` — 18 commits, catalogue churn** (Hospitable, LMTY, Fiscal.ai, CreateOS, HQ, Item, Expensify, Strava;
  merchant tables and merge commits). Plugin model unchanged; standing question 1 unchanged.
- **`EveryInc/compound-engineering-plugin` — 2 commits, release `v3.38.2` (2026-11-18T07:55:47Z).** The release is a
  changelog for `#2077`/`#2078`/`#2079`/`#2080`/`#2069`/`#2070`/`#2076`/`#2067`, all read in `16`–`17`; the only new
  commit is `#2082`, *"reduce unrelated test work and report type errors earlier"* — no harness claim. **The useful change
  is that `16`–`17`'s findings are now in a release**: a fix that only exists on `main` has not been delivered to anyone
  who installs the plugin.
- **`vercel-labs/skills` — 0 commits**, release still **v1.9.0** (2026-11-16T10:28:13Z).

## 9. People: two rows read — Willison (an instrument) and the Fowler outlet (which practices hold)

### Simon Willison row — "any new *instrument*?"

**Moved, and the answer is yes, with a caveat that names our own constraint.**
"External sandboxes for coding agents", **17th November 2026, 10:52 pm** (`simonwillison.net/2026/Nov/17/external-sandboxes-for-coding-agents/`),
built with **Prime Radiant** — the lab behind Superpowers, which `07` §4 read as design-only because it needs a Linux
appliance and Docker. The pattern: *"code executed by the agent runs inside a dedicated sandbox while the agent itself
lives outside of that sandbox"*, with three reference servers (`external-sandbox-v86` — Node + v86 running Alpine in
WebAssembly; `external-sandbox-container` — Apple Containers; `external-sandbox-quicksand` — Microsoft's Quicksand, QEMU +
Alpine in a Python package) offering **the same localhost API**, so *"you can then configure Pi, Claude Code, or Codex to
send API calls to that sandbox any time they want to execute code"*. Two harness features ride along: an **optional
HTTP/HTTPS allow-list proxy** — *"so you can control exactly which hosts your agent's code is allowed to communicate
with"* — reconfigurable **while the sandbox is running**, and a **credential replacement** mechanism that makes
authenticated calls *"without sharing a secret with the agent"*.

**Answer to the row's question:** the instrument is a *containment surface you can point an existing agent at*, and the
part that is a test rather than a feature is the allow-list: it makes "which hosts did this run talk to" an assertion.
**What it changes here:** nothing in a file, and one rule of the lab. `README.md`'s rule 1 (no third-party code run) and
`AGENTS.md` (no Docker, one workload at a time) mean the scan still cannot execute anything; a sandbox would be the only
route by which a scan could *prove* a claim instead of quoting it — for example running a published eval's scorer on a
fixture. That is a decision for Kevin, not a task for this row, and the honest record is that the pattern removes the
technical blocker (QEMU/Alpine in one package) but not the policy one. Cost if it were allowed: the container/QEMU path is
~2 GB and the lab's rule is one inference workload at a time, so it would displace, not accompany, a measured run.

### Böckeler row (the Fowler outlet) — "which practices are *holding*?"

**Moved: "Data Contracts", `martinfowler.com`, 18 November 2026, by Simon Harrer & Arif Wider** (Harrer co-founded
Entropy Data and sits on the ODCS technical steering committee; Wider is at HTW Berlin and formerly Head of Data and AI at
Thoughtworks Germany). Again a guest article, not Böckeler's own, and recorded as such. The answer to the row's question
is the strongest maturity statement in this queue's memory, because the practice is defined by four properties that are
each checkable: **machine-readable** (*"a structured document, typically YAML, not prose buried in a wiki. Tools,
pipelines, and AI agents can parse it and act on it directly"*), **verifiable** (*"a quality rule such as 'less than 1%
empty names' is not an aspiration but an assertion that tooling can evaluate and either pass or fail"*), **versioned**,
and **provider-driven**.

Three sections land directly on us:

- **"What Does This Mean for AI Agents?"** — *"agents treat every value as truth. Where a lack of trust slows humans
  down, it makes agents produce confidently wrong results"*, and the contract answers the questions *"on every task, and
  nobody to ask"*: schema and semantics to query correctly, quality rules and service levels *"how far to trust the
  result"*, terms of use *"what it is allowed to do"*.
- **An `AI Context` block in the artifact itself** — `instructions` (*"Annual premiums are stored in cents; divide by 100
  before reporting amounts"*, described as *"like a system prompt for the dataset"*), `constraints` (*"Do not use this data
  to make decisions about individual customers"*) and **`verifiedStatements`**: *"pair common business questions with a
  query the provider has checked, so an agent can reuse a correct answer instead of guessing one."*
- **"Data Contracts Belong in Your CI/CD Pipeline"** — `datacontract lint` (validates the contract), `datacontract
  breaking` (*"catches breaking changes against the previous version"*), `datacontract ci` (tests data against the contract
  per environment), and only then deploy plus `datacontract publish`. Plus a scheduled `datacontract test --server prod`
  on a cron.
- And the cost, stated: *"not free, and they are not worth writing for every dataset"*.

**Answer to the row's question:** what is holding is **a checkable artifact in version control that both the agent and the
pipeline read**, with the checks *inside* the artifact rather than in a tool's own language. **What it changes here:**
`tools/spec-baseline.txt` is the closest thing we have — a file both a human and the gate read — and it carries a reason
per line but **no command that re-measures it**, which is exactly the `breaking` stage's job. `verifiedStatements` is the
shape our reports' "measured here" claims lack: a question, and the command that answered it.

## 10. Ranked shortlist (7)

Ranked by (value to our harness now) ÷ (cost), with the evidence that justifies each.

1. **Carry: make the gate fail on absence, re-measure every baseline entry, keep the worse answer per check.** Four
   sources now: `15` §1's empty-repo pass; gstack **#4384**'s disclosed bypass; **#4257**'s worse-bucket rule; and today
   **#4485**, where the *record* said zero blockers while a blocker was open and the fix was to **refuse** with
   `RECEIPT_BLOCKER_OPEN`. **Files:** `tools/protocol-check.ps1` (arms at `:27`, `:40`, `:96`; unchanged since `4f7bed2`),
   `tools/spec-baseline.txt` (add `measured by: <command>` per entry), `tools/fixtures/no-instruments/`. **Cost:** ~30 min,
   no inference. Every other gate here is only as good as this one.
2. **Name the skill in the brief, because the described route measured 0 of 60** (gstack-evals **#366**; `17` §7's 0 of 3
   is the small version). Our only routes are a description index and **2** `skill://` handles in a 362-line `AGENTS.md`.
   **Files:** `C:/Users/kevin/iimage/scripts/run-plan.ps1`'s brief assembly; `AGENTS.md` only if a handle is added.
   **Cost:** ~30 min; the instrument is a census over transcripts we hold (did the named skill open?), zero inference.
3. **Clamp the nested deadline and tell the session its remaining budget** (`amd/gaia` **#8424**, **#8429**; `gstack`
   **#4451** measured 10 of 12 runs past a 100-minute stop *while it was prose*). Ours: a 25-minute slot, a session never
   told, and five tasks already lost *"at exactly 15 minutes with their work finished and no number recorded"*
   (`run-plan.ps1:446–448`). **Files:** `C:/Users/kevin/iimage/scripts/run-plan.ps1`.
   **Cost:** ~45 min + a `jq` over `PLAN.json` for tasks that ended `timed out` without a written result.
4. **An outcome field on `run-plan.ps1:1026`, shaped like `inspect_ai` #6308**: a field with an `unknown`/`None`
   value, not a subclass and not a re-used string, plus the note that adopting it changes the denominator. Still open from
   `16` §10 item 4 and `17` §11 item 5. **Files:** `run-plan.ps1`. **Cost:** ~1 h + two fixtures.
5. **The lock's owner file needs the wait-for-content half** — a correction to `17`'s recommendation, `gstack` **#4490**:
   `O_EXCL` create-then-write let the loser read an empty file, **22 of 200** pairs failed on main, **0 of 300** after;
   and `realpath`-then-`lstat` has the same window one call later. **Files:** `run-plan.ps1:221–232` (lock, stale sweep).
   **Cost:** ~1 h + a race fixture behind a shim.
6. **A rule census: for every `MUST`/`NEVER` in `AGENTS.md`, name the file that checks it or say "none".** Measured
   today: 362 lines, **no** sentence naming an executable check of a rule it states, and 6 instruments in `tools/`. #4451
   is the number that makes this urgent — limits that are only prose were breached in 10 of 12 measured runs. **Files:** a
   new `tools/rule-census.md` (a table, generated or hand-kept) + a line in `README.md`. **Cost:** ~30 min, no inference.
7. **Carry: a machine-readable vendor lock pinning the installed commit** (`17` §11 item 7). The pin facts have not moved
   (`agent-skills 1401c8b8`, `anthropic-skills 683bc88e`, `superpowers 8ca22dba`, upstream `39b723ce`). **Files:**
   `C:/Users/kevin/omp-config/sync.ps1` + a lock file. **Cost:** ~30 min.

Not on the list, with the reason: **#366's four-arm cell** ($283 spent, 720 sessions, three models) is not runnable here,
and #367's prose-route eval ($130/$250 caps) is a preregistration, not a result. **#365's office-hours rewrite eval**
($1,716 central / $2,360 at caps; a simulated founder, twins, a cross-family judge seeing only a three-line closing block)
is a design. **#6308's field** is worth taking but its `no_response` half needs a Docker sandbox. **Willison's external
sandboxes** need a container or QEMU — a policy decision for Kevin, not a task. **Data Contracts** is a shape to borrow,
not a dependency to adopt.

## 11. Checked and nothing moved

| source | what was checked |
|---|---|
| `addyosmani/agent-skills` | **0 commits** in the window; release still **0.6.16** (2026-11-14T04:33:58Z) |
| `anthropics/skills` | 0 commits; pin `683bc88e` unchanged; no licence change |
| `obra/superpowers` | 0 commits; pin `8ca22db` unchanged; still unregistered |
| `mattpocock/skills` | 0 commits (newest `4ae2317d`, 2026-10-31) |
| `kunchenguid/no-mistakes` | 0 commits; release still **v1.111.0** (2026-11-05T14:34:33Z) |
| `vercel-labs/skills` | 0 commits; release still **v1.9.0** (2026-11-16T10:28:13Z) |
| `ai-evals-course/evals-skills`, `asmartbear/asb-skills` | 0 commits |
| `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals` | 0 commits (reference only) — note the lab itself published under Willison's name today (§9) |
| `dsifry/harnesseval` | 0 commits (no commit after 2026-10-27) |
| `multica-ai/andrej-karpathy-skills` | 0 commits; dormant since 2026-04-20 |
| `georgewangyu/GeorgeCodingAgent`, `affaan-m/ECC` | 0 commits — `ECC`'s hook-linter streak has stopped, so the row is quiet rather than unread |
| `agentskills.io` + `skills-ref` | **not re-read** — no commit since 2026-08-04; five consecutive scans byte-identical; our three measured violations stand, two accepted in the baseline |
| `gstack-evals` `wiki/` `docs/all-results.md` | index unchanged in shape; 227 posts pass `bun run wiki:check` (quoted from #363/#364's own run, not re-run) |
| `thorstenball.com` / `ampcode.com` | not re-read; no row question answered by "Boxes" in `17` §12 and nothing in this window's feeds |
| `lucumr.pocoo.org` | newest post still **"AI and Irontown"** (2026-11-09); the feed's `updated` stamp (2026-11-18T06:09Z) is a feed rebuild, not an entry — checked, no finding for the row's question |
| `latent.space`, `reforge.com`, `svpg.com`, `lennysnewsletter.com`, `shreyasdoshi.com`, `producttalk.org`, `asmartbear.com`, `newsletter.pragmaticengineer.com` | not re-read this scan; the two-person budget was spent on Willison and the Fowler outlet, and the Orosz posts of 2026-11-16/17 flagged unread in `17` §10 are still unread |

**Measured here this scan** (not from any queue row): `omp` is **18.19.0**; `C:/Users/kevin/.omp/agent/AGENTS.md` is
**362 lines / 23,683 characters**, names **2** skills by handle (`skill://using-agent-skills`,
`skill://lab-evidence-discipline`) and names no executable check of any rule it states — the file lists 10 script names
(`run-plan.ps1`, `sync.ps1`, `version.py`, …) but **none of them verifies a rule in it**, and the box's 6 instruments
(`tools/check-skills-spec.py`, `protocol-check.ps1`, `spec-baseline.txt`, `daily-harness-scan.cmd`, `verify-scan.ps1`,
`worker-dashboard.ps1`) check the report protocol and the skill spec only. `tools/protocol-check.ps1` is unchanged since
`4f7bed2`, its `Pass`-on-absence branches still at **:27, :40, :96**; `tools/spec-baseline.txt` still **2** entries
(lines 12–13); `scripts/run-plan.ps1` is still `83bc7df`, its lock still `New-Item -ItemType Directory` at **:227** under
the *"Directory creation is atomic on Windows"* comment at `:221`, its timeout path still writing
`TIMEOUT: <id> after N minutes, <k> commit(s)` at **:1020** and returning `"session exited $($process.ExitCode)"` at
**:1026**, and its own history of the nested deadline at **:446–448** (*"five smalls died at exactly 15 minutes with their
work finished and no number recorded"*). `docs/` still holds four files and `docs/EVAL-CELL.md` still does not exist.

**One correction to `17`'s wording**, not to a claim: `17` §12 said `tools/fixtures/` holds `bad-skills/` and
`not-a-skill-name/` as siblings; `not-a-skill-name/` is **nested inside** `bad-skills/`, so the fixture set is one
directory holding one bad skill — and there is still no `no-instruments/`.

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, 9 commits — the number.** **#366** (2026-11-18T12:15:15Z) delivery-route results, 720 rows: Opus **0/60 none, 0/60 described (skill never loaded), 46/60 gstack-shaped, 39/60 command**; Sol 48/59/60/60; particle-1 1/4/53/49; command−shaped **−11.7 (−24.1, +1.1)**; frozen reading *"no route reaches the bar"*; blind hand reading κ 0.86 puts Opus at 47 and 44–48; $283.03 of $560. **#367** (14:27Z) preregisters the prose-route eval (`CLAUDE.md` block vs prompt-routing hook, 80% load bar, $40/$130/$250) with a keyless finding that **gstack's shipped hook names no skill on any of the 62 prompts**. **#363** (2026-11-17T19:23Z) correction post: the preregistered second reading was never printed (breaks 4/52, 5/49, 7/54), **6 of 62 "broke a test" verdicts are log lines a parser counted as tests**, one-unit drop moves −7.1→−5.2 / −5.6→−3.5 / −3.8→−1.9. **#364** 18 of 161 sessions read: all 18 rewrote production code, 16 changed behaviour, 13 said they fixed bugs. **#365** (23:48Z) office-hours rewrite preregistration, $1,716/$2,360 |
| `garrytan/gstack` | **moved, 32 commits; release still v1.100.0.0 (2026-11-17T14:10:34Z).** **#4485** (12:51Z) the record wrote **zero blockers** while a second-model blocker was open — now `RECEIPT_BLOCKER_OPEN` refuses, Step 11's row is written `via: ship`, and two tests that encoded the old behaviour were changed. **#4484** (11:29Z) `SKILL.md` said *"never approve"* while `DRIVER.md` said record the relayed reply — measured: one relayed `"rec"`, one session APPROVED, one stayed `gate_pending`; one rule rendered into both, +282 bytes paid by 294 cut under a parity cap, pins lowered. **#4490** (15:08Z) `O_EXCL` create-then-write let the loser read an empty file — **22 of 200** pairs failed, **0 of 300** after a 2 s wait for JSON; a `realpath`/`lstat` window too. **#4473** (03:47Z) a reused CI pass that only passed on a re-run prints `rerun=<files> attempts=<list>`. **#4486** (12:57Z) security findings redacted in PR bodies on **every** repository, because *"a private repository can also go public with its PR history"* |
| `UKGovernmentBEIS/inspect_ai` | **moved, 29 commits, release 0.3.291 (2026-11-17T22:04:08Z).** **#6308** (2026-11-18T11:57Z) `SandboxTimeoutError.reason: Literal["command","no_response","unknown"]`, `None` = no classification; a subclass was rejected in review; adopting the scorer pattern changes the denominator so it bumps the task version; the remote helper measured **3.3×** slower than plain `exec` (5.90 vs 1.79 s). **#6616** (15:49Z) `multiple_choice` parsing backtracked **cubically** (`"ANSWER:" + " "*2000 + "!"` ≈ 20 s, hours at 16 KB) **on the event loop, freezing every sample**; now linear, 800k fuzzed inputs identical, the new test hangs on the old code. #6605 `empty_attempt()` for selection workers; #6290 one task queue/dispatcher design; #6615/#6617/#6596 sentinel→person escalation |
| `amd/gaia` | **moved, 20 commits; `Release v0.26.1` #8438 (2026-11-17T17:34Z) merged, API still newest `v0.26.1-rc2` (22:08Z).** **#8428** (20:29Z) *"over 466 real calls that wrapper was about **30% of every result**, and on a short command it was bigger than the output itself"* — short result **480 → 170** chars, `@tool(model_view=…)`. **#8424** (17:26Z) a command's 600 s default ran past a 720 s turn limit so **the turn was killed before it wrote its result**; commands are now clamped to the time left and refused under 5 s. **#8429** the limit is stated with the request. **#8446** (21:25Z) a mid-reply stall is retried twice instead of ending the turn |
| `EveryInc/compound-engineering-plugin` | **moved, 2 commits, release v3.38.2 (2026-11-18T07:55:47Z)** — the release is the changelog for `16`–`17`'s fixes (`#2067`, `#2069`, `#2070`, `#2076`–`#2080`); the only new commit is `#2082` (CI scope/type errors), not a harness claim |
| `cursor/plugins` | **moved, 18 commits** — catalogue churn (Hospitable, LMTY, Fiscal.ai, CreateOS, HQ, Item, Expensify, Strava). Plugin model unchanged; standing question 1 unchanged |
| `agenthooksprotocol/agent-hooks-protocol` | **moved, 11 commits, all auth and configuration lifecycle** — `#46` OAuth client registration (CIMD + DCR), token-response scope handling, `#47` blank scopes + *"diagnose and retry skipped configuration backends"*, SDK 0.12.0 pins. **No turn or tool boundary touched**; `turn.finish.before` still observation-only (read from titles) |
| `simonwillison.net` (people) | **read, moved — an instrument.** "External sandboxes for coding agents" (**17 Nov 2026, 10:52 pm**), with Prime Radiant: agent outside, code inside, three servers on one localhost API (v86/WASM-Alpine, Apple Containers, Quicksand/QEMU), an allow-list proxy reconfigurable while running, and credential replacement so *"without sharing a secret with the agent"* |
| `martinfowler.com` (Böckeler row) | **read, moved** — "Data Contracts", **18 November 2026**, Simon Harrer & Arif Wider: machine-readable / verifiable / versioned / provider-driven; an `AI Context` block with `instructions`, `constraints` and **`verifiedStatements`**; CI stages `lint` → `breaking` → `ci` → `publish` plus a nightly `test --server prod`; *"agents treat every value as truth"*; and the cost, *"not worth writing for every dataset"* |
| `lucumr.pocoo.org` (Ronacher row) | **checked, no movement** — newest entry still "AI and Irontown" (2026-11-09); the feed's `updated` stamp moved, the posts did not |
| `tidyfirst` (Beck row) | **checked, feed empty** — no entries parsed this scan; recorded as unread rather than as "nothing moved" |
| `addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers`, `mattpocock/skills`, `kunchenguid/no-mistakes`, `vercel-labs/skills`, `dsifry/harnesseval`, `ai-evals-course/evals-skills`, `asmartbear/asb-skills`, `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals`, `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent` | **checked, zero commits** in the window. Releases unchanged: CE v3.38.2 (was 3.38.1 — see its row), `vercel-labs/skills` v1.9.0, `no-mistakes` v1.111.0, `agent-skills` 0.6.16 |

## 13. What this scan did not do

No clones, no installs, no builds, no third-party code run, no inference, no benchmark. `gstack-evals`' paid results were
read from merged PR bodies, never re-run. `gh` was used read-only. Nothing was written outside `C:\Users\kevin\harness-lab`;
`/tmp` held fetched HTML/markdown for reading only. No instrument was re-run to confirm a recorded result — `15` already
measured the empty-repo pass, and the gate's `Pass`-on-absence lines were **re-read, not re-executed**. The only
GitHub-side requests were `commits?since`, `releases` and `pr view` over the queue's own repos. `AGENTS.md`,
`scripts/run-plan.ps1` and the vendor tree were read, not touched.
