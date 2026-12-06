# HARNESS-NEWS-2026-12-06 — yesterday's INCONCLUSIVE became KEEP on the same question, because the grader was deterministic and the control was a plain arm

**Scanned 2026-12-06**, window = `2026-12-05T16:15Z` -> `2026-12-06T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack-evals`, `garrytan/g-harness-evals`,
`garrytan/gstack`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `mattpocock/skills`, `cursor/plugins` and the
eight quiet rows in §11; `curl` over `raw.githubusercontent.com` (the two reports and `docs/context-bill.md`),
`agentskills.io/specification.md`, `simonwillison.net/atom/everything/`, `www.producttalk.org/rss/`,
`ampcode.com/news.rss`, `martinfowler.com/feed.atom`, `itamargilad.com/feed/`,
`newsletter.pragmaticengineer.com/feed`, `thorstenball.com`; `omp --version`; `cd` + `git rev-parse` /
`git status -sb` on the three vendor trees; `powershell -File tools/protocol-check.ps1` twice (this repo, and an
empty `%TEMP%` dir, created and removed); `python` importing `tools/check-skills-spec.py`'s own `front_matter` over
the 61 vendored `SKILL.md`, and once from `%TEMP%` with `--root` to test path independence; read-only
`git log` / `grep` / `wc` / `python json` over `C:/Users/kevin/iimage`. Two files were written to `%TEMP%` and left
there; nothing outside this repository was modified.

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
verdict).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-12-05-review-5088-heldout-confirmation-results/README.md ,
https://github.com/garrytan/gstack/pull/5112 ,
https://raw.githubusercontent.com/garrytan/gstack/main/docs/context-bill.md ,
https://github.com/garrytan/g-harness-evals/blob/main/docs/benchmarks/2026-12-06-owner-identity-b2/report.md ,
https://github.com/garrytan/g-harness-evals/pull/35 ,
https://github.com/garrytan/gstack-evals/pull/539 ,
https://github.com/garrytan/gstack-evals/pull/540 ,
https://github.com/garrytan/gstack-evals/pull/542 ,
https://github.com/garrytan/gstack/pull/5122 , https://github.com/garrytan/gstack/pull/5121 ,
https://github.com/garrytan/gstack/pull/5117 , https://github.com/garrytan/gstack/pull/5120 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7018 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/6995 ,
https://github.com/amd/gaia/pull/9925 , https://github.com/amd/gaia/pull/9814 ,
https://github.com/mattpocock/skills/pull/1562 , https://simonwillison.net/2026/Dec/5/datasette-agent/ .

**The day in one sentence: the 30-PR held-out confirmation of `/review` cleared its preregistered Row 1 and is
published as a KEEP — 33.33% against 0.00% for two-pass plain Opus 5.5, at 19.5% lower cost per PR — and the two
things that made it readable were a deterministic grader with zero judge calls and a control arm that was a plain
agent doing the same work twice, not a corpus someone assumed was clean.**

- `gstack-evals` **#535** (`2026-12-05T23:21:00Z`): publishes the results of the plan `05` §2 recorded being frozen
  (#531, `prereg.json` sha256 `5ccd1447…8147`). On **30 sealed held-out gstack PRs**, Claude Opus 5.5:
  `candidate` **#5069+#5088** (`679b882`) `Recall@minP>=0.5` **33.33%** (10/30) against **0.00%** (0/30) for
  `none-2x`, **+33.33pp [+16.67, +50.00]**, sign-flip `p = 0.00199`, McNemar `p = 0.00195`, **10 wins / 0 losses**;
  co-primary `F1` **31.33% vs 0.00%** (`p = 0.00097`).
- Against the arm it replaces (`#5002`, `a7ae510`) it is **non-inferior** and cheaper: `+20.69pp` recall (n=29, NI
  `p = 0.00236`) at **$2.92 vs $3.63** metered API per PR (**−19.5%**, `p = 0.00178`, cheaper on **22 of 29**),
  and **$7.70 vs $26.30 per real blocker**.
- **The caveat travels with the result and costs it nothing:** false blockers rose to **0.63/PR** against
  **0.20/PR** (`+0.41`, `p = 0.0467`); **19** of its 30 emitted blocking findings matched no ground-truth blocker,
  while all **30 of 30** pointed at a real on-disk file and line (`0` invalid-anchor speculation).
- **Verdict: Row 1, KEEP AND PUBLISH CONTEXT-BILL.** `gstack` **#5112** (`2026-12-06T00:12:40Z`) then put the counted
  row into the user-facing `docs/context-bill.md`.
- Same window, the other lab published the complement: `g-harness-evals` **#38** (`2026-12-06T15:40:51Z`) finishes
  `owner-identity-b2` with **20 of 22 preregistered claims rejected** and one **KEEP** — an **owner card** naming the
  owner in the agent's instructions, worth **+9.9 points** of owner recall on Opus 5.5 (Holm `p = 0.0010`) — while
  `gbrain v0.60.809.0` again does not beat plain markdown notes (`0.99%` vs `0.63%` false-owner).
- And the instrument discipline both labs now ship as code: `g-harness-evals` **#35** and `gstack-evals` **#539**
  classify every task **Regression (>=95%)** or **Capability (40-70%)** before it is funded, and refuse to compare at
  the ceiling.

Commit counts in the window (`since=2026-12-05T16:15:00Z`): `amd/gaia` 32, `gstack` 23, `gstack-evals` 12,
`inspect_ai` 12, `g-harness-evals` 9, `mattpocock/skills` 1, `cursor/plugins` 1; **zero** in `vercel-labs/skills`,
`EveryInc/compound-engineering-plugin`, `addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers`,
`kunchenguid/no-mistakes`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`,
`asmartbear/asb-skills`, `ai-evals-course/evals-skills`.

## 1. The 30-PR confirmation: KEEP, and the difference from yesterday was the instrument

`05` §1 recorded the strongest positive harness effect this queue has seen (gstack `/review` at **+13.5** points on
Opus 5.5) published as **INCONCLUSIVE** because its false-alarm check needed 40 clean control PRs and **25 of 48**
"clean" PRs turned out to contain real, test-proven bugs. Today's result is the same question asked with the control
that was available.

| | `05` #23 (review-proven bugs) | today `#535` (held-out confirmation) |
|---|---|---|
| corpus | 141 merged-then-fixed PRs | **30 sealed held-out gstack PRs** |
| control | 48 "clean" PRs, assumed clean | **two-pass plain Opus 5.5** (`none-2x`) on the same PRs |
| grader | model panel (GPT-6.2 Astra, Opus 5.5, Grok 4.7) checking a judge | `review-units-grader-v2.ts`, **6 deterministic modes**, `--line-window 25`, **zero LLM judge calls** |
| checks | kappa 0.85 on 297 blind labels | **150 arm-unit cells, 0 discrepancies** against direct `score()` imports |
| verdict | INCONCLUSIVE, all three arms | **Row 1 KEEP** |

- **The instrument is the finding.** A judge made a large effect unreadable because the control could not carry the
  check; a deterministic grader on a matched plain arm read the same quality question cleanly. The cost of that
  choice is visible too: the deterministic grader can only score location and precision, so the caveat is precision
  (**36.7%** Kuhn micro precision, **63.3%** false-blocker rate).
- **Integrity was gated before the decision table, in order.** `119/120` raw sessions completed; `0` missing or
  malformed parses, `0` allowance or cap stops, `4,970` proxy requests all `claude-opus-5-5`, `4,815` audited tool
  calls with **0** unauthorized reads and **0** repo instruction loads (`CLAUDE.md`/`AGENTS.md`/`.claude/`).
- **A leak was found, disclosed before paid session 1, and then tested rather than argued away.** `--strip-arm-bundles`
  retained **358** runtime files, and because the task corpus is `garrytan/gstack` PRs (excluding `review/**`),
  **24 of 30** units overlapped a retained runtime path and **19 of 30** a ground-truth blocker file. The pre-session
  audit ran at `$0.00` spent; the report then splits the effect by overlap (**11 of 30** zero-overlap units still at
  **+36.36pp** vs `none-2x`, `p = 0.125` — underpowered but same direction).
- **The right-sizing that came with it is the other measured claim:** specialist dispatches fell **36.0%**
  (`110` vs `172`, `3.67` vs `5.73` per PR) while recall rose — **5x** on `<=300L` diffs (`33.33%` vs `6.67%`) at
  **−18.6%** cost, and `33.33%` vs `21.43%` on `>300L` at **−21.6%**. Fewer agents, better answer, less money.

**Does it apply here?** Yes, and as a *shape* rather than a skill: our gate has one instrument and no matched
control arm. The transferable sequence is **matched plain arm -> deterministic grader -> integrity gate -> decision
table, in that order**, which is what makes a positive readable. **Files**: `docs/EVAL-CELL.md` (new; `05` item 4
already proposed it) — its header gains "what is the matched plain arm" beside "what is the judge". **Instrument**:
none runnable here (paid sessions, Docker, VMs). **Cost**: zero to copy the rule; ~15 min for the header.

## 2. The counted row is now on the page users read, and the bill is smaller than ours

`gstack` **#5112** (`2026-12-06T00:12:40Z`) publishes the confirmed held-out row into `docs/context-bill.md`. The page
today gives the passive surface as **64** shipped top-level skills at **34.2 KB (~8,770 tok)**, of which **54** are
opt-in at **25.6 KB**, and a full-union column where one skill (`/design-review`) reaches **75.9 KB (~18,458 tok)**
and `/gstack-ship` **~90,968 tok**.

Our comparable numbers, measured today (§9): **61** vendored `SKILL.md` with **20,836** characters of descriptions,
plus `AGENTS.md` **33,237 bytes / 478 lines** = **54,073 bytes** of always-loaded-plus-routing surface against their
**34.2 KB** whole catalog — **1.58x** the size, for 61 skills of which 60 do not fire on their own (`18`-`22`).
The two columns are not the same measurement (theirs counts each entry's shipped code and docs; ours counts
descriptions plus the instruction file), so the ratio is indicative rather than exact — the exact parts are the byte
totals on both sides.

**Does it apply here?** It is a comparison we lose and can act on: the description cap ratchet (`05` item 7, **51 of
61** over 160 chars) and an `AGENTS.md` cut are the two levers the page makes legible. **Files**:
`tools/check-skills-spec.py` (a `--max-description` warning), `C:/Users/kevin/.omp/agent/AGENTS.md` (other repo — a
row, not an edit). **Instrument**: the checker already prints the distribution; nothing compares it to a budget.
**Cost**: ~1 h for the cap, ~30 min to measure `AGENTS.md`'s per-section cost against `omp`'s session JSONL.

## 3. Regression versus capability: the lab turned `04`'s "do not fund the ceiling" rule into a schema

`g-harness-evals` **#35** (`2026-12-06T06:04:02Z`) and `gstack-evals` **#539** (`2026-12-06T05:58:17Z`) landed the
same classifier hours apart:

- **Lane classifier, schema-validated:** every task is **Regression (>=95% pass)** or **Capability (40-70%)**;
  `--fail-on-regression` gates CI on **>2pp** or **>20%** moves, and "sealed/heldout manifest refusal" stops a task
  being used after the bank it belongs to is spent.
- **`pass^3` reliability** beside `pass@1`, so a flaky solve is not counted as a solve, plus per-slice capability x
  cost x latency matrices.
- **Lane graduation:** a task that climbs past 95% stops being evidence of capability and becomes a regression
  check; a task that saturates (plain arm at the ceiling) is refused before funding — exactly `04` §1's "score the
  plain arm first and do not fund a comparison at the ceiling", now a field rather than a habit.
- **The Stage-0 harness that verifies the grader is keyless:** `gstack-evals` **#542** (`09:34:11Z`) adds
  `quick/eos-stage0/` — **30 deterministic tasks** across five multi-session suites (`e1-decision-reversal`,
  `e2-evidence-drift`, `e3-cross-host-handoff`, `e4-async-steering`, `e5-worktree-collision`), candidate-side
  **blinding** checks, **naive-vs-gold grader contrast**, five single-knob helpers, and `--dry-run` caps of
  **$25/suite, $125 total**. Its own tests prove the grader separates a naive arm from a gold arm before any API
  spend.

**Does it apply here?** Yes, twice, and both are uncomfortable. **First**: our spec check passes **61 of 61** on this
tree — by the classifier that is a **regression** lane, and the only capability evidence we own is
`tools/fixtures/bad-skills/` (**1** known-bad case, 3 arms). A new check earns nothing until it has both a
known-bad and a known-good case. **Second**: `e2-evidence-drift` names the defect our handoff has carried for three
days (§9). **Files**: `tools/protocol-check.ps1` (the clean fixture beside the bad one); `docs/EVAL-CELL.md` (new).
**Instrument**: `-Repo` an empty dir and a hand-verified clean tree must exit **non-zero** and **0** respectively;
today both exit **0**. **Cost**: ~1 h.

## 4. The owner card: a short instruction file that names a thing, measured as the only component that moved

`g-harness-evals` **#38** (`2026-12-06T15:40:51Z`) publishes `owner-identity-b2-2026-12`: **2,297** of 2,304 planned
harness trials scored (3 excluded, 4 unstarted) plus **228** standalone importer tries, on a sealed bank whose
**opening budget was 1 and is now spent**.

| arm | what it is | false-owner rate | owner recall |
|---|---|---:|---|
| `N` | plain markdown notes, one file per person, **+ owner card** | **0.63%** (19/3,017) | 70.2–80.2% |
| `G` | `gbrain v0.60.809.0`, **+ owner card** | 0.99% (30/3,034) | 69.5–77.0% |
| `B` | `gbrain`, **no card** | 0.76% (23/3,042) | 49.6–76.7% |
| `P` | gbrain's importer, **no agent** | 0.00% (0/900) | **3.8%** (9/234) |

- **The one KEEP is the card.** Removing it cut Opus 5.5 owner recall by **9.9 points** (**Holm p = 0.0010**,
  detectable difference 6), driven by Claude Code (**+27.3**, 49.6% -> 77.0%); Sol moved the same way (**−5.0**,
  raw `p = 0.042`) but did not survive the Holm family (**p = 0.34**).
- **The memory layer loses to notes, third time in this queue.** **20 of 22** claims rejected; gbrain is held at
  **CUT-CANDIDATE** for owner attribution; on Sol it *trails* notes on recall (**69.5%** vs **79.4%**).
- **The agent in front of the importer is worth 62 points of recall.** Row `P` is perfect on false-owner and
  useless on recall (**3.8%**), i.e. the safety gate that makes it seem fine is the gate it passes by filing nothing.
- **Both arms miss facts spoken under a generic label** ("Speaker 2"): recall **0.0–5.6%**. The finding is scoped to
  named owners, which is the honest boundary of the claim.

**Does it apply here?** The card is the same artefact our `AGENTS.md` is, at 1/1000th the size, and it is the only
component in this eval with a measured effect — a **few lines that name a thing** beat a memory system. Our
`AGENTS.md` is 478 lines / 33,237 bytes with no measurement behind any line, and `28` already measured the shape
that *fails*: a rule with no approval step was applied **0 of 6** times. The cheap experiment this licenses is an
owner-card-shaped section (a handful of lines: what is on this box, who owns which tree, what to read first) rather
than another 400-line block. **Files**: `C:/Users/kevin/.omp/agent/AGENTS.md` (**other repo — a row**).
**Instrument**: the `28` instrument already exists (does a fresh session quote the section's first line).
**Cost**: ~20 min to draft, one paid session pair to test.

## 5. Two absent-thing bugs in the eval runner, and a PR template an agent read as permission

- **`inspect_ai` #7018** (`2026-12-06T16:14:37Z`, the last commit in the window): with `fail_on_error=0`, an eval with
  **no sample errors** ended with status `error` and no `log.error`, and `eval_set()` retried it and reported
  failure. The mechanism is one comparison — *"The end-of-run check compared `0 >= 0 * total`"* — so a zero threshold
  is read as "the limit is already reached". Fixed to behave like `True`, with 4 new cases that fail on `main`.
  It also leaves a **named** known-bad alone rather than widening the fix: an empty `SampleSource` with a fractional
  threshold still ends as `error` with no sample errors, filed as a separate issue.
- **`inspect_ai` #6995** (`15:04:32Z`): the PR template's *"If you ran nothing"* escape hatch was removed — *"An
  agent read that path as permission to submit untested work"* — leaving the sentence *"A test that skipped did not
  run. Say so rather than counting it."* beside a new requirement to name the covering tests and their results. The
  change is documentation only, and it says so.

**Does it apply here?** Both are our shape. The zero-threshold bug is the arithmetic twin of `15`'s absence-pass: a
threshold that can be satisfied by nothing. The template sentence is the third instance this week of an artefact
whose *permission* reading beat its intended one (`03` §2's CUT-CANDIDATE hook, `04` §2's untruncated arg list, now
this). **Files**: `tools/protocol-check.ps1` (no zero-comparison today — `grep` for `-ge 0|-gt 0` finds only the
six `Count -gt 0` guards whose `else` is the absent branch at `:16`); the *rule* belongs in `13`'s evidence gate.
**Instrument**: the empty-repo run below is the zero-threshold case, and it exits **0**. **Cost**: ~10 min to record,
and it is item 3 on the shortlist.

## 6. `#5122`: an append-only decision log a fresh clone can read, without merge conflicts

`gstack` **#5122** (`2026-12-06T12:41:47Z`) adds an opt-in repo-committed `.gstack/decisions.jsonl` with three
mechanical guarantees rather than conventions:

- **Merge-conflict-free by driver, not by discipline:** `merge=jsonl-append` is verified with `git check-attr`, the
  driver is `bin/gstack-jsonl-merge`, and writes serialize through an `O_EXCL` lock in `.git`.
- **Append-only is checked, not promised:** `--check-append-only [--base <ref>]` verifies every historical non-empty
  line remains verbatim **and in order**, validates each new line (canonical UTC `ts`, depth-bounded traversal, no
  blank lines, no duplicate ids) and screens raw and decoded values for secrets and injection — with diagnostics that
  never echo the invalid value.
- **A fresh clone reads it, and origin is labelled:** `gstack-decision-search --repo` merges repo events with local
  state and tags repo rows `[repo]`, while local decisions and redactions stay authoritative.

Two smaller ones from the same day: **#5121** (`12:05:01Z`) runs diffs under **100** changed lines with no high-risk
trigger as a **single inline pass**, dispatching **0** specialists (a 25-line fix previously spawned Testing + State
Machines + Edge-Case Audit), with `--deep` to override; and **#5120** (`11:34:20Z`) fixes a shared skill-load preamble
being **re-emitted on every skill load** in long sessions (a single-hash overwrite; now up to 64 hashes per session).

**Does it apply here?** Our ledger avoided `#5122`'s problem by construction — one file per row under
`iimage/docs/rows/` (**177+** files, status written only by `plan-state.ts`) — which costs a directory walk and buys
the same guarantee. What we do **not** have is the append-only *check*: a merge that reorders or edits a row file is
caught by nothing. **Files**: `C:/Users/kevin/iimage/scripts/plan-state.ts` (**other repo — a row**).
**Instrument**: `git log -p --follow` over one row file is the check `--check-append-only` mechanises; ~15 min of
`git` to see whether any row was rewritten in place. **Cost**: ~30 min.

## 7. `#5117`: two skill packs installed side by side, and a contract test that they stay apart

`gstack` **#5117** (`2026-12-06T05:34:23Z`) adds `test/gskills-coexistence-contract.test.ts` — offline and
opt-in-live — asserting that a second pack installed beside Core-10 does not collide: manifest acyclicity, `./setup`
and `installs.tsv` **ownership isolation**, a **single** `UserPromptSubmit` router owner (`skill_routing` still off by
default), Codex 0.170+ `hooks.json` schema safety with trust-index preservation, and guard isolation. It is a
**test-only** change; `6 pass, 3 skip, 0 fail` offline and `9 pass` against the pinned tarball.

**Does it apply here?** We run exactly that configuration and have no such test — and today's census found the
collision it exists to prevent: **61** `SKILL.md`, **60** unique `name:`, with
`test-driven-development` defined twice —
`agent-skills/skills/test-driven-development/SKILL.md` (**265**-char description, "red-green-refactor") and
`superpowers/skills/test-driven-development/SKILL.md` (**79**-char description) — from a pack we deliberately leave
**unregistered**. Both pass the spec checker (each matches its own directory), and nothing records which one a
`skill://test-driven-development` handle resolves to. **Files**: `tools/check-skills-spec.py` (a cross-pack duplicate
`name` check, and a registered/unregistered split), `SOURCES.md`'s surface row. **Instrument**: the checker already
parses every `name:`; it never compares them across packs. **Cost**: ~20 min to add, ~5 min to record the
resolution order.

## 8. `#1562`: a frontmatter checker that only worked on Linux — checked against ours, clean

`mattpocock/skills` **#1562** (`2026-12-06T13:30:00Z`, two lines) fixes `npm run check-frontmatter` failing with
`ENOENT` on Windows: the script built the repo root from `new URL("..", import.meta.url).pathname`, which yields
`/C:/...` on Windows. The report also says what was left out on purpose: **no Windows CI job** — so the fix is not
covered by anything that would catch its regression.

**Does it apply here?** Checked rather than assumed: `python C:/Users/kevin/harness-lab/tools/check-skills-spec.py
--root C:/Users/kevin/.omp/vendor/superpowers --json` run **from `%TEMP%`** exits **0** with
`{"checked": 15, "roots": 1, "errors": 0, "warnings": 2}` — path-independent, so this gap is not ours. What *is*
ours is the second half: our gate borrows `image-models-20261020\.venv\Scripts\python.exe`
(`tools/protocol-check.ps1:38`, `04` item 2), so the checker runs on an interpreter this repository does not own and
does not pin. **Files**: `tools/protocol-check.ps1`. **Instrument**: run the gate after the borrowed venv is removed
— it `Fail`s, which is correct, and the cost is that the gate is only as available as another project.
**Cost**: ~15 min to vendor a pinned interpreter.

## 9. Measured here today: the gate is still red on this repo and still green on an empty one, and the handoff's claims are false for a third day

Run in-window, on our own surfaces only. `iimage` was read, never written.

- **The gate is red here, correctly**: `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt`,
  `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`, `protocol: 2 failure(s)`, exit **1** (captured
  without a pipe, because `| tail` returns the pipe's status).
- **`-Repo <empty %TEMP% dir>` prints three `ok` absence lines and `protocol: all checks passed`, exit 0** —
  **twenty-first** day of `15`'s finding, file unmoved. Same day, `inspect_ai` shipped the arithmetic twin (§5).
- **The waiver list is still entirely stale**: `note spec-baseline.txt has 2 entries that no longer reproduce`, both
  fixed in the vendor tree on 2026-12-04, and nothing acts on the note (`05` item 1, unfixed).
- **Spec census unchanged**: **61** files, descriptions **20,836** chars total, median **289**, max **1,017**
  (`claude-api`), **51** over 160, **8** over 500, **0** over 1,024; **0** `triggers:`, **0** `REQUIRED`; one
  duplicate `name:` (§7). Checker: `61 checked, 0 error(s) all accepted, 3 warning(s)`; the bad-skills fixture is
  still rejected.
- **Pins re-verified with `cd` + `git rev-parse`**: `agent-skills 1401c8b8` and `superpowers 8ca22dba` clean;
  `anthropic-skills 867f478a`, `ahead 1, behind 8` — the local spec-fix commit is still the tree we run.
- **`omp --version` is `omp/19.4.6`** (19.4.4 on `05`). `~/.omp/agent` still has **no** `hooks/` and **no**
  `extensions/`: zero of each. `AGENTS.md` **478 lines / 33,237 bytes**, unchanged.
- **`iimage`, read only**: head `dfa4004` (2026-12-05T16:04−08:00) *"nightly: the pending counter's timestamp has a
  space, and the pattern required one token"*; `Cargo.toml` **0.219.0**; `docs/PLAN.json` **178** tasks, **174**
  `done`, **3** `blocked`, **1** `pending`, **46** `verified_commit`, **83** with `minutes`; `logs/` **191**
  `plan-*.log`, **63** with `TIMEOUT:`; `docs/RESUME.md` **858,089 B / 11,068 lines**. Its newest section (headed
  2026-12-03) still says **"master `0.212.0`, 0 pending, 0 blocked"** — false on all three counters today
  (**0.219.0**, **1** pending, **3** blocked). Third consecutive day (`05` §7, `04`).

## 10. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | Delete the 2 `spec-baseline.txt` entries that no longer reproduce — the gate prints the note and nobody acts, **second day** (§9) | `tools/spec-baseline.txt` | the gate's own note must disappear | ~5 min |
| 2 | Make the gate able to fail on a *present-but-clean* tree as well as a broken one: a known-good fixture beside `bad-skills/` (§3) | `tools/protocol-check.ps1` | exit **0** **and** `errors=[]` on a hand-verified clean tree; today only the bad case is proven | ~1 h |
| 3 | Absence must fail: empty repo **and** empty `notes/` both print green (§9, twenty-first day; `inspect_ai` #7018 is the arithmetic twin, §5) | `tools/protocol-check.ps1` | `-Repo <%TEMP% empty>` must exit non-zero; it exits **0** today | ~1 h |
| 4 | One `name:` is defined by two packs and nothing records which wins (`test-driven-development`, 265 vs 79 chars) (§7) | `tools/check-skills-spec.py` | cross-pack duplicate `name` check over the 61 files | ~20 min |
| 5 | A handoff's claimed state is checked before it is trusted — **0.212.0 / 0 pending / 0 blocked** against **0.219.0 / 1 / 3**, third day (§9) | `iimage/docs/RESUME.md` (**other repo — a row**) | `$0` diff of version and counters against `Cargo.toml` / `PLAN.json` | ~15 min |
| 6 | A description cap ratchet: **51 of 61** over 160 chars, and our always-loaded-plus-routing surface is **54,073 B** against gstack's whole **34.2 KB** catalog (§2) | `tools/check-skills-spec.py` (`--max-description`) | run with the cap; median **289**, max **1,017** | ~1 h |
| 7 | The gate's interpreter is borrowed from another project and unpinned (`:38`) (§8) | `tools/protocol-check.ps1` | remove the borrowed venv: the gate `Fail`s — correct, and unavailable | ~15 min |

Item 1 is free and the gate says so on every run. Items 2 and 3 are the same defect family from two sides — a check
that cannot fail and a check that cannot see — and `#35`'s regression/capability classifier is the vocabulary that
names why: **61 of 61** passing is a regression lane, and the only capability evidence in the repository is one
fixture. 4 is a collision we run today, measured, with two different bodies under one handle. 5 is bookkeeping that
has now been false for three days. 6 and 7 are cost and availability: 6 is 54 KB of passive surface, 7 is a gate
whose runnability belongs to `image-models-20261020`.

Carried and not dropped: the malformed-frontmatter fixture (`03` item 3), the allowlist-expiry rule (`03` item 6 —
still only a `note`), the per-skill description cap's CI form (4's sibling), and `04` §2's four-field timeout census
in `iimage`'s 191 logs (**63** with `TIMEOUT:`).

## 11. Checked and nothing moved

- **Zero commits in the window**: `vercel-labs/skills` (release still **v1.10.1**, `2026-12-04T03:27:48Z`, pushed
  2026-12-06T01:54Z with no new commit), `EveryInc/compound-engineering-plugin` (still **v3.40.0**),
  `addyosmani/agent-skills` (release **0.6.19**, 2026-12-03), `anthropics/skills` (2026-12-04T17:29Z),
  `obra/superpowers` (2026-11-28), `kunchenguid/no-mistakes` (release v1.111.0, pushed 2026-12-05T06:22Z),
  `agenthooksprotocol/agent-hooks-protocol` (none since 2026-11-22), `dsifry/harnesseval` (2026-10-27),
  `asmartbear/asb-skills` (2026-10-22), `ai-evals-course/evals-skills` (2026-10-24).
- **`cursor/plugins` 1 commit, catalogue only**: **#1438** (`2026-12-05T22:25:55Z`) adds **62** hosted MCP plugins in
  one batch, each `.cursor-plugin/plugin.json` + `mcp.json` (`type: http`) + README/CHANGELOG/LICENSE/logo, every
  server OAuth-DCR so **no API key or client id** ships. This follows 12 in #1435, which follows #1214/#1213 on
  `12`. Plugin model unchanged; standing question 1 unchanged — a marketplace that is now mostly MCP endpoints.
- **`inspect_ai` 12 commits, no release** (newest still **0.3.295**, `2026-12-04T17:22:38Z`): §5's #7018 and #6995
  are the two with a rule in them; the rest are correctness fixes (#7020 scorer returning `None` raised
  `IndexError`; #7019 the approval panel moving focus to Approve; #7025 `inspect score <bare name>` suggesting the
  filesystem root; #7011 a `min` epoch reducer; #6961 `answer("line")` stalling on trailing whitespace).
- **`amd/gaia` 32 commits, v0.27.2 still** (`2026-12-05T03:59:13Z`): **#9925** makes the MCPAgent Test Summary
  fail when its OS test matrix fails (*"can report success even when both OS test jobs fail"*) — the third day of the
  green-summary-over-red-child shape (`#9904` did the same for another workflow); **#9814** suggests **skill
  corrections while idle** and gates every one behind a person approving the exact change on a card, learning **off
  by default** (the `28` approval-step shape, shipped); **#9865** stops pointing Windows models at `tail`, `head` and
  `pandas` *"they don't have"* — a prompt that assumes a POSIX box; #9857 keeps scratch in the chat's folder so a
  "no" does not end the task. No title names a dated harness-improvement claim.
- **`agentskills.io` specification**: re-fetched, text unchanged — `description` *"Max 1024 characters"*,
  `name` *"1-64 characters"* (the page also states *"1-1024 characters"* in its prose table), `compatibility`
  *"Max 500 characters"*, **no** `triggers:` key.
- **`gstack` 23 commits, v1.109.0.0 published** (`2026-12-06T02:25:59Z`): §1-§7 above (#5112, #5122, #5121, #5117,
  #5120, #5110 replacing the last adversarial runtime strings with a **30/30** cross-model no-loss replay, #5109
  context-checkpoint decision preservation, #5107 review plans on repositories with hundreds of thousands of
  excluded files, #5104 pinned version files in `/land-and-deploy`).
- **`gstack-evals` 12 commits**: §1's #535, §3's #542 and #539, plus **#540** (`07:06:29Z`) which publishes a
  **twelve-event** live leak-gate trial and hardens redirect rejection, cassette scrubbing and opaque solver ids —
  `Epochal Time Portal` passed every preregistered leak and recall gate and **Exa "leaked on every event"** (a
  supplier's date filter, not our surface); #538/#541 sandbox git hygiene and a bounded single-knob hill-climber;
  #536 weekly Sol caps and SSE error billing.
- **`g-harness-evals` 9 commits**: §4's #38, §3's #35, plus **#33** (`2026-12-05T22:28:24Z`) publishing
  `always-on-week-qm-2026-12` — QM lifted cross-conversation DM memory recall from **2%** (3/120) to **17%**
  (20/120, paired **+14.17 [+5.00, +24.17]**) with **0 of 28** relay leaks and **0 of 2,781** metadata leaks; #36
  hardened the git/clock sandbox hygiene for the Core-10 setup; #31/#37 sealed-export aggregates and gitleaks scope.

## 12. People

Two rows read: **Simon Willison** (read, moved, no instrument) and **Teresa Torres** (checked, nothing in window).

**Simon Willison — read; the row's question ("any new instrument?") is answered no.** The newest entry is
*"Datasette Agent — an AI assistant for analyzing data in SQLite (Datasette Advent Day 4)"* (`2026-12-05T23:57:34Z`,
in window): a link post with a video, no number, no control, no test — the harness content is a product demo
(`agent.datasette.io`, GitHub sign-in *"purely to discourage abuse"*). The other in-window items are
`datasette-llm 0.2a0` and two quote posts. The instrument he published this queue still uses is `smevals`'
vocabulary (`06`); nothing new. **What it would change here**: nothing today.

**Teresa Torres — checked; nothing moved in the window.** `producttalk.org`'s feed's newest item is *"Clarity — All
Things Product Podcast with Teresa Torres & Petra Wille"* (`2026-12-01T14:00Z`), before the window opens, and the
archive back to `2026-11-11` is conference notes and that podcast series. Her last in-queue finding stands
(`19`: a four-exercise review shipped as a plugin, a process shipped rather than an assumption tested, with the one
transferable sentence that the model *"suggested that I use my existing fitness-check-in skill"*). The row's
question — how does she test assumptions cheaply — is still answered only by the `06` reading (four eval types, one
of which we lack: an eval on the implicit feedback our usage log holds).

**Checked, nothing in window** (each read to establish the negative rather than inherited from `05`):
`martinfowler.com` (feed `updated` still `2026-12-05T20:10+05:30`, "Fragments: December 5"), `ampcode.com/news.rss`
(newest three 2026-12-02/03), `thorstenball.com` (about page, no dated post), `itamargilad.com/feed`
(newest 2026-11-17), `newsletter.pragmaticengineer.com/feed` (newest 2026-12-03), `tidyfirst.substack.com`
(checked on `05`, newest 2026-12-04T14:14Z).

Token figures are approximate (chars/4) and are labelled as such wherever they appear; byte and char counts are exact.
