# HARNESS-NEWS-2026-11-20 - the route got better and the outcome did not move, and the gate we called inexpressible is in our own binary

**Scanned 2026-11-20**, window = `2026-11-19T16:15Z` -> `2026-11-20T16:15Z` (since `19`'s report was written).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh pr list` / `gh release view`, `curl` over six feeds,
`omp --version`, `omp read omp://hooks.md` and `omp://extensions.md`, `strings` over two local `omp` binaries,
`find`/`grep`/`awk` over `C:/Users/kevin/.omp/{agent,vendor}` and this repo's `tools/`, and `C:/Users/kevin/iimage`
(`scripts/run-plan.ps1`, `logs/` - read only). Nothing written outside this repository; fetches went to `%TEMP%\hns20`.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the engineered chain by
37.9 points), `18` (the described skill-entry route measured 0 of 60), `19` (the route that fires is a line before the
turn).

**Today the same lab that measured yesterday's win published the end-to-end number, and the win did not survive it.**
`gstack` main with its hooks **on by default** loads the skill in **32 of 60** in-sample tasks, under gstack's own bar
of **39**, so the routing block stays (`gstack-evals` **#385**, merged `2026-11-19T23:02:18Z`). On 60 held-out tasks the
hook loads **39**, the block **45**, the block minus its escape clause **47**, and no-gstack **0** - and the passes are
**46, 43, 45, 46**. **No arm passed more often than doing nothing.** The route works; the outcome column is flat, and
the lab says in the same post that the run is not powered for passes.

**The day's second fact is a correction that indicts a metric, not a claim.** `gstack-evals` **#387** (open, updated
`2026-11-20T15:59Z`) corrects the skill-pack head-to-head: the "smallest change" sentence was appended to the **task
text**, not put in `CLAUDE.md`, and with it Opus 5.5 changed a **test file in 28 of 100 sessions against 79** for gstack
alone. The "about half the lines" reading was mostly **tests not written**. The preregistered non-test delta survives
(0.44 [0.366, 0.530]); what does not survive is anyone reading it as "less code for the same work" - hidden tests passed
at about the same rate, **61 against 58**.

**And the day's local fact: the turn-level gate we have written eleven times is "not expressible" is documented in our
own runtime, and was in the binary we ran yesterday.** `omp` moved **18.19.0 -> 19.0.1** today (`omp.exe` mtime
`2026-11-20 02:10` local). `omp://extensions.md`, read today, gives `session_stop`: *"main-session stop hook, awaited
before settle ... Explicit `{ decision: "block", reason }` refusals take precedence over advisory requests, do not
consume that allowance, and remain blocking until the hook allows completion or the operator interrupts."*
`omp://hooks.md` - the page `08`, `09`, `11`, `14`, `15`, `16` and `19` quoted for "`turn_end` has no return shape" -
opens by calling itself the **legacy** subsystem and says *"Prefer Extensions for new runtime integrations."* The
18.19.0 binary still on disk contains the string `session_stop continuation cap reached`, so the capability predates
today's upgrade and our verdict was a **doc-selection error, not a runtime limit**. See §7 - it is the item this scan
would act on first.

## 1. `gstack-evals` #385: the default hook reaches 32 of 60, the bar is 39, and no arm's passes beat no-gstack

Results post `wiki/board/2026-11-19-capy-b1d-hook-default-results/README.md` (`2026-11-19`, `status: done`), merged
through `#385` at `2026-11-19T23:02:18Z` from run code `709dae5`. Rig unchanged from B1/B1b/B1c: Claude Code
**2.1.312**, `claude-agent-sdk 0.2.174`, Claude Code's own system prompt, bundled skills off, 100-turn limit, Opus 5.5
only, **60 in-sample and 240 held-out sessions, all graded**.

| arm (60 in-sample tasks, B1's prompts) | loaded (primary) | at first call | `/verify` loaded | followed | passes (descriptive) |
|---|---|---|---|---|---|
| gstack main `5afef04` (1.101.0.0), hooks on | **32/60 53.3% [40.9, 65.4]** | 31 | 4 | 17/60 | 39 |

| arm (60 sealed held-out tasks) | loaded | followed | passes |
|---|---|---|---|
| gstack main | **39/60 [52.4, 75.8]** | 15 | **46** |
| project `CLAUDE.md` block (B1c) | **45/60 [62.8, 84.2]** | 18 | **43** |
| the block without its escape clause | **47/60 [66.4, 86.9]** | 23 | **45** |
| no gstack | 0/60 | 0 | **46** |

- **The decision table fires on the in-sample count and nothing else.** 39 or more -> cut the block and rely on the
  hook; **38 or fewer -> the block stays and the result goes to gstack's owner**. This result is 32, seven short, and
  the held-out stops "apply only when the in-sample count clears 39" - so no held-out reading can reverse it. That is a
  preregistration behaving as written, and it also means the held-out set is descriptive here.
- **The hook's failure mode is naming, not loading.** When the hook's line named prove-it **alone**, Opus loaded it in
  **29 of 33** in-sample and **35 of 39** held-out. On the 20 (in-sample) and 11 (held-out) prompts it named nothing,
  it loaded **0**. When it named prove-it **second, after `/verify`**, the model took `/verify` on **4 of 7** and
  **5 of 7**. The hook printed a line naming some skill before the first output in 42 of 60 and 49 of 60 sessions.
- **Every load but one came at the first tool call**, which is the same shape `#374` reported yesterday and the reason a
  later nudge cannot rescue a missed route.
- **What the block buys is coverage, not adherence**: 45 and 47 of 60 loads against the hook's 39, and `-10.0
  [-21.3, +1.5]` for hook minus block, inside a frozen band titled *"matches"*. The block's misses are all "never
  named"; the hook also loses 5 to `/verify` on the held-out set.
- **Cost, disclosed**: $114.91 against $325 of caps, per arm from $0.263 to $0.421 a session; the block arms are
  *cheaper* than the hook arm ($19.88 and $19.30 against $21.92) because the hook arm spends more turns.
- **What the lab says about its own number**: *"no pass gain from loading the skill ... Passes are descriptive here and
  the run isn't powered for them, so it can't rule a gain in or out. You should measure passes in their own powered run
  before claiming prove-it raises them."*

**Does it apply here?** Yes, and it is the sharpest thing we have measured against our own "name the skill" plan
(`19` §10 items 1-2). Our briefs name no skill at all (`0 of 114`), so we are 0 of 60 on the "never named" row - but
this result says the ceiling of the fix is *coverage*, and that coverage has not been shown to move an outcome.
Files it would change: `C:/Users/kevin/.omp/agent/AGENTS.md` (the brief-writing rule), and the still-absent
`docs/EVAL-CELL.md`, which must carry an outcome column separate from an exposure column.
**Instrument**: our session-store census (`19` §3) already counts skill-touching calls per session; joining it to a
pass/fail per task is a read of `iimage/docs/PLAN.json` (110 tasks, 110 `done`) and costs one script, no model spend.
**Cost**: free for the join; a powered pass comparison costs a paid run we do not have a budget line for.

## 2. `gstack-evals` #387: the "smaller change" was mostly tests that were never written

Correction post `wiki/board/2026-11-20-geva-565-skill-pack-h2h-correction/`, open at `2026-11-20T15:59:01Z`, requested
by the lab's own Captain as an R80 correction to `#352` after an independent claim check.

- **Placement was described wrongly and is now stated**: `lanes/outcome-skills/h2h/sessions/turns.ts` **line 36** builds
  the arm's only scripted turn as the task text, a blank line, then the sentence - which is what the preregistration
  said ("after T"). The page's setup row said "in `CLAUDE.md`" and its how-it-works said "in the agent's own
  instructions, every turn". Neither was tested.
- **The effect, exploratory and dated**: **test files changed in 28 of 100 sessions** with the sentence against **79**
  for gstack and **79** for no pack. On the 53 units both fixed, **41 against 9**. Hidden tests passed at about the
  same rate, **61 against 58**.
- **The preregistered number is unchanged and means less than it looked**: non-test lines, geometric mean of paired
  ratios, **0.440 [0.366, 0.530]**; total non-test lines give **0.50**; a post hoc check that sets aside test data
  outside the scorer's conventions gives **0.49** and **0.58**. The correction's own wording: *"'About half', not 'less
  than half'."*
- **Two more of the six packs did almost nothing**: pstack made **no skill calls in 160 sessions**, Superpowers loaded a
  skill in **2 of 160**, and **no arm used a subagent**. Five of six packs cost more per verified fix than no pack on
  ordinary units; **all six** on security fixes.
- **It is filed as a correction, not a retraction**: *"No count, interval or verdict changes."* The verdicts stand; the
  sentence that made them readable does not.

**Does it apply here?** Yes - to every metric of ours that counts lines. `scripts/doc-counts.ps1` (iimage, moved
`83bc7df`, 2026-11-14) checks the numbers the documents *state*, which is a different and better job; but any future
"the change got smaller" reading needs the test-file column or it will reward an agent for not writing tests.
**Instrument**: none exists yet; the cheapest is a per-task diff summary in the driver's log (`git diff --numstat`
split by `test`/`spec` path), which the driver already has the tree for.
**Cost**: ~20 lines in `run-plan.ps1`, one verification run; no model spend to prove the split is computed, and a paid
run to prove it discriminates.

## 3. `gstack` #4539 and #4564: the matcher was the defect, and it was fixed against the same 60 prompts

`#4539` (merged `2026-11-19T22:04:14Z`, GST-3237) changes only the routing matcher. Its evidence is the B1d fixture:
`test/fixtures/skill-route-b1-in-sample.json` holds the 60 prompts byte for byte, each prompt's sha256 matching the
B1d preregistration, with a bug/feature label written **before** the bug-report check.

| measured on B1's 60 in-sample prompts | before (`ab6a38b`) | after |
|---|---|---|
| names prove-it | 40 of 60 (33 alone, 7 second) | **51 of 60, all alone** |
| names prove-it on a bug report | 36 of 46 (29 alone) | **46 of 46, all alone** |
| `/verify` first | 9 (7 on bug reports) | **2** (both feature requests) |
| feature requests naming prove-it | 4 of 14 | 5 of 14 |
| the 60 plain non-bug prompts naming anything | **0** | **0** |

- **The precision control is the row that matters**: a 60-prompt non-bug fixture still names nothing, so the wider
  matcher did not become a chatterbox.
- **The claim is that the fix is the difference between using a skill and not using it**: *"in B1d, Opus 5.5 loaded
  prove-it in 29 of 33 sessions when the hook named it alone and 0 of 20 when it didn't"*. Note what this omits - the
  same post says nothing about passes, because there were none to report (§1).
- **Its own rule for a wrong route**: *"The hook only adds a hint line, so a misroute costs a wrong suggestion, never a
  failed command."*
- **`#4564` (open, `2026-11-20T16:07:35Z`)** is the next precision hole: *"Stop the prompt-routing hook from routing on
  words inside backticks"* - a prompt that quotes `verify` is not asking for `/verify`.
- **`#4506`** (read in `19` §3) is the other half: the hook routes skills a user *installed* via a `triggers:` field,
  **0 -> 40 of 60**.

**Does it apply here?** The `triggers:` mechanism is the only measured route that works, and **none of our 60 vendored
`SKILL.md` files carries a `triggers:` field** (measured today, §10). The Agent Skills spec does not define one either
(`agentskills.io`, `lastModified 2026-08-04`, read in seven scans), so the working route is expressible in gstack's
plugin model and not in our vendored format. Files: the three vendor trees (read-only for us) and, on our side, an omp
`before_agent_start` extension that adds the line (§7's event).
**Instrument**: the skill-entry census, plus a one-prompt A/B in the driver (`--brief` with a line against without).
**Cost**: an extension is ~40 lines of TS; the A/B is one driver run, no model spend if the prompt is scripted, but a
real reading needs paid sessions we do not have.

## 4. `gstack-evals` #382: the eval-loop practices became a CI check, and the check's own bypasses are published

Merged `2026-11-20T02:53:55Z`. `scripts/wiki.ts` now refuses a **new** eval plan, quick look or results page in `wiki/`
unless it shows the practices the team agreed on, and the message points at the README section that shows the format.

- **A preregistration** (id ending `-prereg`, or a title starting "Preregistration") needs: a **Decision** section with
  at least two outcomes; a **Pilots** table with one row per arm whose pilot cap is at most **a tenth of that arm's
  budget**; a **Judge check** (`Judge: none`, or each judge with the models it scores, from another lab, **at least 40
  labelled outputs**, a **kappa floor of 0.6**, errors read per arm); an **Interim look** whose planned spend decides
  whether one half-way look with fixed stop bounds is required.
- **A quick look** needs only its question, decision and stop rule, with a paid cap and a length small enough to stay a
  quick look. **A results page** (any id ending `-results`) needs a `Call settled:` line with the ship-or-kill call, or
  `none`. Cost stays off the public page.
- **Fenced lines are not read**, so a fenced example never counts as the plan. Counts like `1,000` are read whole,
  dollar figures may end in `k` or `M`, and a figure with a unit glued on fails closed. A post already on the base
  branch is never checked.
- **Eight ways past it, disclosed in the same PR**: a spaced multiplier (`$1.2 k`) reads short so an oversized
  quick-look cap passes; a value with several dollar figures is read by its **first** one; the same-lab judge check
  compares only the first path segment, so a router prefix such as `openrouter/` hides the lab; id matching misses
  `-prereg-v2`; required sections hidden in an HTML comment still count; Windows line endings give misleading "no
  section" messages; practice 6 trusts the declared planned spend instead of checking it against the Pilots budgets;
  and the committed-wiki test reads the **working tree**, so an uncommitted post fails it locally.
- **Its validation is the shape we want**: the committed-wiki test *"proves every merged post still passes (script
  ran)"*, and three smoke probes - a complete preregistration passes, a bare Judge line fails, a results page titled
  "Quick look" is asked for its `Call settled` line.

**Does it apply here?** Directly, and it is the missing template: our `docs/EVAL-CELL.md` has been "absent" in eight
consecutive scans while this repo's `tools/protocol-check.ps1` is the only checker we own. Two things are liftable
without the eval: the **practice list** (as the cell's fixed headings) and the **bypass list** (as fixtures).
Files: `docs/EVAL-CELL.md` (new), `tools/fixtures/` (a `no-instruments/` and a `one-outcome-plan/` case),
`tools/protocol-check.ps1` (its three `Pass`-on-absence branches at `:27`, `:40`, `:96`).
**Instrument**: `tools/protocol-check.ps1` itself, with the fixture the README's rule 7 already requires and the repo
still lacks. **Cost**: an afternoon for three fixtures and the arm that fails on them; no model spend.

## 5. `gstack-evals` #383: an eval whose checker failed blind validation twice published no counted number

Merged `2026-11-19T21:01:46Z`. Post `wiki/research/2026-11-17-geva-549-day-one-usefulness-results/README.md`.

- **The browser checker that scored the app builds failed blind validation twice**: kappa **0.444**, then **0.419**
  after a one-paragraph repair written down with its date **before** any new check ran. So the page ships with **no
  counted build reading**.
- **Why the repair did not save it**: *"15 of its 16 disagreements said not done where the labeller saw the task
  done"* - the checker's errors are one-sided, which understates the arms it disagrees with.
- **The surviving descriptive read is a floor finding**: the plan judge agrees with blind gold labels at kappa
  **0.835**, its stock-plan control covers **0 of 45** primary checks, and it finds that **plain Opus plans already
  cover 92% of the hidden first-day tasks, and no review step adds more than 2.2 points**.
- **The arms that did more covered less**: the two strengthened `/autoplan` variants covered **9.6 and 12.2 points
  less** of all tasks than the plain plan, with plans **7 to 9 times as long** - and the post says part of that gap
  may be the judge getting stricter on longer plans.
- **A second judge's numbers are printed as not counted**: category 1 fails the volume control at **0.842 on 19 pairs
  against a 0.90 bar**.

**Does it apply here?** It is the answer to "what does a lab do when its instrument fails" - publish the failure, the
repair's date, and the descriptive read with its ceiling. Our spec checker and protocol gate have never had a blind
validation at all (`19` §10 records 2 baseline entries and no fixture). Files: `docs/EVAL-CELL.md` (the "instrument
failed" column), `tools/protocol-check.ps1`.
**Instrument**: a hand-labelled sample of our own gate's verdicts (does the gate say what a reader says?) - 20 cases
would be enough to compute a kappa; we have the material in `notes/` and `tools/spec-baseline.txt`.
**Cost**: 1-2 hours of hand labelling, no model spend.

## 6. Gates and records that misplace their own failure: `gaia` #8554, `inspect_ai` #6652, `#6613`/`#6670`/`#6677`

- **`amd/gaia` #8554** (merged `2026-11-19T23:00:39Z`), three failure classes in the end-of-turn self-check, all from
  live runs: *"a malformed file could crash the check and end the run; a file saved into a mistyped copy of the working
  folder was reported as a success; and a model that fixed its file during the check and then closed with `RESULT:
  PASS` had its pre-fix answer sent to the user."* After: the check is **advisory and can never end the turn**, parser
  errors of any class are logged with their type and the answer goes out without the check, the misplaced file is
  raised in the answer, and *"when tools ran after the check went out, the model's reply is the answer whatever
  `RESULT:` line it ends with"*. 583 tests; the stale-answer test *"fails on main and passes here"*. A gate that can
  fail closed on its own parse error is a gate that kills the run it was meant to protect - and this is the exact
  failure mode a `session_stop` refusal has to avoid (§7).
- **`inspect_ai` #6652** (merged `2026-11-20T14:31:00Z`) makes a crashed `.eval` log finalizable in one pass:
  `allow_no_buffer=True`, `status="cancelled"` vs `"error"`, `completed_at`, a provenance `log_update`, and
  `untrusted_metrics="warn"`. Every refusal happens **before the first edit**; a log whose `header.json` still says
  `"started"` is now recoverable and keeps its `log_updates` and `invalidated`; a log owned by a live local process is
  refused. This is the "a killed run's evidence is still evidence" half we lack: our driver's timeout path writes a
  `TIMEOUT:` line and a `failed` row, and nothing turns that into a final record (§10).
- **`inspect_ai` #6613, #6670, #6677**: text that merely **begins** with `attachment://` or `tc://` was being treated
  as an attachment in the log, the live viewer, checkpoint resume and recovery. Fixed to keep such text as written.
  This is the data-that-looks-like-a-pointer class, and we have the same pointer vocabulary (`artifact://`,
  `local://`, `skill://`) in briefs and reports.
- **`inspect_ai` #6641** (breaking, merged `2026-11-19T20:20:54Z`): a task added from inside a running task was added
  **N times per run model** (N creators x N tasks) and under `eval_set()` ran as `none/none`; a *pruned* placeholder
  *"ran as an empty task"* and now raises `RuntimeError`. `#6644`: *"a final retry that fails before it starts no
  longer leaves the task retry-pending"*.
- **`inspect_ai` #6634**: sandbox setup and samples use the **task directory's config files without changing the
  process directory or environment** - a substrate fix (cwd and env are the harness's, not the task's).

**Does it apply here?** `#8554` is the rule our `session_stop` adoption needs: a stop hook must never be able to end the
run on its own error, and must re-read the answer if tools ran after it. `#6641`'s empty-placeholder-executed-as-a-task
is the same class as `gstack` `#4348` (a test file that never ran, reported green, `14`). Files:
`C:/Users/kevin/iimage/scripts/run-plan.ps1` (its `failure` strings, `:1026`), `~/.omp/agent/AGENTS.md`.
**Instrument**: the driver's ledger already records `failure`; a query over `docs/PLAN.json` plus the 114 logs can say
which failures are a *record* problem against a *work* problem. **Cost**: a query, free.

## 7. Measured on our own surface: `omp` 19.0.1 documents a blocking stop gate, and 18.19.0 had it too

This is the item the scan would act on first, because it revises a conclusion eight reports repeat.

- **The version moved**: `omp --version` is **19.0.1** today; `~/.omp/agent/last-changelog-version` still reads
  **18.19.0**, and `omp.exe` has mtime **2026-11-20 02:10** local - the upgrade happened inside this window.
- **`omp://extensions.md` (read today) gives the event**: `session_stop` - *"main-session stop hook, awaited before
  settle. Advisory `{ continue: true, additionalContext }` requests are capped at 8 continuations. Explicit
  `{ decision: "block", reason }` refusals take precedence over advisory requests, do not consume that allowance, and
  remain blocking until the hook allows completion or the operator interrupts. A refusal without a reason receives a
  diagnostic continuation rather than permission to finish. This event never fires for task/subagent sessions and
  defers until agent-owned background jobs are fully idle."*
- **`omp://hooks.md` (the page we have quoted since `08`) is labelled legacy by itself**: *"The default CLI runtime
  initializes the extension runner path ... this file documents the legacy hook subsystem implementation itself"*, and
  *"Prefer Extensions for new runtime integrations."* Its event list still has no `session_stop`, and `turn_end` still
  carries no return shape - which is true, and which is now the wrong question.
- **The capability is not new, which is the part that stings**: `strings` over
  `omp.exe.1795169416336.37804.0.bak` (`--version` prints **18.19.0**, mtime 2026-11-12) finds
  **8** occurrences of `session_stop`, including **`session_stop continuation cap reached`** and a `session_stop: true`
  config row; the same search over today's binary finds **8** and the same strings. `cache_warming_decision`, with
  `warmCost` / `missCost` / `compactCost` / `spentCost` and a returned `{ action }`, is in both binaries too.
  So the turn gate existed on 2026-11-12 and through every scan that said it did not; the error was reading the legacy
  page. Caveat: a string in a binary proves the code path exists, not that it is reachable in every mode - the doc
  above is the part that says it is, and it says it for main sessions only.
- **Two more extension surfaces worth recording while the page is open**: `cache_warming_decision` gives the warmer's
  economics per decision (`warmCost`, `missCost`, `compactCost`, `spentCost`, `continuationProbability`) and takes a
  returned `{ action }` - the cache-cost vocabulary `gaia` #8195 (`14`) had to build by hand; and native hook discovery
  reads **only `hooks/pre/*` and `hooks/post/*`**, *"a factory placed directly in `hooks/` is not discovered"*.
- **Our tree has neither**: `~/.omp/agent/hooks` does not exist and there is no `.omp/hooks/` in this repo - we have
  zero hooks and zero extensions, so every entry route we have discussed is available and unused.

**Does it apply here?** Yes, and it changes a decision rather than adding a fact. Standing question 2 said the driver
is the only enforcement point because the turn level is missing; the honest state is that the turn level is
**available and unmeasured on our box**, and the best external evidence on it is negative: `gstack-evals` **#300**
(2,760 sessions) found the Stop hook blocked a stop in **22 of 600** sessions and moved adherence **+0.2 (-2.6..+2.9)**,
and **#356** found no harder tier and marked it a **CUT-CANDIDATE** while *"the rule stays as text"* (`16`). What that
leaves is one narrow, measurable use: **every session the hook never saw was a turn-limit stop** - the abnormal end -
and our driver's own logs put 54 of 61 timeouts into exactly that unanswerable bin (§10).
Files: `C:/Users/kevin/.omp/agent/AGENTS.md` (the session-discipline section), a new `docs/TURN-GATE.md` recording the
event, its cap, the negative external evidence and the one case left; `C:/Users/kevin/iimage/scripts/run-plan.ps1` only
if the gate is ever wired to the driver, which the evidence does not currently justify.
**Instrument**: the session-store census plus the timeout record; a gate that fires in a real run writes a line, and
the line is the measurement. **Cost**: an extension is ~40 lines of TS and one attended run; a reading of its effect
costs paid sessions on a frozen task set, which is `#300`'s $4,835-shaped question and out of scope here.

## 8. Smaller instruments, same day

- **`EveryInc/compound-engineering-plugin` #2086 -> #2088** (merged `2026-11-20T02:07Z`, `06:57Z`) is a checker whose
  normalisation deleted the thing it checked: *"`validate-doc-claims.py` strips `:line` before checking, so a stale
  number never flags. A citation to line 500 of a 2-line file passed with 0 flags."* The fix is two-part: cite code by
  **name** (file + function/class/config key), and **flag a line past the end of its file**. Validation is the useful
  part - three new cases, two failing before; and the eval that accompanied the second half *"did not tell the two
  apart"* (all six rewrites cited symbols by name because the first half's rule already steered them), which the PR
  reports as a null rather than a win.
- **`kunchenguid/no-mistakes` #1813** (open): every Test exception approval, explicit gate skip and `axi run --skip`
  must carry a **non-empty reason**, persisted on step records through retries and published in an additive
  `exceptions` list in the attestation. The evidence is that the code turned an empty reason into the literal
  `no operator reason supplied` - a silent fallback in the record, which is the announced-fallback rule from
  `AGENTS.md` seen from the other side. `#1810` (merged `2026-11-20T09:50Z`) reads GitHub Copilot PR reviews in the CI
  monitor; `#1807` (open) publishes in-flight steps as **unreported** rather than omitting them.
- **`gstack` #4533** (merged `2026-11-19T16:54:44Z`): the stall check read CPU from the command's **process group**
  only, so a test run whose workers start in their own session (pnpm 11's `pnpm exec` for Vitest) looked idle and was
  killed as stalled. Now CPU is summed over the process group **plus every descendant by parent links**, kills reach
  every tree member's group, and the thresholds are unchanged. Proof table: busy-and-silent 8 s worker - main
  `incomplete` in 3.4 s with the worker **still running afterwards**; branch `pass` in 8.4 s. Real hang - both
  `incomplete` in ~3.2 s, worker gone.
- **`gstack` #4536** a green CI run still counts when the repository's artifact storage is full; **#4534** the
  destructive-command check blocks four more ways past its own rules; **#4542** telemetry now records **why a skill run
  ended**, which host and model ran it, and how upgrades went; **#4538** gstack says what it is adding before it
  installs a background job or extension; **#4565** `/ship` stops instead of running the whole suite when CI's run
  cannot be reused; **#4556** review reads only the tagged lines of data files a gate flags by content.
- **`amd/gaia` #8603** measures tick-cost growth as a **ratio**, not a wall-clock budget, and a run of test fixes
  (`#8587`, `#8588`, `#8609`, `#8611`, `#8614`, `#8616`, `#8561`) replace wall-clock limits with scaling checks or fake
  clocks because *"stop the test failing on busy machines"*. `#8510` re-measures skill auto-load on a **held-out
  half** of 243 labelled requests (tuning half chooses defaults, held-out checks them), floors 0.35 suggestion / 0.40
  auto-load with a 0.03 lead, and **relaxes the calibration bar** to allow at most a fifth of no-skill requests to load,
  because *"questions about a skill's topic score as high as real requests"*. Auto-load stays **off by default**.
  `#8560` *"feat(full-access): run any command, refuse nothing"* is an approval-model change, title only, not read.

**Does it apply here / instrument / cost.** `#2086` is the mirror image of our checker: `tools/check-skills-spec.py`
measures the **parsed value** (`len(desc)` at `:99`, block scalars handled at `:23`-`:66`) and has no `:line`-style
normalisation - measured today, it does not have this defect. `#1813`'s required reason is one line of the driver's
`failure` string. `#4533` is the process-tree question our own timeout path never asks; `#8603` is the answer to our
`minutes` column being 27 of 110 tasks. Costs are minutes for the first two and a script for the last two.

## 9. People read: two, both moved, neither answering its row

- **Gergely Orosz**, *"The Pulse: Is Amazon's writing culture collapsing because of AI?"* (`newsletter.pragmaticengineer.com`,
  **2026-11-19T17:08:59Z**). **Paid after the first lines**; the free part carries three item headlines and no
  analysable claim. One of them is on our subject - *"Meta frantically reverses shutdown of popular AI coding
  harness Conductor"* - and is recorded here as a **headline with no readable body**, not as a finding. The row's
  question ("what are teams actually paying for, in harness terms?") is unchanged from the 2026-11-18 software-factory
  interview already read in `19` §9.
- **Simon Willison**, *"Token fraud is here and it's BAD (YouTube)"* (**2026-11-20T02:49:57Z**, link post). Claire Vo's
  ChatPRD free trials were farmed for resale and for commercial work run through her agent, sometimes to *"tunnel to my
  agent and use it to build Roblox and Fortnite maps"*; the free trials are being withdrawn. The one transferable
  detail for a harness is the **pelican-on-a-bicycle prompt used to fingerprint which model family is behind an
  endpoint** - a probe, not a test of behaviour. **No instrument for us**, and the row's question ("any new instrument
  that makes a failure visible?") is answered **no** today; the previous answer stands at `18` §9's external sandbox.

Neither read is strong enough to move a row's verdict, and both are recorded that way rather than padded.

## 10. Measured here this scan (not from any queue row)

- **`omp` is 19.0.1** (was 18.19.0 on 2026-11-19), binary mtime `2026-11-20 02:10`, `last-changelog-version` still
  `18.19.0`.
- **The turn gate exists in both binaries**: 8 `session_stop` strings in `omp.exe.1795169416336.37804.0.bak`
  (`omp/18.19.0`) and 8 in today's, including `session_stop continuation cap reached`; `cache_warming_decision` in
  both. `omp://hooks.md` is legacy by its own text; `omp://extensions.md` carries the gate.
- **Zero hooks, zero extensions installed**: no `~/.omp/agent/hooks`, no `.omp/hooks/` here, no `extensions/` dir.
- **0 of 60 vendored `SKILL.md` files carry a `triggers:` field** - the field `gstack` #4506 used to take skill loads
  from 0 to 40 of 60. Also 0 carry `allowed-tools`. The vendor tree is otherwise unchanged: **60** files, the same one
  duplicate `name:` (`test-driven-development`), pins `agent-skills 1401c8b8`, `anthropic-skills 683bc88e`,
  `superpowers 8ca22dba`.
- **The driver's timeout record, read from `iimage/logs`: 61 of 114 `plan-*.log` files carry a `TIMEOUT:` line, 61 lines
  in total, one each.** All are dated between 2026-11-05 and 2026-11-12; **none after 2026-11-12**. None of the 114
  logs carries a `session exited` line, so in this store every abnormal end is a timeout.
  - **54 of the 61 carry no commit count** - the older format, `TIMEOUT: <task>` or `TIMEOUT: <task> after N minutes`,
    all written before 2026-11-10 09:03. The format gained `, K commit(s) on the branch` on **2026-11-10 10:55**, and
    the comment in `run-plan.ps1:1011-1012` says why: *"On 2026-11-10 this path recorded a session that had already
    committed 0.119.0 as a bare 'timed out', so nobody could tell a finished task from an unfinished one without
    opening the branch."*
  - **The 7 numbered records all show work on the branch**: 5 with `1 commit(s)`, 2 with `2`. The driver commits loose
    files first and counts `$Main..HEAD`, so a non-zero count is a real commit - which means **none of the 7 recorded
    timeouts was an empty run**, and the metric still cannot separate "the seed commit" from "finished work" without
    reading the branch.
  - **The reading that matters**: the fix is real and forward-only. The 54 old lines are append-only evidence and
    cannot be backfilled, so on this store *the question "did the run die with work finished?" is unanswerable for
    88.5% of timeouts* - which is the `gstack` #4533 class (a supervisor that cannot tell a working run from an idle
    one) and the `inspect_ai` #6652 class (a crashed record that cannot be finalized), both measured on our side.
- **`tools/protocol-check.ps1` is still `4f7bed2`** (2026-11-09) with its three `Pass`-on-absence branches at `:27`,
  `:40`, `:96` and `protocol: all checks passed` at `:99`; `tools/spec-baseline.txt` still **2** entries;
  `tools/fixtures/` still holds **one** directory, `bad-skills/`, and **no `no-instruments/`** - the known-bad case
  README rule 7 requires is still missing. `docs/` holds five files and `docs/EVAL-CELL.md` is still absent.
- **`tools/check-skills-spec.py` has no `:line`-style normalisation hole** (the CE #2088 class): it measures the
  parsed `description` value and rejects an empty one, and its block-scalar handling is documented in its own header
  at `:23`.
- **`scripts/run-plan.ps1` is still `83bc7df`**: lock at `:227` under *"Directory creation is atomic on Windows"* at
  `:221`, `TIMEOUT:` at `:1020`, `"session exited $($process.ExitCode)"` at `:1026`, and the "five smalls died at
  exactly 15 minutes" comment at `:446-448`.

## 11. Ranked shortlist

1. **Record and decide on `session_stop`** - the only item that corrects a standing conclusion. `omp` 19.0.1 documents
   a blocking stop gate; 18.19.0's binary contains it; `omp://hooks.md` is legacy. Write `docs/TURN-GATE.md` with the
   event's contract, the 22-of-600/#356 negative evidence (`16`), and the one case still open: the abnormal end, which
   is 54 of our 61 timeouts, unanswerable by the record. Amend `~/.omp/agent/AGENTS.md`'s standing-question 2 line and
   `SOURCES.md`'s standing question. **Change**: docs only, no wiring; a gate is not justified by the evidence.
   **Cost**: free.
2. **An outcome column, and the bar reading from #385** - loading is not the goal; 32/60 against a bar of 39 with
   flat passes is what a claim looks like now. **Change**: `docs/EVAL-CELL.md` (new) with exposure and outcome as
   separate columns and a "not powered" field. **Cost**: free, one writing pass.
3. **Split test files out of any change-size metric** - #387: the "half" was mostly tests not written. **Change**:
   `docs/EVAL-CELL.md`'s metric row; a `git diff --numstat` split in `run-plan.ps1` if we ever want the number.
   **Cost**: 20 lines.
4. **Give `tools/protocol-check.ps1` the fixtures it lacks, from #382's bypass list** - a repo with no instruments, a
   plan with one outcome, a bare `Judge:` line. **Change**: `tools/fixtures/` + `tools/protocol-check.ps1` arms.
   **Cost**: an afternoon (rule 7 has been unmet for eleven days).
5. **Decide whether the entry route gets a name in our own format** - 0 of 60 skills carry `triggers:`; the measured
   route (#4506 0->40, #4539 40->51 on bug reports) is not expressible in the Agent Skills spec, only in a hook. The
   cheap half is an `AGENTS.md` line; the measured half is a `before_agent_start` extension. **Cost**: ~40 lines TS +
   one attended run.
6. **Make the timeout record answer its own question** - 54 of 61 lines cannot say whether work was on the branch, and
   the 7 that can all say "yes". Forward-only: a `work_kept` field in the ledger row, since the logs cannot be
   backfilled. **Change**: `run-plan.ps1`'s failure string + `docs/PLAN.json` schema. **Cost**: minutes; no way to fix
   the old records, which is the point.
7. **Hand-validate one of our own gates** (#383's shape) - 20 verdicts labelled by hand against what the checker said,
   so `protocol-check`'s "all checks passed" has a kappa rather than a claim. **Cost**: 1-2 hours, no model spend.

## 12. Checked and nothing moved

- **`agentskills.io` + `skills-ref`**: unchanged, `lastModified 2026-08-04T22:53:14.470Z`. Our three measured
  violations stand, two accepted in `tools/spec-baseline.txt`.
- **Zero commits in the window**: `addyosmani/agent-skills` (release 0.6.17 stands), `anthropics/skills` (pin
  `683bc88e`, 6 behind), `obra/superpowers`, `mattpocock/skills` (v1.3.2), `vercel-labs/skills` (v1.9.0),
  `agenthooksprotocol/agent-hooks-protocol` (`turn.finish.before` still observation-only), `dsifry/harnesseval`,
  `ai-evals-course/evals-skills`, `asmartbear/asb-skills`, `prime-radiant-inc/superpowers-evals`,
  `prime-radiant-inc/smevals`, `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`.
  Releases unchanged: CE v3.38.2, `no-mistakes` v1.111.0, `agent-skills` 0.6.16, `vercel-labs/skills` v1.9.0.
- **`cursor/plugins`: moved, catalogue and pstack only** - 8 commits, `#1292` runs `/statechart` on native Windows and
  reads TLC's `\r\n` line ends, `#1287`/`#1288` stop `ENDMSG` markers breaking on CRLF and on TLC 1.8.0's argument
  syntax. Plugin model unchanged; standing question 1 unchanged.
- **Peoples' sites checked, no movement**: `martinfowler.com` (newest is still "Data Contracts", 2026-11-18, read in
  `18`; Böckeler's outlet), `lucumr.pocoo.org` (newest 2026-11-09), `thorstenball.com`/`ampcode.com` (Amp for Windows,
  2026-11-17; Bye Bye Dial, 2026-11-12), `producttalk.org` (2026-11-18, read in `19`), `svpg.com` (2026-11-06),
  `tidyfirst.substack.com` (2026-11-12, paywalled), `itamargilad.com` (2026-10-01), `shreyasdoshi.substack.com`
  (2026-10-01), `reforge.com` (read in `12`), `latent.space` (newest are `[AINews]` roundups and a GTM interview;
  nothing on the harness row).
- **Not read, and recorded as not read**: `amd/gaia` #8560's body (`feat(full-access): run any command, refuse
  nothing` - title and date only), `gstack-evals` #382's `wiki/README.md` (the section it points readers at), and the
  four remaining `gstack` open PRs (#4540, #4547-adjacent items) whose bodies were not opened.
