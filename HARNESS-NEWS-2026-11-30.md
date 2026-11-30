# HARNESS-NEWS-2026-11-30 — a correct refusal with the wrong blast radius ended both runs, and the smoke built the same day cannot see what broke them

**Scanned 2026-11-30**, window = `2026-11-29T16:15Z` -> `2026-11-30T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh release view` over `garrytan/gstack-evals`,
`garrytan/gstack`, `garrytan/g-harness-evals`, `amd/gaia`, `UKGovernmentBEIS/inspect_ai`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `vercel-labs/skills`, `mattpocock/skills`,
`EveryInc/compound-engineering-plugin`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`,
`agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`, `prime-radiant-inc/*`; `curl` over six feeds, `agentskills.io/specification.md`,
two `martinfowler.com` pages and one `lucumr.pocoo.org` post; `omp --version`; `git -C` over the three vendor
trees; `find`/`ls` over `C:/Users/kevin/.omp/vendor`, `C:/Users/kevin/.omp/agent`, `tools/`; and
`powershell -File tools/protocol-check.ps1 -Repo <empty dir>` once in a `%TEMP%` directory (created and removed).
Nothing written outside this repository. The wrapper was **not** run: `SCAN-OK` reaches a real `omp` session,
which this scan's rules forbid.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in
104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted
on its own numbers), `27` (the shootout shipped, and 14 of 29 calls turn on one classification), `28` (an eval
stopped for supply, and the stop rule was checked at launch), `29` (a refusal on HTTP 200 read as an ordinary reply).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack-evals/pull/475 and its post under
`wiki/board/2026-11-29-capy-skill-pack-h2h-sol-particle-stop/README.md` ,
https://github.com/garrytan/gstack-evals/pull/485 , https://github.com/garrytan/gstack-evals/pull/500 ,
https://github.com/garrytan/gstack-evals/pull/495 , https://github.com/garrytan/gstack-evals/pull/489 ,
https://github.com/garrytan/gstack-evals/pull/481 , https://github.com/garrytan/gstack-evals/pull/496 ,
https://github.com/garrytan/gstack/pull/4915 , https://github.com/garrytan/gstack/pull/4910 ,
https://github.com/garrytan/gstack/pull/4927 , https://github.com/amd/gaia/pull/9393 ,
https://github.com/vercel-labs/skills/pull/2882 , https://github.com/mattpocock/skills/pull/1508 ,
https://martinfowler.com/fragments/2026-11-20.html , https://lucumr.pocoo.org/2026/11/28/bob/ .

**The day in one sentence: the run ledger's one-open-per-trial rule held — no trial was counted twice — and the
refusal that proved it halted the driver instead of the session, so the skill-pack head-to-head stopped at 421 of
849 runnable Sol sessions and 394 of 1,245 particle-1 sessions with no verdict, and the keyless smoke merged the
same day states in its own limits that it cannot see the defect class that stopped the live run.**

- `gstack-evals` **#475** (merged `2026-11-29T23:45:45Z`) publishes the stop and no comparison: *"A resume tried
  to reopen a trial that had already opened; the driver refused it as designed and halted both runs."*
- **Nothing woke the operator**: *"Both runs sat idle about 48 hours before anyone found the stops."*
- `gstack-evals` **#485** (`03:35:39Z`) adds a keyless smoke — six active lanes, **255 checks, under a second** —
  whose stated limit is the exact layer #475 died in: *"Tier 0 runs no Claude Code or Codex session and no Docker."*
  `#500` (`15:44:53Z`) then records what unit tests with a mock `exec` hid: real Claude runs threw `ENOENT`
  *"before spawning review-units"*, on try 0, before any model call.
- `gstack-evals` **#489** (`05:16:09Z`) makes an **allowlist entry fail its own check when it goes stale** — the
  rule our `tools/spec-baseline.txt` explicitly refuses (`"does NOT fail"`), on day fifteen of §11.

Commit counts in the window: `gstack-evals` 28, `amd/gaia` 56, `gstack` 26, `inspect_ai` 9, `vercel-labs/skills` 4,
`mattpocock/skills` 4, `no-mistakes` 1, `cursor/plugins` 1; **zero** in `g-harness-evals`,
`compound-engineering-plugin`, `anthropics/skills`, `agent-skills`, `superpowers`, `agent-hooks-protocol`,
`harnesseval`, `asb-skills`, `evals-skills`, `superpowers-evals`, `smevals`.

## 1. `gstack-evals` #475: the rule held, the refusal killed the run, and nobody was told

The day's only published result is a *stop*, and its own takeaways name the defect precisely. From the post:

> *"When the run was resumed after an earlier stop, one session whose first attempt had already opened was
> restarted as if new, with no rerun named. The driver refused the second open, as designed, so no trial was
> counted twice. But the refusal halted the whole driver, and both counted runs stopped short."*

The repair the lab writes for itself is one sentence, and it is a scope statement:

> *"build resume so it settles finished trials from their records and reruns an opened trial only through the
> named-rerun path, and test that resume on a copy of the real records before you relaunch"* — *"a refusal stops
> that one session, not the run"*.

Counts, from the restored run records:

| Part | Planned | Scored | Gap | Incomplete | Left out |
|---|---|---|---|---|---|
| S, GPT-6.2 Sol in Codex | 1,000 | **421** | 5 (1 upstream, 4 infrastructure) | 423 | 151 (the GSD arm) |
| P, particle-1 in Claude Code | 1,245 | **394** | 1 (infrastructure) | 850 | 0 |

Two review notes the post itself records, both population defects: the all-results row gives Sol's denominator as
1,000 *"without saying 151 of them were the left-out GSD arm (421 of the 849 sessions that could run were scored)"*,
and the post gives reasons for the 6 ordinary units dropped at rebuild but only a count for the 3 security ones.

Pilot exposure, as the frozen detectors read it (pack loaded / procedure seen, out of the arm's pilot sessions) —
this is the first such census for the packs we vendor:

- **Sol:** none `0/0 of 10`, gstack `10/10`, gstack with the sentence `6/6`, **Superpowers `6/0 of 10`**,
  **agent-skills `10/0 of 10`**, GSD `10/0`, tstack `6/5`.
- **particle-1:** Superpowers `10/0`, **agent-skills `10/8`**, GSD `10/4`, gstack `10/10`, pstack `10/0`.

Provider safety stops: *"7 of 24 security-unit sessions ended on OpenAI's cyber-policy filter, in Superpowers,
agent-skills, GSD and tstack, and none in the no-pack or gstack arms."*

**Does it apply here?** Twice, and both are our own open defects. (a) `run-plan.ps1` collapses every non-zero exit
into `"session exited N"` (`:1566`), so a refusal like this one would be recorded as an ordinary session failure
with no scope — and our own record says the abnormal end is where we cannot answer "did it die with work finished?":
**61 of 114** driver `plan-*.log` files carry a `TIMEOUT:` line, **54** of them with no commit count (`20` §10).
(b) The 48-hour idle window is a *notification* gap, and our loop has the same one: a halted driver and a running
driver look identical in `logs/`, and the `devloop.ps1` table reads the same files the halted run stopped writing.
**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (proposal only, other repo) — an exit class that names its
scope (`REFUSED trial <id>: already open; continuing`), and a stop record a reader can see without tailing a log.
**Instrument**: resume a plan loop against a copy of its own real records, with one task whose ledger row is
already open; the run must finish the other tasks and record the one refusal. **Cost**: ~2 hours; the copy is the
whole point, since the post's own line is *"test that resume on a copy of the real records"*.

## 2. `gstack-evals` #485 + #500: a one-second keyless smoke, and the layer it states it cannot see

`#485` is the cheapest instrument in this queue by two orders of magnitude, and it is built as an *enumeration*
rather than a test suite:

- For each non-frozen lane — eng-build, eng-planted, harness-mechanics, outcome-skills (`/cso` sub-lane), tbv,
  weekly-stable — and each open workbench loop, on three chosen units, per arm: the arm's first request goes
  through the judge adapter to a local fake upstream and back; the part under test reaches each gstack arm and the
  no-gstack arm carries none of it; **the lane's grader reads a good reply and rejects a malformed one**; and the
  judge request returns a label.
- Tier 0 *"runs keylessly in under a second on all six active lanes (**255 checks**) and skips the 14 frozen ones."*
- Its limit is written down: *"Tier 0 runs no Claude Code or Codex session and no Docker; it checks the code that
  builds each arm, routes its requests and reads its replies."*

`#500`, merged twelve hours later, is the same day's proof of what that limit costs. In `compare try`,
`reviewUnitsRunner.run` created `req.dir` only inside the Codex branch, and `execLogged` created only `o.cwd`;
unit tests passed a mock `exec`, so nothing failed until a real Claude run:

> *"real Claude runs threw `ENOENT` opening `smoke-claude/review-units-claude.log` before spawning review-units"* —
> and it fired *"immediately on try 0 smoke before any model call or spend."*

And #475 reports the same class one layer out: *"A keyless stub that answered with msg_ ids passed our preflight,
so the first real particle-1 session failed the served-by check"* — the provider accepts `X-Generation-Id`, not the
`msg_...` body id, and the stub implemented the shape the stub chose.

**Does it apply here?** It is our gate's missing second half, and the citation is our own baseline's header: *"If an
entry stops reproducing … the gate says so as a note and does NOT fail."* Three rules transfer, in increasing order
of cost: (a) a smoke is an **enumeration of arms**, so a new lane that is not in the list is not covered — write the
list down and count it; (b) every arm check needs a **good and a bad input** (our `tools/fixtures/` holds one
directory, `bad-skills`, and nothing good); (c) a fake upstream validates only the shape the fake implements, so one
real session has to run before the first counted one — which is what #475 did not get. **Files**:
`tools/protocol-check.ps1`, `tools/fixtures/good-skills/` (new). **Instrument**: the checker runs against both trees
and the smoke prints `N arms checked` where N is enumerated, not inferred. **Cost**: ~1 hour.

## 3. `gstack-evals` #495: the pin is checked against the token that will actually run

Four gaps closed before the first L1 and command-grader loops open (`11:48:56Z`), and one of them is the third
instance of a defect family this queue has already paid for twice:

- **Grader pin**: *"The pin is checked against one token: `argv[1]` when `argv[0]` is a runtime (`bun`, `node`,
  `deno`, `python`, `python3`, `bash`, `sh`, `ruby`, `perl`), otherwise `argv[0]` written as a path such as
  `./score.sh`. A bare name, which the OS would look up on PATH, and a flag in that place are refused."*
- **Ledger port**: `launch.sh` waits for its own service to print the port it bound and *"starts no VM … exits 8
  with an `E_LEDGER_PORT_BUSY` line"* if another process took the port **after** the check.
- **Ordering of two terminal states**: *"A step whose sessions ended at a cap is recorded as `CAP_STOP` before the
  deadline check, so cap memory refuses the next try"* — because a deadline that fires *after* a cap would otherwise
  erase the cap.
- **Repeated cells**: the runner reads every journal line so *"the smoke's one-session-per-cell check sees a
  repeated cell"*, and the grid step refuses duplicates *"before grading"*.

**Does it apply here?** The family, named: `depcruise --validate src` printed usage and exited 0 because `--validate`
swallowed the path (`14` §1); `bun test .github/scripts/x.test.mjs` was a name filter that ran nothing (`14` §1);
now a grader pin can pass while different code scores. All three are *the checker verified a string, not the
invocation*. Our gate has the same hole in one place — it judges the spec checker's *exit code and parsed JSON*
without recording which interpreter and which path produced it, which is also `29` §2's finding (no receipt field to
inspect) one layer down. **Files**: `tools/protocol-check.ps1` (record the argv it ran, refuse a bare name).
**Instrument**: a fixture where the checker is shadowed on `PATH` by a script that exits 0; the gate must not go
green. **Cost**: ~30 minutes.

## 4. `gstack-evals` #489 + #481: a price table with dates, an allowlist that expires, and a judge checked against a blind panel

`#489` (`05:16:09Z`) is the day's most directly transferable rule because it inverts ours:

- Prices live in one table with `schedule: [{ from, price }]` and batch rates; `priceAt(model, at, mode)` gives the
  rate *in force when a call was made*, so *"a change never reprices an earlier call"*; `maxPriceOverWindow` reserves
  the highest rate across a lease's life so a scheduled step-up cannot under-reserve.
- `bun run prices:check` fails CI on *"a per-token price literal outside `prices.ts`"*; `scripts/prices-allow.txt`
  lists the exceptions *"each with a dated reason; **a stale entry fails the check**."*
- Batch judging is half price, reserved at the worst case before sending; *"a batch that ends with no result file,
  or whose client died between its submit and sent lines, closes at its whole reservation … never at zero."*

`#481` (`02:47:35Z`) makes the judge itself an instrument: four blind voters less the judge's own model, *"items are
named by labels minted from random bytes"*, each voter's order seeded from recorded bytes; *"known-answer anchors
(at least one per label) give each voter an accuracy. A voter under 80% is flagged … it still votes, and dropping it
stays a Captain decision"*; and *"An errored, refused, truncated, empty or unparsed reply is never a vote, so a 1-1
split with a voter missing is 'can't tell'"* — with the five failure classes *"counted apart and stay in each
voter's denominator."* Gate: ≥100 majority items, can't-tell ≤20%, Cohen's kappa ≥0.6 (*"undefined kappa fails"*),
exits 0/3/2/10 for pass/fail/incomplete/cap.

**Does it apply here?** Yes, to the two-line `tools/spec-baseline.txt` that is now our only allowlist. It carries an
*acceptance* date (`accepted 2026-11-08`) and a reason, and the gate's own header says a finding that stops
reproducing is a **note, not a failure** — the exact inverse of #489's rule, chosen because the alternative was a
gate nobody reads. #489 shows the third option: an acceptance is re-justified by a date, and a line whose finding is
gone *fails* so a human either fixes the pin or deletes the line. **Files**: `tools/spec-baseline.txt`,
`tools/protocol-check.ps1`. **Instrument**: add a third baseline entry quoting a string the checker does not
produce; the gate must fail with `stale entry`, not print `ok`. **Cost**: ~40 minutes. (On the shortlist since
`28`, item 2; unbuilt — third day.)

## 5. `gstack` #4915: evidence bound to the commit, the tree, and the job that produced it

Merged `06:30:41Z`. A required remote check could be cleared from *"a green run of an older commit, or one whose job
failed or was skipped"*. The repair binds the evidence to the artefact:

- `clear --remote <workflow>/<job> --run-url <url>` takes *"a run of the check's own workflow only at the recorded
  head and tree, with its job (every matrix cell) passed"*, and *"a last re-read of the run refuses if it changed
  while being checked."*
- New refusals: `head_mismatch`, `tree_mismatch`, `job_missing`, `job_not_success`, `job_skipped`, `run_changed`.
- A skip counts only when a base-branch run profile lists it as skippable **and** the gate job printed
  `GSTACK_SKIP <job name>` **and** the workflow and gate inputs match the base; *"Push runs, main-push reuse and
  land's merged-tree run never take a skip."*

**Does it apply here?** It is §11's disease with a name. Our gate accepts a checker's exit code as evidence about
the tree in front of it, and yesterday's `29` §1 showed the same gate cannot say *how* an accepted error ended.
The three fields to copy are cheap: **which commit**, **which tree**, **which job/program**. The fourth is the one we
would not think of: *re-read the evidence at the moment of decision*, because a run can change between check and use.
**Files**: `tools/protocol-check.ps1` (a receipt line: `arm=<name> instrument=<path>@<sha> head=<sha> verdict=<v>`),
`ai_bench/image-models-20261020`'s merge-equivalence gate (proposal only, read-only repo). **Instrument**: the gate
prints a receipt a reader can re-check with `git cat-file`; today it prints three `ok` lines. **Cost**: ~45 minutes.

## 6. `gstack` #4910: the weekly benchmark now blocks a stable cut, and its own first record spans zero

Merged `02:16:55Z`; the switch `BENCHMARK.hold` goes `true` — the gate logic itself shipped in `#4755` and this only
turns it on. With a HOLD, *"a regular or blocker-only cut waits, the 7-day forced cut goes red, and a hand-run cut is
refused unless it carries a written waiver"*, while *"Security, data-loss and regression fixes still ship."*

The first live read, quoted in the PR:

```
BENCHMARK: NO_CHANGE weekly-2026-w48 candidate=778934c098f5 stable=v1.104.1.0 claude-opus-5-5
  -1.8 [-4.0, +0.4] on 390 pairs; vs no gstack +1.5 [-3.4, +6.5]; 1 flag (holding)
```

Two facts worth more than the switch: the classified number is `NO_CHANGE` **because the interval spans zero**
(the same interval that would be called a loss if read as a point estimate), and the known gap is stated —
*"a persistently unreadable weekly read holds regular cuts until the 7-day forced cut, with only a notice."*

**Does it apply here?** This is the first benchmark in the queue that can *stop* something, which is the property
`15` says our gate lacks. But the transferable half is the classification: our driver's budget line
(`scripts/run-plan.ps1:571-587`) prints a number (`p90 of the finished tasks`) with no population and no interval,
so a reader cannot tell a measurement from a guess. **Files**: `run-plan.ps1` (proposal), `HARNESS-NEWS-<date>.md`
(a number states its population and its uncertainty). **Instrument**: print `budget: N min (p90 over 32 of 129 rows,
no interval)`; the review note above is why the interval has to be printed too. **Cost**: ~30 minutes.

## 7. Smaller movements, each one rule

- **`gstack-evals` #496** (`12:58:40Z`) — a **$0 deterministic grader** for the loop that will tune `/review`:
  blocker recall on file and line, a `--line-window` of 25, *"incomplete parses score null, missing or malformed
  ones 0"*, a `graderPinProblem()` check, and a committed `loop.json` with MDD **0.225 on 14 units at SD 0.30** and
  worst try **$88**. The detail worth copying: *"Tier 0 smoke's synthetic session has `files: []`, so the grader
  refuses it"* — the smoke cannot be mistaken for a counted try. Ours has no grader at all; a `$0` grader is the
  cheapest thing in this queue to build and the only one a loop can decide on without a model.
- **`gstack` #4915's neighbour, #4927** (`15:51:40Z`) — a release finish stopped asking for a new review of files
  *"a base branch's settings hide from every reviewer"*; now `REVIEW_EXCLUDED: <path>` and `excluded=<n>`. The rule:
  a gate that demands work no instrument can perform is a hang, not a check.
- **`amd/gaia` #9393** (`08:33:04Z`) — a leftover `%NVM_HOME%` in `PATH` made GAIA *"ask before every read-only
  command … and nothing told the user why"*; reads now run with *"a PATH with only absolute entries"*. The line to
  keep is the test surgery: *"`test_a_relative_path_entry_asks` encoded the old ask-always behaviour and is replaced
  by its inverse."* A test that encodes a defect is inverted, not deleted.
- **`amd/gaia` #9316** (`08:32:59Z`) — `find_files` *"says when its list stops short of a total."*
- **`vercel-labs/skills` #2882** (`04:24:06Z`) — `skills add` now checks installed skills for upstream updates and
  prints `1 global skill has new updates`. It is exactly the pin-drift check this lab does by hand. Its silent
  branch is the interesting one: *"It prints nothing when the check is incomplete (timeout, rate limit), fails, or
  finds no updates. It never prints a partial count."* That is correct for a notice and wrong for a gate — `29` §1
  (#472) is the rule a gate needs: **`unavailable` is never `natural`**. Release `v1.9.1` (2026-11-27T05:06Z).
- **`mattpocock/skills` #1508** (`09:30:05Z`) — the pack's `/wayfinder` frontier query told the agent to run
  `gh issue list --state open` *"scoped to the map's sub-issues"*; `gh issue list` cannot scope to a parent and
  *"stops at 30 issues by default"*, so *"the map's frontier tickets could fall off the list."* Now the reporter's
  API query. A query that silently truncates its own population is §6's defect in a different medium.

## 8. People

Two rows read: one from the Böckeler outlet (a Fowler fragments post, not hers), one Ronacher post from outside the
window and unread since his last check.

**Birgitta Böckeler's outlet** (question: which practices are *holding*?) — **moved**, and the item is a measurement
rather than an opinion. "Fragments: November 20" (Martin Fowler, **2026-11-20**; her row's outlet, not her byline):
a Marcus Borg experiment on whether healthy code is cheaper for agents to review — *"Between a typical unhealthy
pull request (CodeHealth 2.8) and a typical healthy one (9.7), that adds up to **22 to 35%**"* — over **three LLMs,
465 pull requests on 246 open source repositories**, *"each pull request … put through a review and fix pipeline
involving five agents"*, with Complex Method and Complex Conditional named as the smells that raise cost. The same
post quotes Steve Yegge telling everyone to *"slow down with software factories"*: *"If you don't pace your AI to
human speeds, everything starts breaking around you"* and *"There's an argument for keeping the agents to a
human-governable speed … limited by those the agents are supposed to serve."* **What it would change here**: our
gates measure startup, folder and refresh budgets, and nothing measures the *review* cost a loop creates — which is
the number the 22-35% band is about. We cannot run CodeScene; the cheap proxy is review minutes per merged change,
which `PLAN.json` does not carry.

**Armin Ronacher** (question: how does he keep agent output checkable?) — **moved outside the window, and it does
not answer the question**. "Bob's Company" (**2026-11-28**), a parable with no numbers: a 16-engineer owner fires
all but three of his engineers, *"the skeleton crew that remained now spends their days 'reviewing' PRs sent by Bob
and his clanker"*, *"engineers wake up to an avalanche of slop on Monday."* It is the human-cost half of Yegge's
claim, in fiction. Recorded as a counter-argument, not a finding: nothing in it is testable here, and its value is
that it names the cost our ledger does not count — the review time a nightly loop spends other people's mornings.

## 9. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The gate fails on absence and counts its arms (`15`'s fifteenth day; `#485`'s enumeration) | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; it exits **0** today | ~1 h |
| 2 | An allowlist entry expires: stale fails, not notes (`#489`'s `prices-allow.txt`) | `tools/spec-baseline.txt`, gate | a third entry quoting a string the checker never prints must fail the gate | ~40 min |
| 3 | Every detector gets a good input and a bad one (`#485`'s good/malformed grader pair) | `tools/fixtures/good-skills/` (new), gate | the checker runs against both trees; today one exists | ~1 h |
| 4 | A refusal names its scope, and a stop is visible without tailing (`#475`: "stops that one session, not the run") | `run-plan.ps1:1566` (proposal, other repo) | resume a copy of real records with one already-open row; the run finishes the rest | ~2 h |
| 5 | The receipt names the instrument: path, sha, argv, verdict (`#4915`, `#4886`) | `tools/protocol-check.ps1` | shadow the checker on `PATH` with an `exit 0` script; the gate must not go green | ~30-45 min |
| 6 | A number states its population and its interval (`#4910`'s `NO_CHANGE`, `#475`'s 1,000-vs-849) | `run-plan.ps1:571-587`, report template | the budget line names `32 of 129 rows` and says "no interval" | ~30 min |
| 7 | Watch: a $0 deterministic grader as a loop's decision rule (`gstack-evals` #496) | none yet | the grader refuses the smoke's synthetic session (`files: []`) | none |

Items 1-3 are one file's worth of work and should land together; item 2 is on its fourth day. Items 4 and 6 are
another repository's scripts, so they are proposals here, not edits. Item 7 is a design to read before we build any
grader of our own.

## 10. Checked, nothing moved

| source | state |
|---|---|
| `garrytan/g-harness-evals` | **zero commits**; newest release state unchanged (H10 was the last read, `23` §3) |
| `EveryInc/compound-engineering-plugin` | **zero commits** in-window; still v3.39.0 (`29` §5) |
| `anthropics/skills` | **zero commits**; pin `683bc88e` (2026-10-05) unchanged, still 5+ behind |
| `addyosmani/agent-skills` | **zero commits**; pin `1401c8b` (2026-10-03) unchanged |
| `obra/superpowers` | **zero commits**; pin `8ca22db` (2026-09-25) unchanged, still unregistered |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits**; still Working Drafts (`11` §8) |
| `dsifry/harnesseval` | **zero commits**; still no commit after 2026-10-27 |
| `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals` | **zero commits** each |
| `agentskills.io` specification | **re-fetched, unchanged text** — `description` *"Max 1024 characters"*, *"Keep your main `SKILL.md` under 500 lines"*; the page's own `lastModified` footer is no longer served by the markdown alternate, so this is a text comparison, not a dated one |
| `UKGovernmentBEIS/inspect_ai` | **9 commits, no release** (0.3.292, 2026-11-23) — #6773: *"model calls outside an eval use their own `max_connections` instead of the first one used in the process"* (process-global state leaking between calls); #6538 a design doc for limit precedence; #6824 sentinel step cards. Nothing on our row |
| `kunchenguid/no-mistakes` | **1 commit** — #1863 `fix(scm)`: PR head lookup errors now include *sanitized* `gh` stderr, the same class as its 2026-11-10 fix (`10` #1754) one layer out |
| `cursor/plugins` | **1 commit** — #1384, a catalogue merge (Shopback). Plugin model unchanged; standing question 1 unchanged |
| `amd/gaia` | **56 commits**, no release after v0.27.1 (`9375`); nothing new on the harness-improvement claim. #9315 developer-mode eval that picks a coder is the only eval-shaped item and it carries no numbers in its title or body |
| `garrytan/gstack` | **26 commits, releases v1.105.2.0 → v1.105.4.0 (published 14:06:38Z)**; `#4929` stamps v1.105.5.0 at `16:00:22Z` with no release page yet — the stamp-then-publish lag recorded on 2026-11-14 |
| Marty Cagan (`svpg.com`) | **no new post** since 2026-11-06; the newest five are Oct–Nov, none in-window |
| Kent Beck (`tidyfirst`) | feed unreachable today (empty response, 25 s timeout); **not read**, no claim made |

## 11. Measured here today: `omp` is 19.3.0, and this repository's gate is on day fifteen

Run in-window, on our own surfaces only.

- **`omp --version` reads `omp/19.3.0`.** Our queue's last measurement was **18.18.3 on 2026-11-10**; the jump is
  two major lines and nothing in this repository had recorded it. Re-read against 19.3.0: `omp://extensions.md`
  still carries `session_stop` (main-session stop hook, awaited before settle, `{ decision: "block", reason }`,
  8-continuation advisory cap) and adds three things we did not have notes on: `session_before_shutdown`, a
  **cancelable** close gate where operator dialogs do not count against the 30-second handler budget, whose own
  example is `ctx.ui.input("Did this session reach its goal?")` followed by `appendEntry("session-outcome", …)`;
  `session_clear`; and `ctx.models.family(model)`, *"an opaque lineage token for 'same family?' checks"* — the
  cross-family helper `gstack` #4886 built by hand in `29` §2, now a one-call API here. Two limits stay true:
  *"Forced closes never emit it: … OS signals"* (so a driver timeout is still outside the gate), and
  `omp://hooks.md` lists `turn_end` with no return shape (legacy page; `session_stop` is the supported half).
- **Vendor pins unchanged, and the correction that they can be verified at all**: each tree is its own git
  repository — `git -C C:/Users/kevin/.omp/vendor/agent-skills rev-parse --show-toplevel` returns the tree itself,
  and `log -1` gives `1401c8b` (2026-10-03) *"Merge #641: add a written bar for host guides, revert #616 and #617"*;
  `anthropic-skills` `683bc88` (2026-10-05) *"Update claude-api skill: managed-agents-onboard … (#1962)"*;
  `superpowers` `8ca22db` (2026-09-25) *"Release v6.4.2: leaner plans from writing-plans (#2384)"*. **60** `SKILL.md`
  files. **Correction**: `SOURCES.md` has said since **2026-11-21** (lines 500, 683, 718) that the vendor trees hold
  **no `.git`**, on the strength of a `git -C … rev-parse` that *"reports not a git repository"*. It does not: on
  this box `git -C /c/Users/kevin/harness-lab rev-parse --show-toplevel` fails with
  `fatal: cannot change to '/c/Users/kevin/harness-lab': No such file or directory` (git 2.55.0.windows.4) — a
  **path-form** refusal on the MSYS `/c/…` spelling, which reads exactly like a repository verdict. The same trees
  with `C:/…` resolve. So the pins are checkable and all three match; the eleven scans that repeated the
  no-`.git` line were repeating a path error, not a measurement. Drift against upstream is still unmeasured today
  (that needs a compare call per pack, which this scan did not make).
- **Zero extensions, zero hooks**: neither `~/.omp/agent/hooks` nor `~/.omp/agent/extensions` exists.
- **`tools/protocol-check.ps1 -Repo <empty dir>`**: three lines — `ok no notes/ directory`, `ok no spec checker`,
  `ok no dashboard` — then `protocol: all checks passed`, **exit 0**. Fifteenth consecutive day, unmoved since `15`.
- **`tools/fixtures/`** holds one directory, `bad-skills`. **`tools/spec-baseline.txt`** holds **2** accepted
  entries, both dated 2026-11-08, and its header states a non-reproducing entry is *"a note and does NOT fail"* —
  the sentence §4 measures against.

---

**Correction policy**: claims above are dated by GitHub commit or merge time, by the page's own date, or by the local
command that produced them. Anything inferred rather than observed is marked; nothing in this report was measured by
running a model, a third-party tool or a benchmark.
