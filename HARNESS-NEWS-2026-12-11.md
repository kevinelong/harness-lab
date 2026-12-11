# HARNESS-NEWS-2026-12-11 — a deterministic diff guard with a 50-diff known-bad corpus, and the eval lab's third wave finding no lift from either of its harnesses

**Scanned 2026-12-11**, window = `2026-12-10T16:15Z` -> `2026-12-11T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `mattpocock/skills`, `vercel-labs/skills`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `EveryInc/compound-engineering-plugin`,
`agenthooksprotocol/agent-hooks-protocol` and six quiet rows in §13; `curl` over the `raw.githubusercontent.com`-served
Wave 3 report, `lucumr.pocoo.org/feed.atom` plus one entry page, `martinfowler.com/feed.atom`,
`newsletter.pragmaticengineer.com/feed` plus two entry pages; `omp --version`, `omp read omp://`, `omp read omp://changelog.md`;
`cd` + `git rev-parse`/`git status` on the three vendor trees; `python` reading the six vendored `marketplace.json`
files and `C:/Users/kevin/iimage/docs/PLAN.json`; `powershell -File tools/protocol-check.ps1` twice (this repo, exit
code captured, and `-Repo <empty %TEMP% dir>`); `wc`/`ls`/`find` here. Nothing outside this repository was modified.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images leaked the
answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two harnesses found the
gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point lost to prose), `17` (a
plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route is a line before the turn),
`20` (the route improved, the outcome did not), `21` (the front page lost the claim), `22` (an ordering description
over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in 104 of 104 and named fewer
flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted on its own numbers), `27`
(the shootout shipped), `28` (an eval stopped for supply), `29` (a refusal on HTTP 200 read as an ordinary reply), `30`
(a correct refusal with the wrong blast radius), `01` (an eval stopped because the procedure "didn't run"), `02` (the
routing hook went opt-in), `03` (the kept hook was dropped; notes beat memory by 41 points), `04` (a budget guard
censored 104 of 150 runs), `05` (the control corpus, not the judge, withheld the verdict), `06` (a deterministic grader
on a matched plain arm turned INCONCLUSIVE into KEEP), `07` (one completion gate needed five false-block repairs),
`08` (a safety hook never read its input; six gates checked nothing), `10` (the enforcement point went default-off,
three instruments measured nothing).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack/pull/5279 , https://github.com/garrytan/gstack/pull/5278 ,
https://github.com/garrytan/gstack/pull/5277 , https://github.com/garrytan/g-harness-evals/pull/62 ,
https://raw.githubusercontent.com/garrytan/g-harness-evals/main/docs/benchmarks/2026-12-always-on-engineer-w3/report.md ,
https://github.com/garrytan/g-harness-evals/pull/63 , https://github.com/garrytan/g-harness-evals/pull/65 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/5255 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/7171 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7278 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/7321 ,
https://github.com/amd/gaia/pull/10386 , https://github.com/vercel-labs/skills/pull/3032 ,
https://github.com/kunchenguid/no-mistakes/pull/1902 , https://github.com/mattpocock/skills/pull/1583 ,
https://github.com/mattpocock/skills/pull/1580 , https://github.com/agenthooksprotocol/agent-hooks-protocol/pull/50 ,
https://lucumr.pocoo.org/2026/11/28/bob/ , https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory .

**The day in one sentence: gstack shipped a deterministic pre-review guard that blocks skipped and hollowed tests, new
lint suppressions and guardrail-file edits against a 100-diff corpus it published (50 caught, 0 false positives), while
the eval lab next door published its third wave at a half-way stop — neither of its two harness products lifted solved
tickets on either model, and one of six benchmark repositories had been silently emptied by an unpinned Docker tag.**

- `gstack` **#5279** (`2026-12-11T08:22:39Z`) — a `diff-guard` check in pregate stage 1 (now **9** checks) that fails a
  change for: unconditional test skips and focus locks across Jest/pytest/unittest/Rust (`it.skip`, `test.skipIf(true)`,
  `test.todo` with callback, `xit`, `fit`, `@pytest.mark.skip`, `unittest.skip`, `#[ignore]`) while allowing conditional
  guards; deleted, symlink-swapped or emptied test files; stripped assertions without replacement; emptied test bodies;
  executable tautology assertions; and **newly added** lint/type suppressions (`@ts-ignore`, `eslint-disable*`,
  `biome-ignore`, `# type: ignore`, `# noqa`, `#[allow(dead_code)]`). Edits to protected guardrail files
  (`.gstack/**`, **`AGENTS.md`**, `CLAUDE.md`, `.github/workflows/**`, `CODEOWNERS`) warn by default and fail closed on a
  base branch that sets `diff_guard.guardrail_mode: "fail"` unless the commit carries a `Guardrail-Change-Reason:`
  trailer. Evidence: a **100-diff deterministic corpus at 50/50 catch and 0/50 false positives**, real git fixture tests,
  a replay over the last **49** commits on `main` producing zero failures, and 42 CI checks.
- `g-harness-evals` **#62** (`2026-12-11T08:02:55Z`, report at `docs/benchmarks/2026-12-always-on-engineer-w3/`)
  — **FIX-METHOD at the 6-window half-way look**, 8 setups, 48 week-runs, 576 planned tickets, 70 scored-eligible per
  setup: *"neither gstack v1.109.3.0 nor gbrain v0.60.832.0 nor both together lifted solved tickets over plain"* on
  Claude Opus 5.5 or Gemini 4 Neon. Plain Opus **37.1%** at **$3.21** per solved ticket against gstack **34.3%** at
  **1.19x**, gbrain **33.8%** at 1.24x, both **34.3%** at 1.50x; plain Neon **42.4%** ($5.49) against gbrain **43.3%**
  at 1.02x and gstack **40.0%** at 1.19x. It recommends *"keep plain Claude Code as the default on Opus 5.5"*.
- The same report: an unpinned `golang:1.27-bookworm` resolved to Go 1.27.5 (2026-12-04), *"changing TLS `ClientHello`
  curve offers and causing untouched `quic-go-2026-10-26` `HelloRetryRequest` baseline tests to fail identically across
  all 8 setups (0 of 96 solved despite 44.8% hidden-test pass)"* — and because Wave 2 *"did not record the container Go
  version or image digest"*, whether Wave 2 ran on an earlier layer is *"an unverified hypothesis"*.

Commit counts in the window (`since=2026-12-10T16:15:00Z`): `amd/gaia` **65**, `cursor/plugins` **24**, `gstack` **17**,
`g-harness-evals` **14**, `inspect_ai` **13**, `vercel-labs/skills` **4**, `compound-engineering` **3**, `mattpocock/skills`
**2**, `no-mistakes` **1**, `agenthooksprotocol` **1**; **zero** in `gstack-evals`, `addyosmani/agent-skills`,
`anthropics/skills`, `obra/superpowers`, `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`.

## 1. A gate that catches the four ways a test can stop testing, and published the corpus it was graded on

This is the item of the day because it is the first deterministic instrument in this queue that covers the exact hole
our own hard rules name — *"never delete a test to get to green"*, *"never test wiring"*, *"new @ts-ignore or
eslint-disable"* — and because it arrives with the thing `07` and `10` say an instrument needs: a known-bad set, and a
known-clean set.

- **It is a diff check, not a review.** `lib/pregate/checks/diff-guard.ts` reads the base tree and the head tree, so it
  fires *before* any model or CI reads the change. Stage 1 goes from 8 checks to 9, and the new result code is
  `PREGATE_DIFF_GUARD`.
- **The four shapes it catches** are the four shapes we have written down as prose: an unconditional skip or focus lock;
  a test file deleted, symlinked away or emptied; assertions stripped with no replacement; an executed tautology. Each
  has an explicit escape — `git mv` renames, full splits, `Diff-Guard-Reason:` and `diff-guard-ok:` trailers — so the
  gate refuses without being unappealable.
- **The trust boundary is base-only.** Under `--policy-from head` the policy files are frozen to the base commit, path
  containment is checked with `lstatSync`, pathspecs are literal and diffs are forced text, and an unreadable input is
  an incomplete check rather than a pass. That is the base-commit rule `15` asked for from the *other* direction: a
  change cannot loosen the gate that is judging it.
- **The corpus is the evidence.** 100 diffs, 50 that must fail and 50 that must pass, at 50/50 and 0/50; plus a replay
  over the 49 most recent commits on the branch's main, where a false positive would have shown as a failure on work
  that already shipped. [INFERENCE] 100 hand-built diffs is a small corpus by eval standards, but 0 false positives on
  49 real commits is the half that makes it shippable, because a guard's cost is its false-alarm rate.

**Applies here:** `tools/protocol-check.ps1` is where such an arm would live, and our repository has exactly the
exposure the check describes — `tools/fixtures/bad-skills/` is a fixture tree a test asserts *against*, and
`notes/` files are the artefact our own gate already reads headings from (`FAIL note without a heading`). The
guardrail-file idea lands on **`AGENTS.md`**, which is 583 lines of prose rules with no check of any kind (`10` §7).
**What it would break:** nothing in the gate's schema if the new arm is a fourth `ok/FAIL` line; but a real
`AGENTS.md`-edit trailer would reject the seven-rule-per-turn edits that file has been receiving all month, so that arm
should start as a warning, which is exactly gstack's own default.

**Instrument:** `tools/protocol-check.ps1` plus a `tools/fixtures/bad-tests/` tree — one skipped test, one hollowed
body, one stripped assertion, one tautology, and one clean control the arm must pass. **Cost:** a file set and one arm,
about a second per run.

## 2. Wave 3: the harness under test lost to plain, at 1.19x to 1.50x the cost

`#62` is the third wave of the same question, and it is the first one with enough exposure to say anything descriptive:
36 of 48 week-runs finished all 12 tickets (98.2% eligible coverage on Opus 5.5), tool activation ran at 91.7%-100%
(so *"the skill was not exercised"* is not the explanation), and cross-ticket conversation recall was live (24 to 25
prior-ticket recalls per setup) — while **0 Review Army spawns and 0 Stop-hook blocks** appear in the diagnostics.

| Configuration | Solved / 70 | Cost per solved | Ratio vs plain |
|---|---:|---:|---|
| `cc-opus-plain` | 26 (37.1%) | $3.21 | 1.00x |
| `cc-opus-gbrain` | 23 (33.8%) | $3.98 | 1.24x |
| `cc-opus-gstack` | 24 (34.3%) | $3.83 | 1.19x |
| `cc-opus-both` | 23 (34.3%) | $4.81 | 1.50x |
| `gm-neon-plain` | 28 (42.4%) | $5.49 | 1.00x |
| `gm-neon-gbrain` | 29 (43.3%) | $5.61 | 1.02x |
| `gm-neon-gstack` | 26 (40.0%) | $6.51 | 1.19x |
| `gm-neon-both` | 22 (37.3%) | $7.73 | 1.41x |

Read it with the report's own limits: **6 windows is below the 10-cluster minimum** for inference, every comparison
row is labelled descriptive, `both − plain` on late-week tickets (7-12) was **exactly +0.000** on both models, and
only **5 of 67** Opus tickets (7 of 59 on Neon) were discriminating at all — 21 ceiling and 41 floor on Opus. So this
is not "the harness makes it worse"; it is "on this set, no add-on arm separates from plain, and the two earlier waves'
stops are fixed." The verdict is FIX-METHOD, not CUT.

- **The operational half is the transferable half.** Wave 3 cut Opus lease stops from **23 of 24** week-runs to **3 of
  24** and full 12-ticket completion from **12 of 48** to **36 of 48**, by raising the reservation headroom (peak
  single-call reservation $3.85 against Wave 2's $6.18) — and still tripped its own 15% stop at **11 of 48 (22.9%)**,
  which is the run stopping itself on its own guard rather than on the question. That is `04`'s shape with the sign
  reversed: there the guard censored the work, here the guard correctly stopped the spend.
- **Second stop, `03`-shaped:** `18 of 274` post-ticket `gbrain` collection logs ended `pglite_busy` because *"the
  coding CLI's child `gbrain serve` MCP process still held the PGLite lock on exit"* — a pid is not a process tree, in
  a harness rather than a lab teardown.

**Applies here:** `docs/HARNESS-COMPARE-*.md` (the four-harness comparison) and `tools/harness-compare.py` are the same
instrument at a much smaller scale, and our README's harness paragraph is **three runs stale** (`12-10` §queue notes).
The rule to copy is the ordering `04` taught and this wave repeats: **score the plain arm first, and do not fund a
comparison at a ceiling** — here 21 of 67 Opus tickets were solved by everyone. **Cost:** the reading, then one row in
the compare document; the table above is transcription, not measurement.

## 3. A floating Docker tag emptied one sixth of the benchmark, and no record can say when

The sharpest finding in the report is not about models:

- `golang:1.27-bookworm` resolved to **Go 1.27.5 on 2026-12-04**, which changed TLS `ClientHello` curve offers; the
  untouched `quic-go` baseline suite then failed `TestHelloRetryRequest` *identically for all 8 setups*, giving **0 of
  96 solved despite 44.8% hidden-test passes** — and 22 eligible tickets in that one repository were **floor tickets**,
  so the whole window contributes nothing but a floor to every arm.
- Wave 2's own numbers for that repository (4 `quic-go` tickets solved on Neon, `t02` on Opus) therefore may or may not
  contradict Wave 3's, and the report says why it cannot tell: *"Wave 2 did not record the container Go version or
  image digest"*. The recommendation is the only honest one: *"pin every benchmark Dockerfile base image by immutable
  digest (`@sha256:...`)"*.
- **A second, smaller instance of the same class in the same report:** `scripts/frontier-harbor/week_arms.py` makes up
  to 3 attempts and *"overwrites `gbrain-archive-after.log` on each attempt"*, so the published 18-of-274 measures
  *"final post-ticket collection outcomes rather than individual command invocations (earlier retries that succeeded
  are overwritten and unobservable)"*.

**Applies here:** this is our own 2026-11-18 rule ("the log is evidence") measured in someone else's harness, and our
freeze discipline is the half that already complies — `local-llm-lab` freezes engine builds and records hashes, and
`image-models-20261020`'s gates carry budgets rather than toolchain pins. The gap is the *comparison* substrate: an
evidence file that names a version without a digest cannot be re-fetched after the publisher moves, which is exactly
the model-pack lesson already in `AGENTS.md` (the reference pack moved twice in one week, 2026-11-07/08).
**What it would change:** the evidence-record convention (`skill://lab-evidence-discipline`), one line: **every artefact
an evidence file names carries a digest, and every retryable instrument writes an append-only log**.

**Instrument:** `tools/check-claims.py` (a claim must name its evidence) extended by one regex: a version string in a
claim without a `@sha256:`/commit beside it is a warning. **Cost:** seconds; and today it would fire on our own
`HARNESS-COMPARE` documents if they name models without digests.

## 4. A metric that reported a constant zero for as long as it existed

`inspect_ai` **#5255** (`2026-12-10T19:50:28Z`) is the cleanest "field that never measured its name" this queue has:

- `ModelUsageData.retries` reached every `on_model_usage()` hook as **`0` for every non-nested model call, since the
  field was added in #3491**, because `emit_model_usage()` read the count from a ContextVar that both call sites
  access *after* the `track_active_model_event` block has exited and reset it. A nested call read the enclosing call's
  count instead.
- **It was found by a decision rule, not by a test:** the post says a proposed rule *"keyed on `retries == 0` turned
  out to be a no-op"* — the instrument's constant looked like a healthy system.
- **The fix leaves a documented residue rather than a rounded number.** The field now counts the attempt that reported
  usage, but not retries from Inspect's outer retry loop and not retries inside failed attempts, so on a 3-attempt call
  with one inner retry each: **5 real retries, `on_model_retry` fires twice, the field reports 1, and the naive sum
  gives 3**. The docstring warns, *"since summing them is the obvious thing to reach for and it silently under-reports
  during exactly the provider incident a consumer cares about."*

**Applies here:** our `tools/protocol-check.ps1` and the new checkers are honest about pass/fail but say nothing about
whether a counter they print has ever been non-zero; `logs/runs.log` and `plan-state.db` are the fields most likely to
carry a constant. **Instrument:** a cheap one — for each field an instrument publishes, assert it has been observed
**non-zero at least once** over the retained history, and name the field when it has not. **Cost:** one pass over
`logs/`, seconds, no model.

## 5. The folding KEEP grew a floor: a compaction that saves less than the cache costs is a loss

`g-harness-evals` **#63** and **#65** (2026-12-11T10:26:49Z, 13:29:22Z) are the calibration of the one reproducible KEEP
this queue has (`04` §3, folding old tool output at 0.73x cost, +0.7 pass):

- **#63** replaces mid-session turn mutation with **append-only** tool-output references and compaction-time folding,
  *"so prompt prefixes stay cacheable across turns"*, and adds an opt-in `agent_before_settle` **`--stop-gate`** layer
  (high effort default, **max 2 reminders per task**, cross-family model) whose notable part is a **fail-closed
  observer status when zero observer checks run** — a gate that did not run is not a gate that passed, which is exactly
  `15`'s disease inverted into a fix.
- **#65** is the measured boundary: automatic folding is now gated on
  `tokensSaved >= max(2,000, 25% of message tokens)` with a 4,000-token hysteresis floor after compaction, because
  *"tiny compactions cannot bust prompt caches"* — and the production folding budget default rises from **7,500 to
  120,000** tokens. The same PR fixes Gemini proxy reservations that added a **+65,536-token surcharge on every
  request**, with before/after: a small turn `$1.113378 -> ~$0.13`, a 239k-input turn `$2.19 -> $1.21`.

**Applies here:** the KEEP we would copy (folding old tool output into a note) is a *context* change with a *cache*
cost, and neither our note nor the 12-04 report said when folding loses. The rule to take is the inequality, not the
number: **fold only when the tokens saved exceed the prefix the fold invalidates.** **Instrument:** none needed to
adopt the rule; a test needs a long session and a cache-aware runner we do not have, so this stays a writing rule in
`skill://lab-evidence-discipline` or the loop's docs. **Cost:** none to state; unmeasured here — say so.

## 6. Pruning tests by mutation kill matrix: 2,194 tests to 736, same mutation score

`vercel-labs/skills` **#3032** (`2026-12-11T01:37:07Z`) is the strongest published answer to *"which of our tests cannot
fail?"*, and it is a table rather than an argument:

| metric | before | after |
|---|---:|---:|
| test files | 131 | 116 (-15 deleted, 88 pruned) |
| tests | 2,194 | 736 (-1,458) |
| sum test CPU | 187.1 s | 58.4 s (3.20x) |
| wall clock, 8 cores | 29.39 s | 12.66 s (2.32x) |
| mutation score, same 3,191 mutants | 2,485 (77.88%) | 2,485 (77.88%) |

- **The method matters more than the ratio:** 8 mutation operators over 64 files produced 6,862 raw mutants,
  deduplicated to 3,191; per-test mutant reachability was collected *including CLI subprocesses*; a kill counted
  **only on `AssertionError`**, so 2,326 runtime crashes and 497 timeouts were not credited as kills; **249 essential
  tests** were kept (each the sole killer of at least one mutant) and the remaining 390-mutant matrix solved to exact
  optimality by runtime-weighted set cover. No kept test was rewritten.
- **It also deleted a whole category we own:** suites that *"imported no production code from `src/`"* — local
  copy-pasted helper tests. That is `protocol-check.ps1`'s own species of test.

**Applies here:** our instruments are PowerShell and Python with no mutation tooling, so the whole method is a
project, not a scan item — but the *cheap half* is available today: **a test that imports nothing it tests is not a
test**. `tools/fixtures/`-driven checks and `check-*.py` scripts are the candidates. **Instrument:** `check-task-set.py`
or a new `check-test-reach.py`: for each test file, does it reference a symbol from the module it names. **Cost:**
minutes of static parsing, no model.

## 7. An advertised next action that refuses is a broken instrument, and the fix is one owner

`no-mistakes` **#1902** (`2026-12-10T22:06:33Z`) fixes a shape we have written into our own rules and never checked:

- For a failed terminal run whose head was never verified, inspection (`axi status`, `axi sync --check`) **advertised**
  `recover_custody | no-mistakes axi sync --recover`, and `axi sync --recover` **refused** — *"so the advertised next
  action cannot succeed"*. Two paths disagreed about which proof holds.
- The fix is **one function**: `proveUnverifiedHead` becomes *"the single owner of which proof `Recover` uses"*, and
  inspection calls it too, so they cannot disagree. When a premise is missing it now names an executable prerequisite
  (`fast_forward_to_recorded_head` with `git fetch no-mistakes <head> && git merge --ff-only <head>`), and when
  recovery is impossible it says *"unsupported"* with **no** next action.
- **The evidence table is the pattern worth lifting:** 7 scenarios driven **live against the real binary**, including a
  `baseline-bug-repro.txt` row that reproduces the refused promise on the base commit, and adversarial rows (extra
  local commits, gate-pruned head) where the refusal must carry no hint. A fix whose regression test starts from the
  *advertised* action cannot drift from the promise.

**Applies here:** `run-plan.ps1`'s guidance strings and `docs/PARALLEL-WORKERS.md` name commands (`tools/notes-index.ps1`
is named as the single writer and **does not exist** — `10` §10, still absent today). **Instrument:** a check that every
`tools/*.ps1`/`tools/*.py` path named in our docs and scripts resolves; it would fail today on `notes-index.ps1` and
would have caught the `10` finding before the report did. **Cost:** one pass over `docs/`+`tools/`+`scripts/`, seconds.

## 8. Two parsers that read the wrong text, and one converter that ate its input

- **`amd/gaia` #10386** (`2026-12-11T10:25:22Z`) — Auto mode decided allow-or-ask *"from the first word of a model's
  reply"*, and its own reasoning-stripping missed two cases, *"so reasoning could be read as the verdict: a reply like
  `Allow? It deletes a folder.</think>CHECK` was allowed"*, as was a second-pass reply cut off inside its reasoning. Now
  it uses the shared `strip_reasoning`, and **a reply that is all reasoning always ends in an ask**. The PR states its
  own coverage gap: *"No eval scenario covers Auto mode, and none was run."*
- **`inspect_ai` #7171** (`2026-12-10T18:37:39Z`) — `inspect log convert --stream N --overwrite` with the output
  directory equal to the input's **destroyed most of the input log**: each flush overwrote the input with a partial
  log, the next sample read failed `IndexError: Sample id 2 for epoch 1 not found`, and the artefact left behind was a
  `started` log holding only the first N samples. Fixed by writing to a temp directory and `os.replace()` only after
  `log_finish`, and by **refusing** in-place streamed conversion on remote storage (*"the shared filesystem layer
  cannot atomically replace an object on every remote backend"*) — a refusal that names its reason and a remedy.
- **`inspect_ai` #7278** (`2026-12-10T20:23:36Z`) — `INSPECT_LOG_DIR` was captured **at import**, so a later change
  wrote evals to the new directory while a no-argument listing searched the old one. Resolved at call time.

**Applies here:** the parser lesson is `25`/`26`'s ("a check reading the spelling, not the value") in a verdict parser,
and the mitigation is the same one `29` landed: make "no answer" a **data shape** (ask / `unavailable`) rather than
prose. The converter lesson is ours directly: any instrument of ours that rewrites a file it also reads must write
beside and replace, or refuse. `tools/notes-index.ps1` (when written) is exactly such an instrument.

## 9. Small rules that survive their items

- **`gstack` #5278** (`2026-12-11T07:33:42Z`) — `GSTACK_DRY_RUN=1` blocks pushes, commits, merges and telemetry uploads
  with `DRY_RUN_BLOCKED: action=… target=…`, **exit 78**, and a `0600` JSONL audit line; plus `gstack-breaker`, a
  circuit breaker with hard caps (**3** CI retries, **2** fix rounds, **20** mutations, optional `--max-spend-usd`,
  `GSTACK_DEADLINE_EPOCH`), persisted atomically at `0600`, **exit 3 until an explicit reset**. Note the two distinct
  exits: *"there is no work"* and *"the loop is tripped"* are different facts, and a caller can tell them apart.
- **`gstack` #5277** (`2026-12-11T06:38:01Z`) — a `run_manifest` that hashes `SKILL.md` plus sorted overlay files into
  a `prompt_sha`, binds it to PR and head, and keeps an integrity-checked `0600` sidecar while the **uploaded**
  telemetry stays strictly anonymous (none of the 7 fields reach `skill-usage.jsonl`). That is the join our evidence
  rules lack: a claim points at a file, not at the **bytes and model that produced it**.
- **`mattpocock/skills` #1583** (`2026-12-11T13:49:46Z`) — `AGENTS.md` becomes the real instructions file and the
  `CLAUDE.md` symlink is deleted, not for harness semantics but because a registry proxy **refuses any symlink** when
  unpacking the repo. Evidence is a codeword test on both file names in Claude Code 2.1.345 (*"answered correctly
  without reading any files"* for either), and the merge danger is stated: *"Contributors whose harness reads only
  `CLAUDE.md` would stop getting them."*
- **`mattpocock/skills` #1580** (`2026-12-11T12:10:06Z`) — **mock drift** becomes `tdd`'s third anti-pattern beside
  tautological and implementation-coupled: *"a boundary mock returns, raises or writes something the real dependency
  never would, so the test passes against behaviour that doesn't exist"*, with the remedy *"a recorded response, the
  dependency's docs or types, a contract test"*.
- **`inspect_ai` #7321** (`2026-12-11T15:31:37Z`) — a limit test asserted a sample's working time was `< 1.5 s` against
  a 2.5 s sleeping tool and a 0.2 s limit; on a loaded runner it measured **1.811 s** and failed (1 of 11,989). The fix
  raises the sleep to 30 s and asserts `< sleep`, so *"no amount of runner load short of 30 s can reach it"*, while a
  broken limit still fails it. Reproduced before (2 of 2 at 1.561/1.605 s under `taskset`), verified after (3 of 3),
  and verified to still catch a disabled limit.
- **`vercel-labs/skills` #3041** (`2026-12-11T02:16:37Z`) — reconciliation stops on an invalid root package manifest
  (fail closed on malformed input); **#2992** initialises submodules only on the repository's own host (supply chain).

**Applies here:** #7321 is the one with a number attached to our own gates — `image-models-20261020` asserts startup,
folder and refresh budgets, and a budget asserted on an idle box is a measurement of the box. The rule: **assert
against the thing being bounded (the sleep, the work), never against an absolute wall-clock you do not control**, and
raise the bound until load cannot reach it. **Instrument:** the existing off-screen UI tests, one timing assertion
converted. **Cost:** the change, then one loaded-machine run to confirm it still fails on a broken budget.

## 10. People: Ronacher's parable (no instrument) and Orosz's history of the phrase "software factory"

Two rows read, both against the question each names.

- **Armin Ronacher** (`lucumr.pocoo.org`, row: *how does he keep agent output checkable?*) — **re-read, nothing moved,
  and the row's answer is still no.** The feed's newest post is "Bob's Company" (**2026-11-28**), which `30` already
  read and recorded as *"a parable with no numbers"*; reading it again today confirms that and adds no instrument. Its
  one testable claim — *"the skeleton crew that remains now spends their days 'reviewing' PRs sent by Bob and his
  clanker"*, while the same models erode the niche knowledge that protected the business — is that **cheap generation
  concentrates review load rather than removing it**, which is Cagan's output-versus-outcome indictment pointed at a
  small company, and it is a story with no method (*"How many Bobs exist I cannot say"*). Nothing has shipped since
  2026-11-28, so the row stays on `08`'s Codemode reading for checkability. The queue's own note (`30` read this post;
  no new post since) is confirmed as written.
- **Gergely Orosz** (`newsletter.pragmaticengineer.com`, row: *what are teams actually paying for, in harness terms?*)
  — **read, moved, and the deepdive is the useful half while the in-window item is a summary.** The window's own entry
  is *"The Pulse: Anthropic & Microsoft teaming up to stop capable open models?"* (**2026-12-10T17:36Z**), whose
  harness content is one line — readers responding to Tuesday's deepdive, *"with points about their ever-changing
  nature, the fact that foundations are the most important, and that it's a lot easier than before to build infra
  beneath software factories"* — plus the note that his token budget is running low and *"it seems that Notch has seen
  firsthand what AI is – and isn't – capable of when it comes to coding."*
  The deepdive itself, **"What's a 'software factory' anyway?" (2026-12-08)**, had not been read by this queue and is
  the finding: the term dates to Bob Bemer (1968) and was tried and abandoned — Hitachi's factory cut late projects
  from **74% (1970) to 7% (1974)** *"all without much focus on automation"* through standardisation and **training**,
  then **investing in tools between 1976 and 1985 did not improve it** (late projects hovered **13-19%**); SDC's 1976
  "Software Factory" shipped 9 of 10 projects on time and was *"broken"* by the 10th, an unfamiliar domain where
  *"requirements analysis alone … took two years"*. Against that history, today's factories are *"superior tooling and
  more automation options"*, not autonomy: Lauren Tan's team reached **10,000 PRs per month** through *"engineering
  rigor, static analysis, verification, and formal methods"* and she says **the phrase should be retired**; Dex Horthy
  built a dark factory, ran it a few months, threw it away when *"the codebase got so complex that it could no longer
  be understood and bugs could not be fixed"*, and recommends **dark loops** (agent→gate→fix) rather than a dark
  factory. His line — *"If you outsource your thinking, you're going to get garbage"*.

**Answer to the rows:** Ronacher supplies a counter-argument and no test; Orosz supplies the only historical base rate
this queue has for the thing we are building, and it says the gains came from practice and training, with tooling
investment neutral — which is what our own ledger shows too (rows done rising, no outcome column at all).

## 11. Measured here this scan

- **The gate is red and still unactionable**: `protocol: 2 failure(s)`, exit **1** —
  `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt`,
  `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`. `tools/notes-index.ps1` is **still absent** while
  `docs/PARALLEL-WORKERS.md` (D5) names it the single writer. `notes/` holds **28** files.
- **Green on nothing, twenty-fourth day** (`15`): `-Repo <empty %TEMP% dir>` -> three `ok` absence lines,
  `protocol: all checks passed`, exit **0**.
- **The gate's waivers are stale**: `spec-baseline.txt has 2 entries that no longer reproduce`; spec check
  `61 checked, 0 error(s) all accepted, 3 warning(s)`; the known-bad fixture arm is green by its own test.
- **`omp` moved: 19.5.0** (was 19.4.9). **Its changelog has not been surfaced** — `~/.omp/agent/last-changelog-version`
  still reads `19.4.9`, `omp read omp://changelog.md` returns *"Documentation file not found"*, and none of the 136
  `omp://` documents is a changelog. So the binary changed under us and the record of what changed is not in reach;
  still **no** `~/.omp/agent/hooks` and no `extensions/`.
- **`AGENTS.md` unchanged**: **583 lines / 41,619 bytes** (same as 12-10's measurement), i.e. still ~9.6 KB past
  Codex's 32 KB truncation line with omp's limit unmeasured.
- **Pins re-verified**: `agent-skills 1401c8b8` (tracking `behind 803`), `anthropic-skills 867f478a` (`ahead 1,
  behind 8`), `superpowers 8ca22dba` (clean). **Marketplace versions unchanged**: six files, **10** entries, versions
  `0.6.12` x2 (agent-skills) against release **0.6.19**, `6.4.2` x2 (superpowers) against **v7.0.2**, and **6 with no
  `version` key**.
- **Release-field defect, twice more**: `gstack`'s newest release object is **v1.110.3.0** (`2026-12-10T19:32:08Z`)
  while #5277 (06:38), #5278 (07:33), #5279 (08:22), #5281, #5282 and #5283 all merged **after** it with no release of
  their own. Correcting `10`: `amd/gaia` **v0.28.0 now exists as a release** (`2026-12-10T21:24:34Z`), so that field is
  current again after a week of `-rc`-only tags.
- **Working tree is another writer's**: `M logs/plan-state.db`, `D logs/run-plan.pid`, `M logs/runs.log`. Left alone;
  this commit stages only the report, the two queues and the README index.
- **`iimage` read only, no write and no movement**: head `cb39368` (2026-12-09T15:34−08:00), `Cargo.toml` **0.235.1**;
  `docs/PLAN.json` **221** rows — **214** done, **4** pending, **2** blocked, **1** running, **86** `verified_commit`,
  **122** with `minutes`; `docs/rows/` **221**; `logs/` **236** `plan-*.log`, **64** with `TIMEOUT:`;
  `docs/RESUME.md` **863,531 B / 11,134 lines** — byte-identical to yesterday, so its `:65` ("180 rows – 176 done,
  4 pending") and `:73` ("master `0.212.0`") claims remain false for a seventh consecutive day.

## 12. Ranked shortlist

1. **A diff guard for tests and guardrails, graded on its own corpus** — `gstack` #5279, 2026-12-11T08:22:39Z (unconditional
   skips, hollowed tests, stripped assertions, tautologies, new suppressions; guardrail edits warn-or-fail; 50/50 catch,
   0/50 false positives, 49-commit replay clean). It is the executable form of four rules we state as prose and never
   check. **Test here:** `tools/fixtures/bad-tests/` (four bad shapes + one clean control) as an arm in
   `tools/protocol-check.ps1`; about a second.
2. **Score the plain arm first, and pin the substrate by digest** — `g-harness-evals` #62, 2026-12-11T08:02:55Z. No
   add-on arm beat plain (Opus 37.1% plain vs 33.8-34.3% at 1.19-1.50x); the one sixth of the corpus that could have
   discriminated was emptied by `golang:1.27-bookworm` resolving to Go 1.27.5, and no Wave 2 digest exists to compare.
   **Test here:** extend `tools/check-claims.py` — a version in a claim without a digest or commit is a warning; seconds.
3. **A gate that did not run must not report a pass** — `g-harness-evals` #63 (fail-closed observer status when zero
   observer checks run) on top of `15` (our gate green on an empty repo, day 24). **Test here:** the empty-repo arm is
   the reproduction; the fix is to make "no instrument present" a failure when the repository claims the instrument's
   job, and a new broken-instrument fixture arm.
4. **A metric that never left zero** — `inspect_ai` #5255, 2026-12-10T19:50:28Z (a hook field `0` since #3491; a
   decision rule keyed on it was a no-op; residue documented: 5 real retries, 2 hook fires, field 1). **Test here:** a
   pass over `logs/` asserting every published field has been non-zero at least once; seconds.
5. **An advertised action that cannot succeed** — `no-mistakes` #1902, 2026-12-10T22:06:33Z (one proof owner; 7 live
   scenarios including a baseline-bug reproduction). Our reproduction is already in the tree: `tools/notes-index.ps1`
   named by `docs/PARALLEL-WORKERS.md` and **absent**. **Test here:** a path-resolution arm over `docs/` + `tools/` +
   scripts; seconds, and it fails today.
6. **Ignore suppression and test weakening as a diff event** — same PR as item 1, counted separately because it is the
   half that touches us: our vendored skill bodies carry `@ts-ignore`-shaped advice and `AGENTS.md` is a guardrail file
   with no check. **Test here:** a warning-only `AGENTS.md`-edit arm, which is gstack's own default.
7. **Fold only what the fold pays for** — `g-harness-evals` #65, 2026-12-11T13:29:22Z (2000-token / 25% savings floor,
   4,000-token hysteresis, budget default 7.5k → 120k; Gemini reservations `$1.11 -> $0.13`). **Test here:** none —
   write the inequality into the folding note and say it is unmeasured here.

Also in the window, not ranked: `gstack` #5278 (dry-run gate, exit 78; circuit breaker with 3/2/20 caps and exit 3 until
reset), `gstack` #5277 (`prompt_sha` over `SKILL.md` + overlays, telemetry stays anonymous), `inspect_ai` #7171 (an
in-place streamed convert that destroyed its input; temp + `os.replace`, refuse on remote), `inspect_ai` #7321 (a timing
bound that failed on a loaded runner; assert against the sleep), `vercel-labs/skills` #3032 (mutation-prune to the same
77.88% score; deletes suites importing no production code), `mattpocock/skills` #1580 (mock drift).

## 13. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/gstack-evals` | **zero commits** — the first day in two weeks with no pre-spend hardening |
| `addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers` | **zero commits.** Releases unchanged (`agent-skills` 0.6.19, `superpowers` v7.0.2). Pins re-verified 1401c8b8 / 867f478a / 8ca22dba |
| `dsifry/harnesseval` | **zero commits**; dormant since 2026-10-27 |
| `asmartbear/asb-skills` | **zero commits**; dormant since 2026-10-22 |
| `ai-evals-course/evals-skills` | **zero commits**; dormant since 2026-09-24 |
| `agenthooksprotocol/agent-hooks-protocol` | **moved, 1 commit, and not in the hook model** — **#50** (`2026-12-11T11:49:51Z`) is a **breaking auth** change: deletes the bespoke `sdk-auth-lifecycle` state machine, its conformance vectors and its contract test, and aligns `capability-auth.md` with **MCP 2025-11-25** Authorization (*"harnesses already implementing OAuth for MCP … can reuse the same abstractions"*), permitting `localhost` loopback redirects. The hook catalogue and the observe-not-intercept turn boundary are unchanged; standing question 1 stands. First commit since 2026-11-22, so the "dormant" mark is retired |
| `EveryInc/compound-engineering-plugin` | **3 commits, no eval cell** — #2151 routes review-bot check failures away from `ce-debug`, #2153 scopes `afg` tests, #2154 documents a local MiniMax Code install. Release still v3.40.0 |
| `cursor/plugins` | **24 commits, catalogue only** — Podtyper, SOTA2/ASINRating/GroceryPulse/Salsmart, Rho, CheckMyAds/Hexby, Ordalie and two "hosted batch" waves. Plugin model unchanged; standing question 1 unchanged |
| `mattpocock/skills` (artefact row) | **2 commits** — #1583 and #1580 (§9). Release still v1.3.2 |
| `agentskills.io` specification | **re-fetched, text unchanged** — 8,059 bytes, `description` *"Max 1024 characters."*, `name` *"Must be 1-64 characters"* in the table against *"Must be 1-1024 characters"* in the prose, `compatibility` *"Must be 1-500 characters"*, **0** occurrences of `triggers` |
| `martinfowler.com` (Böckeler outlet) | **checked, nothing in window** — feed `updated` still 2026-12-05T20:10+05:30 ("Fragments: December 5") |
| `www.producttalk.org` (Torres row) | **not read today** — two-row limit spent on Ronacher and Orosz |
| `www.svpg.com`, `latent.space`, `itamargilad.com`, `ampcode.com`, `simonwillison.net`, `newsletter.kentbeck.com` | **not read today** — two-row limit; Willison and Beck were read in `10` and are one day old |

## Queue updates

`SOURCES.md` gains this window's read marks and the 2026-12-11 scan-log block. `PEOPLE.md` records Ronacher (read,
moved, a parable and no instrument) and Orosz (read, moved: the factory history, plus the in-window Pulse that only
summarises it). `README.md`'s report list gains the 2026-12-11 row. Rule 4 keeps this commit to those four paths: the
`logs/` changes in the working tree belong to another writer, and the harness-comparison paragraph in `README.md` is
now **four** runs stale — its numbers predate `HARNESS-COMPARE-2026-12-06f.md`, which is a decision for that
paragraph's owner, not a scan edit.
