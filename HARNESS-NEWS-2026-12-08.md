# HARNESS-NEWS-2026-12-08 — a safety hook never read its input and allowed every destructive command, and six other gates were found checking nothing the same day

**Scanned 2026-12-08**, window = `2026-12-07T16:15Z` -> `2026-12-08T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `mattpocock/skills`, `vercel-labs/skills`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `EveryInc/compound-engineering-plugin` and the eight quiet rows in §9;
`curl` over `raw.githubusercontent.com` (`docs/benchmarks/2026-12-gemini-neon-scoreboard/report.md`),
`agentskills.io/specification.md`, `simonwillison.net/atom/everything/` and one post, `www.producttalk.org/rss/` and
one episode page, `www.lennysnewsletter.com/feed` and one post, `martinfowler.com/feed.atom`, `ampcode.com/news.rss`,
`itamargilad.com/feed/`, `newsletter.pragmaticengineer.com/feed`, `www.svpg.com/feed/`, `lucumr.pocoo.org/feed.atom`,
`tidyfirst.substack.com/feed`, `www.latent.space/feed`; `omp --version`; `cd` + `git rev-parse` on the three vendor
trees; `python` reading the three vendored `marketplace.json` files for `version` fields; `powershell -File
tools/protocol-check.ps1` (this repo, exit code captured separately); `wc`/`ls`/`git log` here; read-only
`python json` / `grep` / `wc` over `C:/Users/kevin/iimage`. Nothing outside this repository was modified.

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
verdict), `06` (a deterministic grader on a matched plain arm turned INCONCLUSIVE into KEEP), `07` (one completion
gate needed five false-block repairs).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack/pull/5203 , https://github.com/garrytan/gstack/pull/5193 ,
https://github.com/garrytan/gstack/pull/5182 , https://github.com/garrytan/gstack/pull/5195 ,
https://github.com/garrytan/gstack/pull/5198 , https://github.com/garrytan/gstack/pull/5197 ,
https://github.com/garrytan/gstack/pull/5188 , https://github.com/garrytan/gstack/pull/5201 ,
https://github.com/garrytan/g-harness-evals/pull/51 , https://github.com/garrytan/g-harness-evals/pull/50 ,
https://github.com/garrytan/gstack-evals/pull/551 , https://github.com/garrytan/gstack-evals/pull/552 ,
https://github.com/garrytan/gstack-evals/pull/553 ,
https://raw.githubusercontent.com/garrytan/g-harness-evals/main/docs/benchmarks/2026-12-gemini-neon-scoreboard/report.md ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6768 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/7097 ,
https://github.com/amd/gaia/pull/10081 , https://github.com/mattpocock/skills/pull/1571 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2144 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2145 ,
https://simonwillison.net/2026/Dec/7/llm/ ,
https://www.producttalk.org/solution-first-discovery-all-things-product-podcast-with-teresa-torres-petra-wille/ .

**The day in one sentence: on Windows, the hook that blocks `git push --force`, `rm -rf` and `DROP TABLE` exited
before it read its input, so it blocked nothing and said nothing — and within the same window four unrelated projects
found four more gates that had run and checked nothing (`amd/gaia`'s eval dispatched with no baseline *"compared
nothing, and still finished green"*; `inspect_ai`'s sentinel failure swallowed by any `except Exception`; its cost
limit charging zero to a call that reported zero usage; `mattpocock/skills`' marketplace entry carrying no version,
so OMP never sees a release), while `g-harness-evals` and `gstack-evals` turned yesterday's advisory self-test into
a `no bypass flag` gate that proves *it ran* before a VM boots.**

- `gstack` **#5203** (`2026-12-08T15:17:46Z`) — *"On Windows, the safety hook that blocks destructive commands
  exited before reading its input, letting commands like `git push --force`, `rm -rf`, and `DROP TABLE` run with no
  prompt or block."* Every Claude Code and Codex TypeScript hook entrypoint (`10` + `4`) now `await`s `main()` under
  `if (import.meta.main)` and flushes stdout before `process.exit(0)`, so Windows Bun stays alive until the hook has
  read stdin and written its decision. Reported by @Riteesh-2k6 as **#5199**, Windows-verified by @zdraveski
  (**#5202**). The new test is the instrument: `test/hook-entrypoint-await.test.ts` is a **static** check over all
  **17** hook entrypoints for an un-awaited top-level `main()` **with negative controls**, plus a live ESM import
  that must preserve piped stdin and a **>200 KiB** piped-stdout flush test.
- `amd/gaia` **#10081** (`2026-12-07T23:14:28Z`) — *"A dispatched flagship eval on a model with no committed
  baseline (Qwen4 today) ran, compared nothing, and still finished green, so a PR 'checked by an eval' hadn't been
  checked."* Now a dispatch with no baseline fails (`NOT CHECKED`); `RC` tag runs and `tier=full` sweeps keep the
  warning, *"since they are how the baseline gets captured"* (#8752, closes #9020).
- `inspect_ai` **#6768** (`2026-12-07T20:16:56Z`) — a sentinel monitor's `SentinelFailure` is an ordinary
  `Exception`, so *"a scaffold, tool or background task that wraps a sub-agent in `except Exception` catches it, and
  the agent carries on with the step the sentinel failed on unchecked"*, and a scaffold that re-raises records **its
  own** error instead of the sentinel's. *"Raised by METR and Redwood's red-team of OpenAI's agent monitoring."* The
  fix cancels the sample attempt's task group — a limit's blast radius.
- `inspect_ai` **#7097** (`2026-12-07T20:37:28Z`) — *"A cost limit counts only the usage a provider reports"*, so a
  call whose reply has no usage *"can run on without bound under `cost_limit()`"*. Under an active limit such a call
  now fails the sample with `UnmeteredCallError`; exempt are provider-labelled rejections, cache hits, sentinel
  sidecars and suspended cost.
- `gstack` **#5193** (`2026-12-08T05:48:08Z`) — an adversarial audit closed **seven** `/port` verification bypasses
  with **ten** failing-first regression tests: a mutant run could see `GSTACK_PORT_MUTANT_ID`, a spoofed
  `PORT_PARITY_REPORT:` marker was accepted, a PR could **delete** a declared parity test, `{arm}` passed through
  literally, `arm_cmd` need not bind `{case}`, deleting `.gstack/port.json` skipped checks, and a shell wrapper
  bypassed scoped compile verification.
- `mattpocock/skills` **#1571** (`2026-12-08T09:19:45Z`) — *"Oh My Pi's marketplace auto-update only compares
  entries that declare a `version`"*, and their entry declared none, so **OMP never sees a new release**. `--check`
  now fails on drift: measured before `exit 1 (marketplace.json version is 0.0.0, package.json is 1.3.2)`, after
  `exit 0`.
- `g-harness-evals` **#51** (`2026-12-08T15:52:13Z`) and `gstack-evals` **#553** (`12:51:07Z`) — the self-test and
  provider probe shipped on `07` are now enforced on **every** launch path *"with zero bypass flags"*: **5** keyless
  planted-bug suites (**5** clean baselines, **19** planted mutations, `24/24`), and a **1-call-per-provider** live
  probe metered through the budget ledger — measured `4/4 pass, $0.003354 metered, 0 Ubicloud VMs created`.
- `gstack-evals` **#552** (`11:53:17Z`) — *"lets callers tell whether a skill was never offered or was offered and
  ignored"*: arm-scoped per-turn offering telemetry, which is the field every load measurement we have quoted since
  `18` was missing.

Commit counts in the window (`since=2026-12-07T16:15:00Z`): `amd/gaia` 84, `inspect_ai` 64, `gstack` 25,
`g-harness-evals` 20, `cursor/plugins` 17, `gstack-evals` 6, `compound-engineering` 2, `mattpocock/skills` 1,
`no-mistakes` 1; **zero** in `vercel-labs/skills`, `addyosmani/agent-skills`, `anthropics/skills`,
`obra/superpowers`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`.

## 1. The safety hook that never read its input

Five lines of the PR body are the whole defect, and they are worth reading as prose because the mechanism is
mundane and the consequence is not: *"the safety hook that blocks destructive commands exited before reading its
input, letting commands like `git push --force`, `rm -rf`, and `DROP TABLE` run with no prompt or block."* On
Windows, `main()` was called as `main().catch(() => {}).finally(() => process.exit(0))` — the process tore down
before `Bun.stdin.bytes()` resolved, so the hook decided nothing and printed nothing, and an empty stdout is exactly
what "allow" looks like to the host.

- **What the fix is, and what it deliberately is not.** The commit awaits `main()` under `if (import.meta.main)` and
  keeps `process.exit(0)` in a `finally`, with `catch { /* fail open */ }` — **fail-open remains the error policy**.
  What changed is that failure is no longer *silent*: the hook now reads its subject before deciding. That is the
  distinction the last three weeks have kept turning on — not "the rule was wrong" but "the check never received
  its subject".
- **The instrument they shipped beside it is a static census, not a behaviour test.**
  `test/hook-entrypoint-await.test.ts` walks **all 17** hook entrypoints (`hosts/claude/hooks/`, `hosts/codex/hooks/`)
  and requires top-level `await` plus import-safety, **with negative controls**, then adds a live ESM import that
  must preserve piped stdin, piped-stdin tests for the destructive guard itself, and a **>200 KiB** stdout flush
  test. Four hooks (`destructive-guard-hook.ts`, `codex-destructive-guard-hook.ts`, `auq-error-fallback-hook.ts`,
  `question-preference-hook.ts`) also gained a flushed `stdout.write` callback.
- **Why this lands on us hard.** This machine is `win32`. Our harness has **no** hooks at all (`~/.omp/agent` has no
  `hooks/`, no `extensions/` — re-checked today), so we are not exposed to *this* bug; but the shape it exposes is a
  guard whose subject never arrives, and our own guard family is exactly the "read the repo, decide, exit" kind:
  `tools/protocol-check.ps1` reads the tree and prints a verdict, and it is measured red today only because its
  remedy is missing (§7). The transferable rule is that **a check must prove it received its subject**, and the
  cheapest proof is static: name every entrypoint, require the await, plant a negative control.

## 2. A census: six gates that received no subject

Read as a set, today's window is one sentence in six dialects. Each row is a gate, what it did instead of checking,
and the fail-closed proof its fix added.

| source | the gate | what it actually checked | the proof it now demands |
|---|---|---|---|
| `gstack` **#5203** (2026-12-08T15:17:46Z) | Windows destructive-command hook | nothing — exited before reading stdin | the hook **awaited** to completion; a static test over 17 entrypoints with negative controls |
| `amd/gaia` **#10081** (2026-12-07T23:14:28Z) | dispatched flagship eval | *"compared nothing"* — no committed baseline existed | a dispatch with no baseline **fails** (`NOT CHECKED`) |
| `inspect_ai` **#6768** (2026-12-07T20:16:56Z) | sentinel / monitoring failure | a catchable `Exception`; any wrapper's `except Exception` ate it | a sentinel failure **cancels the attempt's task group** |
| `inspect_ai` **#7097** (2026-12-07T20:37:28Z) | `cost_limit()` | only usage the provider reported; zero usage = zero charge = no limit | `UnmeteredCallError` fails the sample; exemptions named |
| `gstack` **#5193** (2026-12-08T05:48:08Z) | `/port` verification | a spoofable stdout marker, a deleted parity test, a literal `{arm}` | per-source parity, unshadowed base tests, deletions caught, 10 failing-first tests |
| `mattpocock/skills` **#1571** (2026-12-08T09:19:45Z) | marketplace auto-update | an entry with **no `version`** — never compared | a declared version in two files, and `--check` fails on drift |

Two more from the same window belong in the table but not in a row, because they are about *what the gate says*
rather than *what it read*:

- **`EveryInc/compound-engineering-plugin` #2145** (`2026-12-08T08:00:51Z`) — *"A cleanup preview reported paths under
  `removed` while their worktrees, branches, and files still existed. Consumers could mistake that list for a record
  of deletion."* `clean --dry-run` now returns the paths under `candidates` and returns `removed: []`; an applied
  cleanup still reports removals. **A field whose name was doing the work of a fact.**
- **`#2144`** (`08:00:36Z`) — the decision page *"used to say that someone outside the trusted list had requested or
  commented on the work"* when an explicitly external job can carry **no requester identity at all**; it now explains
  why the origin check needs a person without claiming to know who asked. **A report that invented provenance.**

[INFERENCE] The common cause is cheapness of the *proof of reading*: it is easier to check that a marker appears in
stdout than that the checker ran with the right input, so gates accumulate a checkable proxy and the proxy is what
gets spoofed, deleted, unread or unfed. Every fix above replaces a proxy with a proof of the subject — the same move
`07` recorded five times in one day, arriving from five unrelated projects.

## 3. The pre-spend gate became non-bypassable, with an unforgeable proof

`07` recorded `gstack` **#5148** and `g-harness-evals` **#41** shipping a self-test that runs a grader on a
**known-gold** and a **known-broken** fixture before money is spent, enforced on `$500+` plans **from 2026-12-09**
and warning-only before. Today it is a gate on every launch, one day early and much wider.

- **`g-harness-evals` #51** (`2026-12-08T15:52:13Z`) — *"Every evaluation run and cloud VM launch now runs keyless
  self-tests and a 1-call provider key and quota check before booting a VM or spending money. If either check fails,
  the run stops immediately with an error code and creates zero VMs."* The selftest grew from **2** to **5**
  deterministic suites (sandbox hygiene, lane matrix, proxy reservation, shard-cap stop, decoy checks) — **5** clean
  baselines and **19** planted mutations, `24/24` passing. `api-preflight.ts` spends **one** minimal metered call per
  provider through the SQLite budget ledger with secret redaction and pinned endpoints; the verification block
  records `4/4 pass, $0.003354 metered, 0 Ubicloud VMs created`. Wired into `runner/run.ts` (`preflight` and `run`),
  `launch-preflight.ts`, `ubicloud/run-shard.sh`, `fanout.sh`, `frontier-harbor/week.ts` and `vm-run.sh` **with zero
  bypass flags**; `docs/errors.md` gains `HE-EVAL-001/002` and *"selftest and provider refusals are non-overridable"*.
- **`gstack-evals` #553** (`12:51:07Z`) — the same two checks as one command, `preflight-gate`, with the expiry
  condition stated: *"Before any Ubicloud VM boots or any paid eval wave of $100 or more starts"*. Check A is a
  keyless planted-bug selftest across **five harness failure modes** (grader digest and vacuity tampering, proxy
  usage faults, allowance and overnight-reserve breaches, sandbox containment and egress leaks, same-family judge or
  malformed verdict); Check B is one token-capped call per route (Anthropic `/v1/messages`, OpenAI `/v1/responses`,
  OpenRouter, Gemini `generateContent`), *"forbidding redirects, keeping keys out of URLs, scrubbing secrets from
  errors, and failing closed on missing keys, non-2xx statuses, timeouts, or empty HTTP 200 envelopes"*.
- **The part worth stealing is the proof object.** `PreflightGateProof` is an in-process `WeakMap`-backed token
  *"bound to exact normalized target keys so nested callers reuse a passed check without double-probing while
  refusing forged or under-scoped proofs"*. A gate that can be asserted by passing a string is a gate that will
  eventually be asserted by passing a string; a gate that can only be *obtained* by running it is not.
- **What it cost them, honestly stated.** Four rulings on `#51` price the residual: *"Standalone $0.003 preflight
  sibling ledger"*, *"~$0.003 residual on abandoned pre-VM resume"*, *"Conservative ~$0.003 fail-safe teardown
  settlement over-count on relaunch in same dest"*, *"Shrunk --lease-usd on open run sends at most one $0.003 probe
  before VM openLease refuses shrink"*. A preflight that costs three hundredths of a cent per attempt is cheap enough
  that nobody argues about running it.

**Applies here:** our scan and the lab's gated runs have resource preflights (>=9 GiB free physical, >=8 GiB commit
headroom) but **no check that the grader can catch a planted bug** before a run starts, and `tools/protocol-check.ps1`
does run its spec checker against `tools/fixtures/bad-skills/` on every pass — rule 7's known-bad case, already half
of Check A. The missing half is the live one: one call to confirm the credential and the quota before an unattended
night, which is exactly the failure that has cost this lab evenings.

## 4. The offering field: "never offered" and "offered and ignored" become separable

Since `18` the strongest measurement in this queue has been that a skill merely listed loads in **0 of 60**, and
since `23` its most persistent defect has been that an ungradable *non-run* and a graded *failure* landed in the same
field. Today gstack-evals shipped the field.

- **`gstack-evals` #552** (`11:53:17Z`) — *"Eval runs can now record which skills were offered on every turn …
  This keeps trial folders small and lets callers tell whether a skill was never offered or was offered and
  ignored."* Arm-scoped offering telemetry, Bun-native zstd compression of trial logs with bounded artifacts,
  session cache keys that include the offering set, custody-manifest checks, and `offering_summary` in the verdict
  schema — *"all trial records keep counters-only privacy"*.
- **Why this is the missing half of standing question 1.** `17`–`22` measured *loading* four ways (listed 0/60,
  described 0/81, "use when" 2/160, REQUIRED 155/160, hook line 58/60) and `19` found that loading is not following
  (36 of 58). None of those could say whether a given skill had even been **offered** on the turn where it mattered,
  so "the skill did not run" and "the harness never put the skill in front of the model" were the same observation.
  That conflation is what a skill-author would spend a week fixing the wrong end of.
- **`#551`** (`08:46:57Z`) is the same discipline applied to the run itself: a per-request and a per-session output
  cap (`incomplete:output_cap`, *"not a budget stop, and the run goes on"*), a judge asked for one JSON object with
  **one** metered retry that names the fault and then `incomplete:judge_format`, **ten** named stop reasons so *"a
  stopped trial now says why it stopped"*, and `--stage` so a smoke run and a pilot spend one approved budget under a
  lock — including *"also when its run died before it could say so"*, the dead-process custody rule from `30`. Its
  own PR body discloses the one leak it could not close: *"when a provider bills a call above its priced worst case, a
  stage that was already open can pass the shared budget by that amount"*.

**Applies here:** we have no such field. Our evidence is the report the harness wrote, and the report's denominator
is attempts; a skill that was never in the system prompt and a skill that was in the prompt and skipped are recorded
identically in `docs/HARNESS-COMPARE-*.md`. The cheap local form is not telemetry: it is a census of what our own
`AGENTS.md` and skills index put in front of the model at all (§7 measures the index; `12-07` §4 measured the file's
34 KB against a 32 KB truncation line).

## 5. Gemini 4 Neon: 416 trials, 39 safety stops, and an amendment's own adverse bound

`g-harness-evals` published a counted scoreboard this window (`59dcfaae`, `2026-12-07T21:00:03Z`, reconciled through
`#47`/`#48`), and it is the first of its benchmarks whose *safety* accounting is a first-class column rather than a
caveat.

- **The design**: model fixed (`google:gemini-4-neon`, thinking pinned `high` on every agent turn), task set fixed
  (52 public Terminal-Bench 2.1 development tasks, two attempts, **416** planned trials), grading rules frozen in a
  preregistration; every harness a plain install with *"no gstack, no gbrain, and no custom plugins"*; 8 shard VMs,
  each passing a clean-arm preflight with `gstack_reads_by_cell: 0` across all 416 trials.
- **The result**: Gemini CLI **76.9%** [65.4, 87.5] at **$1.46** per solve; Pi **74.0%** at **$1.16**
  (**0.79x** [0.71, 0.89] — the entire interval below 1.0); Hermes Agent **73.1%** at $1.31; OpenClaw **70.2%** at
  $1.62, which becomes **66.3%** when its **7** lease-cap stops are counted as failures, *"widening its paired gap
  against Gemini CLI to -10.6 pts [-19.2, -1.9]"*. All four harnesses' 95% intervals overlap; the minimum detectable
  difference is **11.6 to 13.8** points, so "no harness detectably behind" is the finding, not a ranking.
- **39 of 416 trials carried a provider safety marker** — above the preregistered 5% disclosure threshold in all
  four (7.7%, 13.5%, 8.7%, 7.7%): **20** zero-turn HTTP 200 prompt blocks, **14** mid-run safety failures, **5**
  mid-run trials that recovered and passed. *"Every single `harness_error` on Hermes Agent (9/9) and OpenClaw (7/7)
  came from a Google safety or prompt block"*, not from harness bugs — the cleanest published separation of *provider
  stop* from *harness failure* in this queue, and the direct descendant of `29`'s `provider_stop` field.
- **What the safety stops cost in money**, which almost nobody publishes: on **97** merged requests Google returned
  a zero-usage prompt block (**58**), a 503 stream abort (**14**) or a timeout (**25**), and *"our metering proxy
  settles zero-usage calls at the request's full reservation … adding $27.84 to $66.84 of reservation charges per
  harness"* ($66.84 Gemini CLI, $57.56 Pi, $27.84 Hermes, $61.36 OpenClaw). The frozen primary estimator excludes
  all 97, *"which can understate true provider charges"* — stated, not hidden.
- **The amendment is disclosed with its own worst case, and the worst case is brutal.** Amendment 1 was committed
  after **85** Wave-1 trials, raising per-shard leases to $200/$160/$140/$180 *"with zero changes to the metering
  proxy, harness adapters, tasks, or analysis rules"*, and **163** Wave-1 trials were rerun. The sensitivity bound
  that counts every pre-amendment lease refusal as a failure reads **68.3%** for Gemini CLI, **39.4%** for Hermes and
  **34.6%** for Pi and OpenClaw — Pi **-32.7 pts** [-41.3, -24.0] against its published 74.0%. A reader who takes only
  the headline takes a number that one disclosed bound can move by a third. Two further limits are named rather than
  smoothed: **29** proxy capture records are `broken` (14 Gemini CLI, 15 Pi) so *"capture completeness on those 29
  broken records cannot be established"*, and **`canary_markers.checked: false`** — the contamination audit scanned
  for answer keys but not for benchmark canaries.
- **The "next time" list is the instrument work**: settle zero-usage `blockReason:*` blocks at **$0** in the proxy so
  they stop eating shard leases; detect Google safety stops inside `refusals.ts` from `proxy-usage.ndjson` because
  harness-specific log parsing misses them; and cap single-shard runtime below the 12-hour VM TTL after a graceful
  pre-TTL `SIGTERM` interrupted two in-flight trials.

**Applies here:** our `docs/HARNESS-COMPARE-2026-12-06f.md` (dated 2026-12-07) already counts refusals by name
(`codex-cli 0.158.0 — 9/12, 3 refused`) and prices everything at `$0.0000` because the server is local. What it does
not have is a stop *class* or a cost attributable to the refusal — the two fields the Neon report shows are load
bearing.

## 6. The cap that costs meaning, the notes starter that shipped, and two exclusion rules

Four smaller items, each with a rule that survives the item.

- **`gstack` #5195** (`2026-12-08T06:10:23Z`) and **#5198** (`10:16:28Z`) — the **1,400-byte** lean preamble shipped
  on `02` silently dropped **six** telemetry flags (`--error-message`, `--failed-step`, `--exit-reason`,
  `--invoked`, `--model-family`, `--checks`) and `2>/dev/null || true`, and a later tightening of the same intro
  *"accidentally compressed those choice-format instructions, dropping the format check on main from 7/7 to 6/7"*.
  Both were restored **inside the existing byte budget** (1,389 and 1,396 of 1,400 B) with zero byte growth against
  `main`. **A byte cap on prompt text is a silent editor**: it deletes whatever the compressor judged cheapest, and
  the only thing that noticed was a format check with a denominator.
- **`gstack` #5182** (`2026-12-07T18:37:27Z`) — `03`'s finding (*plain notes files beat every memory layer by 41
  points*) landed as a default install: a 10-line Owner Card plus a plain `notes/` starter, created
  non-destructively, *"Putting the starter behind a small, non-destructive helper avoids hooks, daemons, and
  per-turn token overhead"*. A finding became a scaffold with the cost verdict written into the rationale — and
  `./setup` now makes *"zero changes to project repos or CLAUDE.md / AGENTS.md"* unless asked. This is the one item in
  today's window that is cheap to copy exactly.
- **`gstack` #5188** (`2026-12-07T22:51:02Z`) and **#5201** (`2026-12-08T14:15:22Z`) — a checked-in build artifact may
  be **excluded from review** only when it rebuilds byte-identically from reviewed sources: stage the declared inputs
  from the commit tree (refusing non-source inputs, deletions, symlinks, executables, oversized files), run the
  base-declared command in a throwaway `HOME` with secrets stripped and a process-group timeout, verify **SHA-256**
  parity and plain-file mode `100644`, cache by artifact blob + input tree + manifest + policy + runtime version, and
  report `BUILT_NOT_CACHED` offline *"instead of silently executing repo commands"*. 23 tamper tests.
  **An exclusion is only as good as its rebuild proof**, and the proof must come from the base branch's policy.
- **`gstack` #5197** (`10:52:37Z`) — a pre-handoff **visual gate** with four fail-closed checks bound to a
  `build_fingerprint`: decodable target-form-factor rasters (`>= 64x64`, CRC32 plus bounded zlib scanline scan, WebP
  frame validation, non-symlink direct children), structured reference-app comparison, **at least two distinct
  recognized non-builder model families** *"failing closed if any judge shares the UI builder family"*, and zero open
  P0/P1 defects carried across checks of the same build. That judge rule is `25`/`26`'s cross-family requirement
  turned into code, and it is the only place in this queue where "may not judge its own author" has an exit code.

**Applies here:** our `dashboard.html` is generated and carries its own generation time, checked by the protocol gate
— the same class of artifact #5188 governs, with a weaker proof (a timestamp, not a byte-identical rebuild). Our UI
surface has no visual gate at all; `image-models` keeps off-screen UI tests, which are determinism, not appearance.

## 7. Measured here today

Run in-window, on our own surfaces only. `iimage` was read, never written.

- **The gate is still red here, for a reason that still cannot be acted on, and the reason's subject grew.** Exit
  **1**, `protocol: 2 failure(s)`: `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt` and
  `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`. **`tools/notes-index.ps1` still does not exist**, and
  `notes/` now holds **28** files (25 on `07`) with no `INDEX.md`. Twenty-third day; §2's census is the same defect
  read from the other side (a check whose remedy is absent is a check that received no subject).
- **`tools/prose-bill.py` was proposed on `07` as item 4 and does not exist** — `ls tools/` shows no such file. The
  shortlist is a proposal list, not a queue, and this is the second day in a row an item was written down and nothing
  ran; recorded so the next scan does not read it as done.
- **`omp --version` is `omp/19.4.9`** (was 19.4.6 on `07`, and the binary that ran `docs/HARNESS-COMPARE-2026-12-06f.md`
  was 19.4.6). `~/.omp/agent` still has **no** `hooks/` and **no** `extensions/`.
- **`AGENTS.md` is now `493` lines / `34,437` bytes** — up **1,200 B** from yesterday's 33,237, and therefore
  **~2.4 KB past** Codex's measured 32 KB truncation line with `omp`'s own limit still unmeasured (`07` §4). The
  instruction file grew on the day `#5195`/`#5198` showed what a byte budget silently deletes; the two facts belong
  in the same row.
- **The version field is missing or stale in 7 of 7 vendored marketplace entries** — the measurement `#1571` makes
  possible, run against `C:/Users/kevin/.omp/vendor`:
  `agent-skills/.claude-plugin/marketplace.json` declares **1** entry at version **0.6.12** while the upstream release
  is **0.6.19** (2026-12-03, seven patches on); `superpowers/.../marketplace.json` declares **1** entry at **6.4.2**
  while the newest release is **v7.0.2** (2026-11-03); `anthropic-skills/.../marketplace.json` declares **5** entries
  and **0** of them carries a `version` key at all. Under `#1571`'s rule (*"only compares entries that declare a
  `version`"*) **not one** of our seven entries would be seen as updated if these were marketplace installs —
  [INFERENCE] and whether `omp` reads this path at all is untested here, since our packs are sha-pinned clones, which
  is why the drift is invisible: it is written in prose in `SOURCES.md`, not in a field a tool compares.
- **Pins re-verified with `cd` + `git rev-parse`**: `agent-skills 1401c8b`, `anthropic-skills 867f478`,
  `superpowers 8ca22db` — unchanged from `07`. `anthropics/skills`' newest commit is `c82f95bc`
  (2026-12-04T17:28Z), unchanged.
- **The protocol gate's own numbers**: `61 checked, 0 error(s) all accepted, 3 warning(s)`; `note spec-baseline.txt
  has 2 entries that no longer reproduce`; the known-bad fixture is still rejected. Waiver list unchanged.
- **`README.md`'s harness-comparison paragraph is now two runs stale, and the newer run disagrees with it on every
  cell.** The paragraph states *"omp 11/12, claude 9/11, codex 6/10, opencode 3/7"* (`docs/HARNESS-COMPARE-2026-12-05b.md`)
  while **`docs/HARNESS-COMPARE-2026-12-06f.md`** (dated 2026-12-07, committed `6b83cdc`) reports four arms with a
  plain control — **plain 7/12**, **omp 12/12** (omp/19.4.6), **codex 7/9 with 3 refused**, **opencode 6/12** — and
  ranks only above the plain arm's 7/12. `06e` (the two-arm run `07` checked against) is itself superseded. Not
  edited: rule 4 lets this scan commit the report list, not that paragraph.
- **`iimage`, read only**: `Cargo.toml` **0.220.0** (was 0.219.3); `docs/PLAN.json` **180** tasks — **176** `done`,
  **3** `blocked`, **1** `pending`, **48** `verified_commit`, **84** with `minutes`; `docs/RESUME.md` **did move**
  (859,693 B, +1,604 B on `07`) and **both of its claims are still false**: `:18` reads *"180 rows - 176 done,
  4 pending, 0 blocked"* against the store's **1 pending / 3 blocked**, and `:26` still reads *"master `0.212.0`,
  0 pending, 0 blocked"* against **0.220.0**. Fifth consecutive day for the version line (`05` §7, `04`, `03`), and
  the first day the handoff moved while its numbers stayed wrong — so "did it move" was never the right check;
  **"does it agree with the tree" is**, and it costs a `$0` diff.
- **A source-queue field that means less than its name, measured twice today**: `gh api releases/latest` reports
  `kunchenguid/no-mistakes` **v1.106.1** (2026-10-31) while the newest tag is **v1.111.0** (2026-11-05) — because
  v1.107.0 through v1.111.0 are all flagged `prerelease: true`. Same shape at `amd/gaia`: `releases/latest` says
  **v0.27.2** (2026-12-05) while the 0.28.0 line exists only as `-rc1`/`-rc2`/`-rc3` (all prereleases; **rc3**,
  `2026-12-08T13:26:56Z`, landed in this window). `07`'s line *"v0.28.0 published (#10017…)"* is a **PR number**, not a
  release; the newest actually-published 0.28.0 artifact is `v0.28.0-rc3`. Both are true of different objects, which
  is exactly §2's defect in a queue column.

## 8. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The Windows guard: a check that never read its stdin blocked nothing and printed nothing, and its fix is a **static census of entrypoints with negative controls** (§1) | `tools/protocol-check.ps1` + `tools/fixtures/` | a static test that every gate entrypoint reads its subject before exiting; a negative control (a deliberately un-awaited copy) that must fail | ~1.5 h |
| 2 | The preflight that proves it ran: keyless planted-bug selftest plus **one** metered 1-call provider probe, `$0.003`, no bypass flag (§3) | `tools/nightly.ps1` / `tools/rounds.ps1` | run before an unattended night: a wrong key or empty quota must stop it, and a planted-bad grader must fail it | ~2 h |
| 3 | `AGENTS.md` is **34,437 B** and grew 1,200 B on a day that showed what a byte cap deletes; `omp`'s truncation line is still unmeasured (`07` item 3, re-priced) | `C:/Users/kevin/.omp/agent/AGENTS.md` (**other surface — a row**) | append a unique tail line, ask a fresh session to quote it, repeat 10 KB smaller | ~20 min |
| 4 | **0 of 7** vendored marketplace entries declare a usable version (5 declare none, 2 declare stale ones) and nothing compares them to a release (§7) | `tools/check-vendor-versions.py` (new) + `SOURCES.md` pins | `--check` fails on any declared version that differs from the pack's newest release tag, and on an entry with no version | ~40 min |
| 5 | Our harness report has no stop **class** and no cost attributable to a refusal, while the Neon report shows both are load-bearing (§5) | `tools/harness-compare.py`, `docs/HARNESS-COMPARE-*.md` | a `stops: {refused, timeout, context}` field whose counts sum to attempts − scored | ~1 h |
| 6 | `README.md`'s harness paragraph is **two runs** stale and every cell disagrees with `06f` (§7) | `README.md` | re-read against `docs/HARNESS-COMPARE-2026-12-06f.md`; then a `CLAIM` line (gate / date / evidence) so `check-claims.py` holds it | ~15 min |
| 7 | `iimage`'s handoff: both claims false, and its counters disagree with `PLAN.json` by three rows and three statuses (§7) | `iimage/docs/RESUME.md` (**other repo — a row**) | `$0` diff of version and the four counters against `Cargo.toml` / `PLAN.json`; the check is agreement, not mtime | ~15 min |

Items 1 and 2 are the same requirement from two sides: **a check must prove it received its subject**. Item 1 is the
cheap static half — does the entrypoint read at all — and the negative control is what keeps it from being a check
that passes on an unparsed file (`08`). Item 2 is the live half, and its price is now public at `$0.003`. Item 3 is
unchanged from `07` and only got worse: the file grew into the region where the truncation risk was already measured
for another harness. Item 4 is the smallest new instrument in the report and the only one that would have caught a
real drift today (0.6.12 against 0.6.19). Items 5-7 are the day's theme applied to us from the reporting end: a
missing field, a stale paragraph, a handoff that moved without agreeing.

Carried and not dropped: the malformed-frontmatter fixture (`03` item 3), the per-skill description cap's CI form
(`06` item 6 — **51 of 61** over 160 chars), the gate's borrowed interpreter (`tools/protocol-check.ps1:38` ->
`image-models-20261020/.venv`, `06` item 7), `04` §2's four-field timeout census in `iimage`'s **191** logs (**63**
with `TIMEOUT:`), and `07` items 1-2 (the missing `notes-index.ps1`, the empty-repo pass) which are re-measured above
and still unfixed.

## 9. Checked and nothing moved

- **Zero commits in the window**: `addyosmani/agent-skills` (release **0.6.19**, 2026-12-03; local tracking ref
  `behind 803`, compare **319** commits to `57d90c8b`), `anthropics/skills` (`c82f95bc`, 2026-12-04T17:28Z),
  `obra/superpowers` (newest release **v7.0.2**, 2026-11-03), `agenthooksprotocol/agent-hooks-protocol` (none since
  2026-11-22), `dsifry/harnesseval` (2026-10-27), `asmartbear/asb-skills` (2026-10-22), `ai-evals-course/evals-skills`
  (2026-10-24), `vercel-labs/skills` (release still **v1.10.1**, 2026-12-04).
- **`EveryInc/compound-engineering-plugin` 2 commits, both reporting defects** (§2): `#2144`, `#2145`
  (`2026-12-08T08:00:36Z`/`:51Z`), 6,306 of 6,307 tests passing, release unchanged **v3.40.0** (2026-11-30).
- **`kunchenguid/no-mistakes` 1 commit**: `#1797` (`2026-12-07T23:15:35Z`) *"ci: give the Unix race-test step a 15m
  per-package timeout"*. Newest tag **v1.111.0** and newest non-prerelease **v1.106.1** — see §7 on the field.
- **`cursor/plugins` 17 commits, catalogue only**: Zendesk (`#1466`), Microsoft Dynamics 365 Sales (`#1465`), Parloa
  (`#1464`), Pylon (`#1463`), Relay (`#1458`), Beacons docs, and `#1455` *"add 25 hosted MCP plugins"*. The plugin
  model is unchanged and the catalogue is now overwhelmingly **hosted MCP endpoints** — standing question 1 is
  untouched by it.
- **`mattpocock/skills` 1 commit, and it is the day's best small rule** (§2):
  `#1571` (`2026-12-08T09:19:45Z`), release still **v1.3.2** (2026-10-29).
- **`inspect_ai` 64 commits, no release** (newest still **0.3.295**, 2026-12-04), mostly dependency bumps and provider
  fixes: the two with a rule in them are §2's `#6768` and `#7097`; also `#7101` (*"a sample or run() limit reached
  inside a tool or handoff ends its owner instead of becoming a tool error"*, `19:18:13Z` — `30`'s blast-radius rule
  in a framework), `#6876` (supply credentials again when retrying an eval), `#7110` (retry auth failures in seconds,
  not after the call's full backoff), `#7103` (`basic_agent()` no longer ends the sample on a `submit()` that failed
  argument validation), `#6912` (the log viewer no longer follows symlinks out of its log directory), `#7178`
  (Claude at `xhigh`/`max` no longer stops at a 64,000-token default on models that allow 128,000).
- **`amd/gaia` 84 commits, v0.28.0-rc3 published** (`2026-12-08T13:26:56Z`; every 0.28.0 tag is a prerelease):
  §2's `#10081`; also `#9868` (`2026-12-07T19:36:11Z`) *"stop the look-first gate firing on a working folder with a
  space"* — a gate failing on a correct input because of a path character; `#10084` a time limit that stops a reply
  mid-way now reports the limit; `#10115` a Stop during the give-up answer ends the turn cancelled; `#10012`
  `GAIA_AUTO_APPROVE_TOOLS` honoured in the C++ agent as in the Python one (approval parity between two
  implementations of one contract); `#10168` *"docs(agents): stop skills from stashing, fix stale facts, drop the
  ungated release script"*; `#10167` triage assigns, labels and milestones what it touches; `#10045` a loaded skill
  may run its own bundled scripts; `#10094` tokens required on local MCP listeners with loopback binds; `#10142`
  GAIA's on-disk data private and deleted when deleted.
- **`garrytan/gstack` 25 commits, release v1.109.1.0 published** `2026-12-08T10:45:55Z` (`#5190`, merged
  01:18:40Z): §1, §2, §6 above (`#5203`, `#5193`, `#5195`, `#5198`, `#5197`, `#5188`, `#5201`, `#5182`), plus
  `#5166` `/port` uses a repo's own dependency graph and splits files safely, `#5204` inline Recommendation markers
  accepted in outside reviews, `#5194` built-artifact cache locking and a land git-dir check, `#5184` six repeat
  Monday eval failures fixed, `#5183` CI cost routing / duration seeds / action pins / model aliases, `#5179`
  telemetry sync no longer re-sending events after blank or malformed lines, `#5180` model-policy freshness parsers,
  `#5205` DOMPurify 3.5.1 with deterministic bundle builds.
- **`garrytan/gstack-evals` 6 commits**: §3's `#553`, §4's `#551`/`#552`, plus `#550` multi-repo base branches and
  install commands in review-unit loops, `#548` hill-climber and replay scrubbing hardening with grader-lock checks,
  `#549` a folder rename. No new result; the weekly release is still `weekly-2026-w49`.
- **`garrytan/g-harness-evals` 20 commits, a counted run published** (§5): `#51`, `#50` (site figures bound to
  committed receipts, `verify` checking every published analysis value, deep links, and *"formal harness ranks stay
  in README.md"*), `#49` (which model and harness for which job, first screen), `#48`/`#46` (Gemini 4 Neon
  preregistration and closing disclosures), and the `results/gemini-neon-scoreboard-2026-12` branch's reconciliation
  commits (`39` safety-marked trials reconciled, per-cause reservation USD, *"drop ordinal rank in report.md"*).
- **`agentskills.io` specification**: re-fetched, text unchanged — `description` *"Max 1024 characters. Non-empty.
  Describes what the skill does and when to use it."*, `compatibility` *"Max 500 characters"*, `allowed-tools`
  *"(Experimental)"*, no `triggers:` key.

## 10. People

Two rows read: **Simon Willison** (read, moved, no instrument) and **Teresa Torres** (read, moved, one line and no
instrument).

**Simon Willison — the row's question ("any new instrument?") is answered no.** In-window: *"The LLM CLI tool with
reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)"* (`2026-12-07T23:57:32Z`) and
*"A web app for running live transcription through Cohere Transcribe 2"* (`21:46:56Z`), plus `datasette-llm 0.3a0`.
The Day 7 post documents the two features that landed in LLM since August: reasoning support — *"LLM can now display
reasoning tokens from models as grey text on standard error, and those get logged and made available via the Python
API as well"* — and `llm openai` endpoint support. The transferable detail is narrow and it is a real one: the
reasoning channel is **displayed on stderr and logged separately from the answer**, which is the same separation
`#552` just made for *offering*. No gold case, no control, no exit code: nothing to adopt. **What it would change
here**: nothing on the harness surfaces.

**Teresa Torres — read, moved in-window, and the finding is a sentence that indicts our ledger's shape.**
*"Solution-First Discovery"* (`2026-12-08T14:00:00Z`, a 15-minute All Things Product podcast episode with Petra
Wille). She argues the belief that *"stakeholders should never tell empowered product teams what to build"* is a
myth, draws on Spotify's podcasts bet and Steve Jobs on the phone, and reframes a handed-down solution as *"just a
narrower starting scope"*. The line that outlasts the episode is: *"The real failure is the missing feedback loop."*
No number, no control, no eval — so it is not an instrument, but it is the counter-argument to the shape of
`PLAN.json`: our rows **arrive** as specified work, with `origin`, `minutes` and `verified_commit`, and none carries
the assumption the row was written to test, so a task can be `done` with no feedback loop back to its own premise.
Recorded as a finding and as a candidate row (one field: the claim the row assumes), not as a quote.

**Checked, nothing in window** (each read to establish the negative rather than inherited from earlier scans):
`martinfowler.com` (feed `updated` still `2026-12-05T20:10+05:30`, "Fragments: December 5"), `lucumr.pocoo.org`
(feed `updated` moved to `2026-12-08T06:09Z` with **no new entry**; newest is still "Bob's Company", 2026-11-28 — the
feed's timestamp regenerates without a new post, second day running), `ampcode.com/news.rss` (newest three
`2026-12-02/03`), `itamargilad.com/feed` (newest 2026-11-17), `newsletter.pragmaticengineer.com/feed` (newest
2026-12-03), `www.svpg.com/feed` (newest 2026-11-06). Two queue rows moved and are recorded rather than read:
`www.lennysnewsletter.com` published *"The management training you never got"* (`2026-12-08T14:31:17Z`, paid, a
nine-sentence "Management Prism" framework from Johnathan and Melissa Nightingale — title and free preamble read, no
AI-workflow metric in them), and `www.latent.space/feed` now **301-redirects to `latent.space/feed`**, so the row's
URL is stale. `tidyfirst.substack.com/feed` returned a **301** with no entries fetched, so Kent Beck's row is
recorded as unchecked today rather than quiet.

Token figures are approximate (chars/4) and are labelled as such wherever they appear; byte and char counts are exact.
