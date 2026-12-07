# HARNESS-NEWS-2026-12-07 — one completion gate needed five false-block repairs in a day, while the same repo shipped the pre-spend self-test that would have caught them

**Scanned 2026-12-07**, window = `2026-12-06T16:15Z` -> `2026-12-07T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `mattpocock/skills`, `vercel-labs/skills`,
`kunchenguid/no-mistakes`, `cursor/plugins` and the eight quiet rows in §11; `curl` over
`raw.githubusercontent.com` (`docs/harness-anatomy/ideal-harness.md`), `agentskills.io/specification.md`,
`simonwillison.net/atom/everything/`, `www.producttalk.org/rss/` and one article, `martinfowler.com/feed.atom`,
`ampcode.com/news.rss`, `itamargilad.com/feed/`, `newsletter.pragmaticengineer.com/feed`, `lucumr.pocoo.org/feed.atom`;
`omp --version`; `cd` + `git rev-parse` / `git status -sb` on the three vendor trees; `gh api .../compare` against our
pins; `powershell -File tools/protocol-check.ps1` twice (this repo, and an empty `%TEMP%` dir, created and removed);
`python` importing `tools/check-skills-spec.py`'s own `front_matter` over the 61 vendored `SKILL.md`; read-only
`git log` / `grep` / `wc` / `python json` over `C:/Users/kevin/iimage`. Nothing outside this repository was modified.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in
104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted
on its own numbers), `27` (the shootout shipped), `28` (an eval stopped for supply), `29` (a refusal on HTTP 200 read
as an ordinary reply), `30` (a correct refusal with the wrong blast radius), `01` (an eval stopped because the
procedure "didn't run"), `02` (the routing hook went opt-in), `03` (the kept hook was dropped; notes beat memory by
41 points), `04` (a budget guard censored 104 of 150 runs), `05` (the control corpus, not the judge, withheld the
verdict), `06` (a deterministic grader on a matched plain arm turned INCONCLUSIVE into KEEP).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack/pull/5143 , https://github.com/garrytan/gstack/pull/5156 ,
https://github.com/garrytan/gstack/pull/5165 , https://github.com/garrytan/gstack/pull/5172 ,
https://github.com/garrytan/gstack/pull/5177 , https://github.com/garrytan/gstack/pull/5148 ,
https://github.com/garrytan/gstack/pull/5139 , https://github.com/garrytan/gstack/pull/5136 ,
https://github.com/garrytan/gstack/pull/5152 , https://github.com/garrytan/gstack/pull/5158 ,
https://github.com/garrytan/gstack/pull/5146 , https://github.com/garrytan/gstack/pull/5145 ,
https://github.com/garrytan/g-harness-evals/pull/40 , https://github.com/garrytan/g-harness-evals/pull/41 ,
https://github.com/garrytan/g-harness-evals/pull/43 , https://github.com/garrytan/g-harness-evals/pull/45 ,
https://raw.githubusercontent.com/garrytan/g-harness-evals/main/docs/harness-anatomy/ideal-harness.md ,
https://github.com/garrytan/gstack-evals/pull/544 , https://github.com/garrytan/gstack-evals/pull/546 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6983 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/6951 ,
https://github.com/amd/gaia/pull/9807 , https://github.com/mattpocock/skills/pull/1567 ,
https://github.com/mattpocock/skills/pull/1568 , https://github.com/vercel-labs/skills/pull/2980 ,
https://simonwillison.net/2026/Dec/7/llm-ui-smells/ ,
https://www.producttalk.org/chs-14-15-start-small-and-iterate/ .

**The day in one sentence: gstack repaired its `/review` Stop hook **five times in one window** for failures where the
work was finished and the checker could not see it — missing shell echoes, a guarded probe branch, a follow-up reply,
scratch-folder writes, a placeholder passed as the diff base — and the same repository, the same day, put the
missing instrument next to the checker: `gstack-eval-plan selftest` runs the grader on a **known-gold** and a
**known-broken** fixture before any money is spent, and `g-harness-evals` shipped the same idea as 12 keyless checks
(**2** clean baselines, **10** planted mutations).**

- `gstack` **#5143** (`2026-12-06T21:47:29Z`), **#5156** (`2026-12-07T03:54:16Z`), **#5165** (`08:17:36Z`),
  **#5172** (`12:08:55Z`), **#5177** (`15:55:12Z`) — all five repair the **same** gate, the `/review` Stop hook, and
  every one is a false block on work that was correct: a `gstack-review-precision select` that ran without the extra
  shell echo the checker looked for; a guarded `gstack-codex-probe` branch that printed `CODEX_MODE:` instead of
  running; a review that ended with a `/learn` reply **after** writing a clean completion record; a review log that
  reported only informational or critical counts; a scratch-folder write; and an inline fast path that passed a
  **literal placeholder** to `gstack-gate-diff` on a master-only repository.
- `gstack` **#5148** (`2026-12-07T01:38:35Z`) — `gstack-eval-plan selftest` runs a grader on isolated temp copies of a
  known-**gold** (`--pass`) and a known-**broken** (`--broken`) fixture with stripped credentials, an isolated `HOME`
  and process-group timeout cleanup: exit **0** when gold passes and broken fails, **1** on a false pass or a stale
  score file, **3** on crash, timeout, missing path or truncated JSON. Beside it, `aa-noise` (interleaved
  microbenchmark mode kept separate from repeated same-arm session mode, tested against a **pre-declared minimum
  detectable difference**, `--calibrate` running a deterministic 1,000-trial Monte Carlo) and
  `verify-grader --materialize` (each grader file read once, SHA-256 of the exact bytes, read-only `0444`/`0555`
  snapshot, zero symlinks). Enforced on **$500+** plans from **2026-12-09**, earlier frozen plans warning-only.
- `g-harness-evals` **#41** (`2026-12-07T00:26:04Z`) — the same three checks as standalone keyless scripts:
  `selftest.ts` = **2 clean baselines + 10 planted mutations** (`eval-selftest: PASS (2/2 clean baselines passed,
  10/10 planted mutations caught)`), `aa-preflight.ts` measuring baseline false-positive rate, cluster dispersion and
  MDD from pilot `trials.jsonl`, and `grader-lock.ts` hashing grader files plus the executable bit.
- `gstack` **#5152** (`2026-12-07T00:49:18Z`) — `gstack-prose-bill` now flags **W102 PROSE_ONLY_INVARIANT**:
  mechanical rules written only in agent markdown with **no hook, guard, gitignore, CI workflow or test behind them**,
  pointing generated `SKILL.md` hits back at their `.tmpl` source line. Dogfooding its own repository found **27**,
  including `CLAUDE.md:291` *"never `git add .` or `git add -A`"*, `CLAUDE.md:469` *"never pass keys in argv"* and
  `CLAUDE.md:508` *"Never `pkill` running eval processes"*. Advisory by default; `--gate` makes it fail CI.
- `gstack` **#5158** (`2026-12-07T05:45:35Z`) — removes **292** tests / **1,168** LOC across 11 files that asserted
  **exact English substrings** in skill documentation or static config defaults, after *"Editing a sentence in a skill
  document routinely broke unit tests"*; the free CI suite goes **41,329 -> 41,044** tests and **76.85 -> 71.70**
  runner-minutes, with every behavioural and contract test kept.
- `mattpocock/skills` **#1568** (`2026-12-07T11:11:55Z`) — a dependency-cruiser config with no `tsPreCompilationDeps`
  never sees `import type`, so a type-only deep import passes every boundary rule, and on TypeScript 7.0.2 (outside
  dependency-cruiser 18.9's range) the cruise prints *"no dependency violations found (0 modules, 0 dependencies
  cruised)"* — a clean verdict over **zero** modules, the third source this week whose "ok" means "nothing parsed".

Commit counts in the window (`since=2026-12-06T16:15:00Z`): `garrytan/gstack` 38, `amd/gaia` 29, `inspect_ai` 18,
`vercel-labs/skills` 7, `g-harness-evals` 6, `gstack-evals` 4, `mattpocock/skills` 4, `no-mistakes` 1,
`cursor/plugins` 1; **zero** in `EveryInc/compound-engineering-plugin`, `addyosmani/agent-skills`,
`anthropics/skills`, `obra/superpowers`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`,
`asmartbear/asb-skills`, `ai-evals-course/evals-skills`.

## 1. Five false blocks on one gate in one day, one day after the lab dropped a different hook on outcome numbers

Read the five titles in order and they are a single defect described six ways: *"Fix review Stop-hook false blocks"*,
*"Stop the /review stop check from blocking reviews that already finished and logged"*, *"Stop the /review stop check
from flagging scratch-folder writes"*, *"Stop /review's end-of-session check from blocking finished reviews over
harmless commands"*, *"Fix /review finish proof for issue counts and master-branch base detection"*.

- **What the gate was reading, and what it should have read.** `#5143` names three separate mechanisms:
  `gstack-review-precision select --diff-base <rev>` printed JSON that carried the verified `prodDiffLines` and
  `totalDiffLines`, but the contract checker only looked for **shell diff markers**, so a correct small-diff review
  was blocked for a missing echo; it now falls back to the JSON while keeping manual `--diff-lines`/`--paths` as
  stricter vetoes. A genuine conditional `gstack-codex-probe` branch (`if ! "$P" check-auth`, `$?`, `case` bindings,
  `GSTACK_NO_VOICE` of `1`/`true`) is now recognised, while bare, defaulted, inverted, heredoc-injected and stale-`$?`
  echoes stay rejected. A `gstack-review-log` completion record written unconditionally and without error is accepted
  when no `Pre-Landing Review` heading was emitted, **provided** no repository mutation happened between start and
  finish.
- **`#5177` is the plainest one.** The inline fast path passed a literal placeholder instead of the resolved base
  commit, so every inline review on a `master` default branch failed; and a finish log that recorded only
  informational or critical counts was rejected because in-pass fixes looked like post-review edits.
- **The cost of the family is the review itself.** `#5158` is the other half of the same lesson: 292 tests existed to
  pin sentences, and they *"fail whenever a contributor clarifies instructions, without catching real bugs"*.
- **The contrast inside one repository.** `03` recorded gstack-evals **#519** (2026-12-03) dropping the
  `bug-discipline-hook` on outcome numbers (**64.2%** with it against **68.3%** without) — enforcement that changed
  behaviour and lowered the result. Today the *same* repository spends five PRs unblocking a gate that could not
  recognise correct work. [INFERENCE] The pattern across both days is that a gate's failure mode is not "wrong rule"
  but "unreadable evidence": a rule that fires on correct work is retired, and a checker that cannot parse the
  transcript is repaired, and neither is measured as a rule.

**Does it apply here?** Yes, and it is our oldest open defect stated from the other side. Our gate **cannot fail**
(`15`, twenty-second day) and their gate **could not pass**; ours prints `all checks passed` over a repository with no
instruments, theirs printed a block over a finished review. Both end with nobody reading the gate. **Files**:
`tools/protocol-check.ps1`. **Instrument**: the gate itself — `-Repo <empty %TEMP% dir>` must stop exiting **0**, and a
known-good tree must produce `errors=[]` with exit **0**. **Cost**: ~1 h for both arms; `#5148`'s exit-code triple
(0 pass / 1 false pass / 3 could-not-run) is the vocabulary to copy.

## 2. The pre-spend self-test shipped twice in the same window, with a date instead of a promise

| | `gstack` #5148 | `g-harness-evals` #41 |
|---|---|---|
| gold fixture | `--pass` known-gold copy | **2** clean baselines |
| broken fixture | `--broken` known-broken copy | **10** planted mutations |
| isolation | stripped credentials, isolated `HOME`, process-group timeout | isolated env vars, strict timeout, process-group cleanup |
| exit codes | **0** ok / **1** false pass or stale score / **3** crash, timeout, missing path, truncated JSON | pass/fail per check, `PASS (2/2 … 10/10 …)` |
| noise | `aa-noise` microbenchmark mode + sessions mode against a pre-declared MDD, 1,000-trial Monte Carlo | `aa-preflight` false-positive rate, cluster dispersion, MDD from pilot logs |
| freeze | `verify-grader --materialize` SHA-256, `0444`/`0555`, zero symlinks | `grader-lock` SHA-256 + executable bit, symlink boundaries |
| enforcement | **$500+** plans from **2026-12-09**, earlier plans warning-only | opt-in scripts, run before a wave |

- **The date is the part we have never had.** `#5148` does not announce a policy; it writes a **cutoff** into code:
  plans frozen before 2026-12-09 stay warning-only, and from that day a missing `selftest:`/`aa-noise:` receipt on a
  $500+ plan is a failure. That is `03`'s carried item — an allowlist that expires on a date rather than a note —
  shipped as a constant.
- **And the noise floor is the number our gate has never computed.** Both labs price the same thing: how much movement
  would this instrument show on two identical arms. Ours has one instrument, one fixture, and no idea what its own
  jitter is.
- **`#5139` is the same family applied to transcripts.** `gstack-ablation-audit` has three subcommands, offline and
  zero-dependency: `audit-transcripts` parses Claude Code and Codex JSONL and checks **every read path** against
  declared workspace and allowlist roots, flagging out-of-scope opens; `blind-pack` builds anonymised A/B packets with
  deterministic keyed ordering and private reveal keys; `check-bounds` validates pass rates against floor, ceiling and
  a minimum detectable delta. That is our `18`/`19` census (which files a session opened) as a shipped tool.

**Does it apply here?** Yes — this is yesterday's shortlist item 2, third-party-implemented, and it answers our
carried item about allowlist expiry. **Files**: `tools/protocol-check.ps1` (gold arm + "could not run" as its own
status), `tools/spec-baseline.txt` (an expiry date per entry). **Instrument**: `tools/fixtures/` gains a known-good
tree beside `bad-skills/`; the gate gains exit **3** for "the checker produced no parsable result" — which it already
has in spirit at `:47` but folds into a plain `Fail`. **Cost**: ~1 h; the MDD half needs pilot data we do not have and
stays unbuilt.

## 3. W102: 27 mechanical rules in one repository's own agent prose have no code behind them

`gstack` **#5152** (`2026-12-07T00:49:18Z`) is the first instrument in this queue that **counts** the thing we have
asserted by hand for three weeks. It scans agent instruction files (`.tmpl` sources, `CLAUDE.md`, `AGENTS.md`, skill
files) for four kinds of mechanical invariant — command bans, flag or environment rules, file-path restrictions,
format requirements — and then checks whether the repository backs each one in a hook, shell guard, `.gitignore`, CI
workflow or test file.

- Its own output is the finding: **27** unbacked rules, each with the exact line and a fix instruction, including the
  three worth quoting: *"never `git add .` or `git add -A`"* (`CLAUDE.md:291`), *"never pass keys in argv"`
  (`CLAUDE.md:469`), *"Never `pkill` running eval processes"* (`CLAUDE.md:508`), and a repeated `SKILL.md` line
  *"Aside deletes the session directory when a script ends, so never save there and `cp`"* in three separate skills.
- The why is one sentence, and it is ours: *"Every mechanical rule sitting only in agent prose costs prompt tokens on
  every turn and still fails when an agent misses a line."*
- It is **advisory by default** (`--gate` opts into a failing exit, `--no-invariants` skips the pass) and its output
  is issue-shaped (`--issue-drafts`), so it converts a prose rule into a queued change rather than a red build.
- `#5136` (`2026-12-06T20:49:55Z`) supplies the costing half: four tiers (`always-on`, `scoped`, `on-demand`,
  optional `reference-doc`), 10- and 25-turn re-read projections, static bloat checks (`DUPLICATE_HOST_PROSE`,
  `DUPLICATE_BLOCK`, `TREE_DUMP`, `STALE_REPO_PATH`, `RESTATED_SCRIPTS`, `SYMLINK_ESCAPE`) and a fail-closed
  `--budget`/`--budget-bytes` CI ratchet with an offline `--diff <base-ref>`.

**Does it apply here?** Directly, and this is the strongest single item of the day for us. `C:/Users/kevin/.omp/agent/AGENTS.md`
is **478 lines / 33,237 bytes** with, measured repeatedly since `18`, **no executable check of any rule it states** —
and it contains exactly the shapes W102 counts: *"NEVER `grep`/`glob` for `AGENTS.md`"*, *"MUST use `edit`; NEVER
sed/perl/python"*, *"Never `git add -A`"*, *"never kill unrelated apps"*. We have `tools/check-claims.py` and
`tools/check-docs.py` but nothing that reads the instruction file. **Files**: a new `tools/prose-bill.py` (~80 lines:
parse the markdown for imperative lines, grep `tools/`, `.git/hooks`, CI for a matching guard, print the unbacked
list), or `tools/check-claims.py` extended. **Instrument**: it is the instrument; the check is that it finds the rule
we already know is unbacked (`Never git add -A` — `README.md` rule 4 is prose, and the three commits below it show a
human following it, not a hook). **Cost**: ~1 h to write, ~10 min to run, and it produces ~a dozen rows.

## 4. The blueprint's truncation table lands on our own instruction file

`g-harness-evals` **#43** (`2026-12-07T04:42:15Z`) synthesises seven harnesses' wire captures into
`docs/harness-anatomy/ideal-harness.md`, with a deterministic teardown generator (`build-teardown.ts --check`,
*"teardowns: ok (55 sources verified)"`) over committed captures at `$0` paid spend. It is a summary page and most of
its numbers are already in this queue; three are not, and they are the load-bearing ones for us:

- **Silent truncation has per-host thresholds, and each was measured.** Codex truncates `AGENTS.md` past **32 KB**
  (*"adherence drops from 100.0% to 49.4% at 160 KB; repaired +51.0 pts by hook or +50.2 pts by raising
  `project_doc_max_bytes`"*), OpenClaw cuts the middle past **20,000 characters** (**97.2% -> 64.7%**) and silently
  refuses skills over **64 KB** while appearing to read them, and Hermes truncates skill descriptions at **57
  characters**.
- **A per-turn router that cannot abstain.** `skill-resolver-2026-11` raised acceptable skill opens from **39.0%** to
  **51.5%** (**+12.5 [+9.8, +15.3]**, n=1,639 pairs) — and *"also fired on **483 of 483 (100%)** turns needing no
  skill"*. That is the over-fire census `22` proposed, measured by someone else on a different pack.
- **Explicit invocation is not compliance.** Told to run `/investigate`, `/qa`, `/review` or `/ship` through slash
  wrappers, Opus loaded the skill body in **100%** of sessions and followed the steps in **0 of 46**.

**Does it apply here?** Yes, and it is cheap to test the part that matters. Ours: `AGENTS.md` at **33,237 bytes** is
**1,086 B past Codex's 32 KB line** and **13,237 B past OpenClaw's 20,000-character one**, and `omp`'s own limit has
never been measured — the file is loaded because our prompt builder prints it, and nothing has checked what arrives.
**Files**: none to change to test it; a short row in `docs/STATE-*.md` or a note. **Instrument**: append one unique
sentence to the end of `AGENTS.md`, ask a fresh session to quote it back, and repeat after cutting 10 KB — the same
"does the section's first line arrive" probe `28` used for standing rules. **Cost**: ~20 min, no paid session if the
probe is a `--goal` run quoting a line.

## 5. Resume, budget and the caught-limit all moved: three absent-thing shapes in one window

- `g-harness-evals` **#40** (`2026-12-06T21:34:45Z`) — a run stopped at its cap can now be resumed after the ledger
  cap is raised: `--resume --lease-usd <higher>` **grows the open lease** (one transaction, recorded in
  `lease_extensions`), upward only and within the remaining cap, while every other change — shrink, over-cap raise,
  closed lease, pre-upgrade migrated ledger, non-resume mismatch — still fails closed. 20 tests. This is `02`'s
  idempotency-key question answered the boring way: the lease is the key, and growth is an explicit, logged operation.
- `inspect_ai` **#6951** (`2026-12-07T13:26:51Z`) — *"A limit error that agent code caught was lost"*: if a solver
  caught a token, cost or turn limit and returned, the sample was **not recorded as limited** and `run()` returned no
  error; if no further call followed, nothing recorded the limit at all. Now `apply_limits()` re-checks its own limits
  on normal exit, and a sample whose solvers caught an exceeded limit is recorded as limited with a
  `SampleLimitEvent` per limit — but *"A sample that used exactly its budget … is not."*
- `inspect_ai` **#6983** (`2026-12-07T13:27:46Z`, breaking) — `inspect eval-retry` rebuilt the solver from the spec a
  log recorded, and a `file.py@name` that was not a `@solver` or `@agent` fell through to the bridged-agent branch,
  which *"imported the file and called any module-level function `name` in it with the log's recorded arguments. A log
  could pick any function in any Python file on disk and its arguments."* Now only registered factories resolve, and
  `PrerequisiteError` fires before any function is called — while the design doc states plainly what remains true:
  *"a recorded task or solver path can name any file on the machine, including installed packages, and importing it
  runs its top-level code, which is why retry and score trust the log."*
- `inspect_ai` **#6929** (`2026-12-07T10:51:52Z`) — `self_check` now **fails** a sandbox provider whose `exec` leaves
  stdin open when no input is given, i.e. the provider that looked healthy and would have hung the first real call.
- `amd/gaia` **#9807** (`2026-12-07T15:59:33Z`) — auto-fix runs were failing in **"about 1 in 4 over the last three
  days, up from 1 in 64 the week before"** because the success check still wanted an *open fix PR* after the agent
  stopped opening its own. The fix reads the outcome off what the worker left behind — a committed
  `autofix/issue-N` branch **plus** its PR title — with half a handover (branch without title, title without branch)
  still failing loudly and a stated decline overriding a leftover branch.
- `amd/gaia` **#10009** and **#9938**: a daemon start that loses the one-per-home race now **attaches to the winner**
  instead of erroring, and repo git hooks are blocked on unasked reads.

**Does it apply here?** All three shapes are ours. (a) Our driver's non-timeout path still returns
`"session exited N"` (`iimage/scripts/run-plan.ps1`), and **63 of 191** `plan-*.log` files carry a `TIMEOUT:` with no
record of limits or spend — `#6951` is exactly "the stop happened and the ledger does not say so". (b) `#6983` is the
security question a ledger-backed retry has to answer: what may a recorded row cause to run. (c) `#9807` is the
cheapest repair for our timeout census: infer the outcome from what the branch holds (commits, a green suite) rather
than from the process exit code. **Files**: `iimage/scripts/run-plan.ps1` (**other repo — rows, not edits**).
**Instrument**: `04` §2's four-field timeout census over the 191 logs (exit code, commits on the branch, suite result,
minutes) — `$0`, `grep` + `git log`. **Cost**: ~30 min for the census; the driver change is a row.

## 6. Eval defaults swapped models, and the judge rule came with them

- `gstack` **#5126** (`2026-12-06T17:24:57Z`) replaces `gpt-6.2-sol` with `gemini-4-neon` in eval defaults and docs;
  `gstack-evals` **#544** (`17:13:23Z`) does the same across active non-frozen docs, starter loop templates and the
  two Stage-0 harnesses, and adds the rule that matters: **`selectCrossFamilyJudges(subjects)`** excludes every
  subject family in a run, so *"Whenever `google/gemini-4-neon` is an arm under test, the judge must be non-Google"*.
  `policy/models.json` was restored byte-for-byte because editing its `source` text altered the raw-file digest and
  would have invalidated policy-hash locks and session cache keys — a vendor-neutral lesson about locks on files you
  also edit.
- `gstack-evals` **#546** (`2026-12-07T06:54:52Z`) freezes a **1-page** preregistration for a 30-brief design
  benchmark with unpooled per-model decision rules, and its review turned one gate from relative to absolute: *"A/A
  noise-floor gate from relative `--mdd-pct 26` to absolute `--mdd 0.26` on 0/1 binary brief scores"*. Merging the
  plan authorises **zero** paid spend; execution needs separate sign-off.
- `g-harness-evals` **#45** (`2026-12-07T05:15:57Z`) is the other direction — the cheapest useful instrument in the
  queue: `bun run quick-eval`, a **10-task** public sanity pack spanning coding, real-bug review, long-term memory and
  64K context, with a local metering proxy enforcing `--cap` **fail-closed**, per-task key isolation and cache-hit
  accounting, and `--dry-run`/`--mock` running free offline.

**Does it apply here?** Two parts. The judge rule is a hole we have, not a feature we lack: our instruments have no
model judge at all, so "the judge must be from another family than every subject" is the first rule to write if one is
ever added — and `05` is the counter-example that says a deterministic grader beats a cross-family judge where it can
score. The 1-page preregistration is the shape for `docs/EVAL-CELL.md` (still uncreated; `06` item 4, `05` item 4).
**Files**: `docs/EVAL-CELL.md` (new, **not created by this scan** — README rule 4 limits what this scan may commit).
**Instrument**: none runnable here: `quick-eval` needs `bun` and a provider or a mock adapter, and README rule 1
forbids running third-party code. **Cost**: zero to copy the four fields (matched plain arm, MDD, exposure line,
decision table).

## 7. Distribution layer: a vendor tree with a config system, and a collision the setting names

- `vercel-labs/skills` **#2980** (`2026-12-07T01:11:00Z`) adds a layered YAML config (`CLI flags > curated env vars >
  local > global > defaults`), `skills config` mirroring `git config` (`list/get/set/unset/edit/path/init/validate`,
  with source-origin badges) and an explicit `loadConfig()`; programmatic APIs *"never read config files implicitly"*.
  **#2944** (`01:38:00Z`) makes `sync`/`add` manage `.gitignore` for vendored skills, so a vendored pack cannot be
  committed by accident — the rule our `AGENTS.md` states in prose for every repo.
- `mattpocock/skills` **#1567** (`2026-12-07T09:13:32Z`) names the collision fix we have been circling: skills call
  `code-review` **by bare name**, so in Claude Code the call *"can land on the built-in review"*, and namespacing the
  invocation cannot fix it *"because the call comes from the skill, not the user"*. The answer is
  `"disableBundledSkills": true`, *"leaves one skill per name, and that covers internal calls and any built-in Claude
  Code adds later."*
- `kunchenguid/no-mistakes` **#1826** (`2026-12-07T06:11:48Z`) — the eval accounts for fix selections across review
  rounds, so a fix chosen in round 2 is not scored as if round 1 were the whole record.

**Does it apply here?** The collision does, concretely: our 61 `SKILL.md` hold **60** unique names with
`test-driven-development` defined **twice** — `agent-skills` (**265**-char description) and the unregistered
`superpowers` (**79** chars) — and nothing records which one a `skill://test-driven-development` handle resolves to.
`#1567`'s point is that the *internal* caller is the one that misfires, which our checker cannot see at all because it
compares nothing across packs. **Files**: `tools/check-skills-spec.py` (cross-pack duplicate `name`, and a
registered/unregistered split). **Instrument**: the checker already parses every `name:`; it never compares them.
**Cost**: ~20 min.

## 8. Measured here today

Run in-window, on our own surfaces only. `iimage` was read, never written.

- **The gate is red here, correctly, and for a reason that cannot be acted on.** `protocol: 2 failure(s)`, exit **1**:
  `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt` and
  `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`. **`tools/notes-index.ps1` does not exist** — `ls`
  fails, `git log -- tools/notes-index.ps1` is empty — while `docs/PARALLEL-WORKERS.md:14` (D5) lists it as the
  single writer of the index and `README.md`'s rules section names it as the generator. So the gate's own remedy is a
  command that cannot run. `notes/` holds **25** files (was 10 on `05`).
- **`-Repo <empty %TEMP% dir>` still prints three `ok` absence lines and `protocol: all checks passed`, exit 0** —
  **twenty-second** day of `15`'s finding, file unmoved since `4f7bed2` (2026-11-09). `inspect_ai` #7018 (`06` §5) is
  the arithmetic twin; `mattpocock/skills` #1568's *"0 modules cruised"* (§above) is the semantic one.
- **The waiver list is still entirely stale**: `note spec-baseline.txt has 2 entries that no longer reproduce`. The
  checker now reports **`61 checked, 0 error(s) all accepted, 3 warning(s)`**; the `-Repo` arm is unchanged.
- **Spec census identical to yesterday**: **61** files, descriptions **20,836** chars total, median **289**, max
  **1,017** (`claude-api`), **51** over 160, **8** over 500, **0** over 1,024; **0** `triggers:`, **0** `REQUIRED`.
  The 61 is now explained rather than assumed: `tools/check-skills-spec.py:16` defaults to **two** roots,
  `~/.omp/vendor` (**60** files, 20,399 chars) and `~/.omp/skills` (**1**, the lab's own skill). Duplicate `name:`
  `test-driven-development` still present (§7).
- **Pins re-verified with `cd` + `git rev-parse`**: `agent-skills 1401c8b8` (clean, tracking ref reports
  `[behind 803]`; `gh api compare` says **319** commits / **201** files to `57d90c8b`, 2026-12-03 — the local ref is
  simply older than the fetch, so both numbers are true of different heads and neither is a drift), `anthropic-skills
  867f478a` (`ahead 1, behind 8`), `superpowers 8ca22dba` (clean, compare **4** commits / **121** files to
  `22f0b463`, 2026-11-03).
- **`omp --version` is `omp/19.4.6`** (unchanged since `06`). `~/.omp/agent` still has **no** `hooks/` and **no**
  `extensions/`. `AGENTS.md` **478 lines / 33,237 bytes**, unchanged — now **1,086 B past Codex's measured 32 KB
  truncation line** (§4).
- **`README.md`'s harness-comparison paragraph is false against the repository's own newest report.** It states the
  four-harness run as *"omp 11/12, claude 9/11, codex 6/10, opencode 3/7"* (`docs/HARNESS-COMPARE-2026-12-05b.md`),
  while the authoritative run — `docs/HARNESS-COMPARE-2026-12-06e.md`, committed `92b9414` after `d6fed69` recorded
  that `06c`/`06d`'s 0/12 control was an artifact — is **two arms**: plain **6/12** and claude **12/12**, on
  **12** tasks. The paragraph has no date and no pointer to the correction, so a reader takes the superseded numbers
  as current. Not edited: README rule 4 lets this scan commit the report list, not that paragraph (§10 item 7).
- **`iimage`, read only**: head `be8fa62` (2026-12-06T11:25−08:00) *"imaging: an embedded preview answers only a size
  it can fill"*; `Cargo.toml` **0.219.3**; `docs/PLAN.json` **179** tasks, **175** `done`, **3** `blocked`, **1**
  `pending`, **47** `verified_commit`, **83** with `minutes`; `docs/rows/` **179**; `logs/` **191** `plan-*.log`,
  **63** with `TIMEOUT:`. **`docs/RESUME.md` is byte-identical to yesterday — 858,089 B / 11,068 lines** — so its
  newest section still reads *master `0.212.0`, 0 pending, 0 blocked*, while the tree moved **0.219.0 -> 0.219.3**,
  **178 -> 179** rows and **1 pending / 3 blocked** stand. Fourth consecutive day (`05` §7, `04`, `03`); the handoff
  has now stopped moving while the work has not.

## 9. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The red gate's own remedy does not exist: `tools/notes-index.ps1` is named by `protocol-check.ps1:23/25`, `docs/PARALLEL-WORKERS.md:14` and the README, and `git log` shows it never did (§8) | `tools/notes-index.ps1` (new) or the two message strings | the gate turns green on this repo only after running a command that exists | ~15 min |
| 2 | Absence must fail **and** a clean tree must pass: the gold fixture `#5148`/`#41` shipped, beside `bad-skills/` (§1, §2) | `tools/protocol-check.ps1`, `tools/fixtures/` | empty repo exits non-zero; hand-verified clean tree exits **0** with `errors=[]`; a broken checker exits **3**, not **1** | ~1 h |
| 3 | Our instruction file is **33,237 B** against a measured **32 KB** truncation line and nobody has measured `omp`'s (§4) | none to test; the result becomes a row for `C:/Users/kevin/.omp/agent/AGENTS.md` | append a unique tail line, ask a fresh session to quote it; repeat 10 KB smaller | ~20 min |
| 4 | **27** of gstack's own mechanical rules have no code behind them and ours is the same shape with zero checks (§3) | `tools/prose-bill.py` (new) | unbacked-invariant count over `AGENTS.md`; must find `Never git add -A` and `MUST use edit` as unbacked on day one | ~1 h |
| 5 | A handoff whose claims are false for the **fourth** day and whose bytes did not move while the tree did (§8) | `iimage/docs/RESUME.md` (**other repo — a row**) | `$0` diff of version and counters against `Cargo.toml` / `PLAN.json`; a timestamp check would have caught it on day 1 | ~15 min |
| 6 | `README.md`'s harness-comparison paragraph reports a superseded run with no date (`06e` is two arms, plain 6/12) (§8) | `README.md` | re-read the paragraph against `docs/HARNESS-COMPARE-2026-12-06e.md`; the numbers disagree on every cell | ~10 min |
| 7 | Two stale `spec-baseline.txt` entries, and one duplicate `name:` across packs that nothing compares (§8, §7) | `tools/spec-baseline.txt`, `tools/check-skills-spec.py` | gate's stale-entry `note` must disappear; cross-pack duplicate check over 61 files | ~25 min |

Items 1 and 2 are the same instrument from the two sides we have measured for three weeks: a check that cannot run its
own remedy, and a check that cannot fail. Item 2 is now a *third-party-shipped* design (§2 table), so it is
implementation rather than research. Item 3 is the cheapest question in the report with the largest possible answer:
if `omp` truncates anywhere near 32 KB, then part of `AGENTS.md` has never been read, which would explain a family of
"the rule was written and the agent ignored it" results across `16`-`22` without any further measurement. Item 4 is
the census that turns that family into rows. Items 5-7 are the theme of the day applied to us: **the record drifting
from the tree** — a handoff, a README paragraph, a waiver list — which is the same defect as five false-block repairs
on a completion gate, seen from the other end.

Carried and not dropped: the malformed-frontmatter fixture (`03` item 3), the per-skill description cap's CI form
(`06` item 6 — **51 of 61** over 160 chars), the gate's borrowed interpreter
(`tools/protocol-check.ps1:38` -> `image-models-20261020/.venv`, `06` item 7), and `04` §2's four-field timeout
census in `iimage`'s **191** logs (**63** with `TIMEOUT:`).

## 10. Checked and nothing moved

- **Zero commits in the window**: `EveryInc/compound-engineering-plugin` (release still **v3.40.0**),
  `addyosmani/agent-skills` (release **0.6.19**, 2026-12-03; local tracking ref `behind 803`, compare **319** commits
  to `57d90c8b`), `anthropics/skills` (2026-12-04T17:29Z; compare against `867f478a` returns **404** because the
  local commit is not upstream — recorded rather than smoothed), `obra/superpowers` (compare **4** commits / **121**
  files to `22f0b463`, 2026-11-03), `agenthooksprotocol/agent-hooks-protocol` (none since 2026-11-22),
  `dsifry/harnesseval` (2026-10-27), `asmartbear/asb-skills` (2026-10-22), `ai-evals-course/evals-skills`
  (2026-10-24).
- **`cursor/plugins` 1 commit, catalogue only**: **#1444** (`2026-12-07T02:07:49Z`) removes the Expo plugin. Plugin
  model unchanged; standing question 1 unchanged — the marketplace is now mostly MCP endpoints plus churn.
- **`inspect_ai` 18 commits, no release** (newest still **0.3.295**, 2026-12-04): §5's #6983, #6951, #6929 are the
  three with a rule in them; also #7089 (MCP tools on **later pages** of a paginated `tools/list` were never offered
  to the model — a paging bug that reads as "the server has fewer tools"), #6958/#6959 (keep usage a stream reported
  **before** a refusal, overflow or usage-less chunk, on both OpenAI and Anthropic paths), #6920 (`eval()` logs kept
  in memory on Python 3.15 after the caller drops them), #7051 (`eval()` and `--metadata` now **override** task
  metadata with the same key), #7061 (`fallback_models` no longer fails requests with `reasoning_effort="none"`).
- **`amd/gaia` 29 commits, v0.28.0 published** (`#10017`, 2026-12-07T03:46:19Z; `v0.28.0-rc1` 2026-12-07T04:48:38Z):
  §5's #9807, #10009, #9938; also **#9712** (`19:29:23Z`) **summarises a chat's older turns instead of dropping
  them**, **#10015** seeds `~/.gaia` so the real-home guard *"has settings to protect"* (a guard that passes because
  its subject is empty), **#9999** names where each `gaiacpp` stress-lane fix is waiting, **#9964** has CI say whether
  the STX runner or the tests failed and on which runner, **#9897** makes Qwen4-35B-A3B the large default. No title
  names a dated harness-improvement claim.
- **`agentskills.io` specification**: re-fetched, text unchanged — `description` *"Max 1024 characters. Non-empty.
  Describes what the skill does and when to use it."*, `compatibility` *"Max 500 characters"*, `allowed-tools`
  *"(Experimental)"*, **no** `triggers:` key.
- **`gstack` 38 commits, no release in window** (v1.109.0.0 still newest, 2026-12-06T02:25:59Z): §1-§3 above
  (#5143, #5156, #5165, #5172, #5177, #5148, #5139, #5136, #5152, #5158, #5146, #5145, #5126), plus **#5154** skill
  startup speed (fewer shell forks and polls), **#5171** the destructive-command and freeze hooks made faster
  *"without changing their answers"* (a refactor with the one invariant that matters stated), **#5176** eight flaky
  tests, **#5167** the zero-LLM baseline question extended to unattended CEO reviews, **#5147/#5159** design-lint
  false positives, **#5138** `gstack-bug-mine` (git bug mining plus property-test verification).
- **`gstack-evals` 4 commits**: §6's #544, #546, plus **#545** (`2026-12-06T20:30:41Z`) enabling a Gemini 4 Neon
  **20-task** wing in `weekly-stable` as *"Pre-Run Change 11"* and **#547** (`2026-12-07T14:32:35Z`) its pre-run
  change 1 — a preregistration edited before data rather than after.
- **`g-harness-evals` 6 commits**: §2's #41, §5's #40, §4's #43, §6's #45, plus **#42** (`2026-12-07T03:53:12Z`)
  copy-paste recipes, a findings-first README and an interactive scoreboard, and **#44** (`04:55:42Z`) Gemini 4 Neon
  support plus a public scoreboard test plan.

## 11. People

Two rows read: **Simon Willison** (read, moved, an audit checklist rather than an instrument) and **Teresa Torres**
(read, moved, no instrument).

**Simon Willison — read; the row's question ("any new instrument?") is answered *almost*.** In-window:
*"LLM UI Smells & How to Avoid Them"* (`2026-12-07T05:33:18Z`, Link Blog), pointing at a Gist of visual tells that
LLM-authored UIs share — monospace "eyebrows", *"All files processed locally in your browser"* copy on any
`<input type="file">` page, coloured-bordered "fingernail" cards, marketing-shaped screens (*"Every screen reads like
an insecure startup landing page"*). The transferable part is what the Gist is **for**: *"designed to be pasted into an
agent to have it run an audit pass"*, and Willison *"tried it on one of my own projects and it spotted something I
hadn't yet stamped out."* That is an audit **prompt**, not an instrument: no gold case, no control, no exit code, and
its author reports one anecdote. It is the same shape as gstack's `#5141 design-taste` and `#5159` design-lint from
today, which do carry deterministic checks. **What it would change here**: nothing on the harness surfaces; the
nearest applicable file is `dashboard.html`, which belongs to another writer. Recorded as a finding, not a row.

**Teresa Torres — read, moved in the window, no instrument.** *"Chs. 14 & 15: Start Small and Iterate"*
(`2026-12-07T14:00:00Z`, the closing month of the year-long *Continuous Discovery Habits* book club). It is a
celebration-and-reflection page: five videos, individual and team discussion questions, two exercises (a journey map;
a "start small" action plan), and reading. One sentence outlasts it and it is the counterweight to a nightly loop:
*"Choose one specific action you'll take in the next two weeks. Make it so small you can't say no."* No control, no
number, no eval — the row's question (how does she test assumptions cheaply) still stands on the `06` reading (four
eval types, one of which we lack: an eval on the implicit feedback our usage log holds).

**Checked, nothing in window** (each read to establish the negative rather than inherited from `06`):
`martinfowler.com` (feed `updated` still `2026-12-05T20:10+05:30`, "Fragments: December 5"),
`lucumr.pocoo.org` (feed `updated` moved to `2026-12-07T12:16Z` with **no new entry**; newest is still "Bob's
Company", 2026-11-28), `ampcode.com/news.rss` (newest three `2026-12-02/03`), `itamargilad.com/feed` (newest
2026-11-17, "5 Ways You're Misusing ICE Scoring"), `newsletter.pragmaticengineer.com/feed` (newest 2026-12-03),
`tidyfirst.substack.com` (newest 2026-12-04T14:14Z, checked on `05`), `thorstenball.com` (about page, no dated post).

Token figures are approximate (chars/4) and are labelled as such wherever they appear; byte and char counts are exact.
