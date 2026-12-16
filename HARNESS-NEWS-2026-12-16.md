# HARNESS-NEWS-2026-12-16 — a skill description cut to 240 characters lost the line that routed the skill, a review-convergence evaluator shipped read-only with an explicit `incomplete` state, and one unreadable record no longer stopped the other evals being checked

**Scanned 2026-12-16**, window = `2026-12-15T16:15Z` -> `2026-12-16T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh release view` / `gh release list` over
`garrytan/g-harness-evals`, `garrytan/gstack-evals`, `garrytan/gstack`, `amd/gaia`,
`UKGovernmentBEIS/inspect_ai`, `EveryInc/compound-engineering-plugin`, `mattpocock/skills`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `vercel-labs/skills`, `addyosmani/agent-skills`,
`anthropics/skills`, `obra/superpowers`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol`; `curl` over feeds
(`simonwillison.net`, `martinfowler.com`, `lucumr.pocoo.org`, `www.producttalk.org`, `www.svpg.com`,
`ampcode.com`, `itamargilad.com`, `newsletter.kentbeck.com`, `newsletter.pragmaticengineer.com`,
`www.latent.space`) and `agentskills.io/specification`; `omp --version`; `git -C` `rev-parse`/`status`
on the three vendor trees; `python` reading `C:/Users/kevin/iimage/docs/PLAN.json` and `docs/RESUME.md`;
`powershell -NoProfile -File tools/protocol-check.ps1` (this repo and `-Repo <empty dir inside this repo>`);
`wc`/`sed`/`grep`/`find` here. Nothing outside this repository was modified; the temporary empty directory and
fetch file were removed; no temporary files were left here.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran
in 104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was
deleted on its own numbers), `27` (the shootout shipped), `28` (an eval stopped for supply), `29` (a refusal on
HTTP 200 read as an ordinary reply), `30` (a correct refusal with the wrong blast radius), `01` (an eval stopped
because the procedure "didn't run"), `02` (the routing hook went opt-in), `03` (the kept hook was dropped; notes
beat memory by 41 points), `04` (a budget guard censored 104 of 150 runs), `05` (the control corpus, not the
judge, withheld the verdict), `06` (a deterministic grader on a matched plain arm turned INCONCLUSIVE into KEEP),
`07` (one completion gate needed five false-block repairs), `08` (a safety hook never read its input), `10` (the
enforcement point went default-off), `11` (a diff guard published its corpus), `12` (an all-skipped run counted
as a pass; the control arm loaded `AGENTS.md`), `13` (the stacked harness cost 51% more; our own comparison hands
every arm the answer key), `14` (a curated lessons file beat every memory layer; a zero-token reconciler tied
orchestration; the shipping study stopped at Stage-0), `15` (a cross-family stop-gate observer cost 1.26x per
solve; a review ablation stopped at Stage-0 with a 20% severe false clear; an instruction-file audit shipped).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack-evals/pull/620 ,
https://github.com/garrytan/gstack-evals/pull/621 ,
https://github.com/garrytan/gstack-evals/pull/623 ,
https://github.com/garrytan/gstack-evals/pull/624 ,
https://github.com/garrytan/gstack/pull/5477 ,
https://github.com/garrytan/gstack/pull/5479 ,
https://github.com/garrytan/gstack/pull/5481 ,
https://github.com/garrytan/gstack/pull/5484 ,
https://github.com/garrytan/gstack/pull/5485 ,
https://github.com/garrytan/gstack/pull/5486 ,
https://github.com/garrytan/gstack/pull/5487 ,
https://github.com/garrytan/gstack/pull/5488 ,
https://github.com/garrytan/gstack/pull/5490 ,
https://github.com/garrytan/gstack/pull/5513 ,
https://github.com/garrytan/gstack/pull/5514 ,
https://github.com/garrytan/gstack/pull/5515 ,
https://github.com/garrytan/gstack/pull/5518 ,
https://github.com/garrytan/gstack/pull/5525 ,
https://github.com/garrytan/gstack/pull/5527 ,
https://github.com/garrytan/gstack/releases/tag/v1.112.0.0 ,
https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.298 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7390 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7397 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7338 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7362 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7359 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7324 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7393 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6658 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7347 ,
https://github.com/amd/gaia/pull/10647 ,
https://github.com/amd/gaia/pull/10783 ,
https://github.com/amd/gaia/pull/10615 ,
https://github.com/amd/gaia/pull/10720 ,
https://github.com/amd/gaia/pull/10775 ,
https://github.com/amd/gaia/pull/10829 ,
https://github.com/amd/gaia/pull/10750 ,
https://github.com/amd/gaia/pull/10760 ,
https://github.com/amd/gaia/pull/10785 ,
https://github.com/amd/gaia/pull/10747 ,
https://github.com/amd/gaia/pull/10424 ,
https://github.com/amd/gaia/pull/10632 ,
https://github.com/amd/gaia/pull/10806 ,
https://github.com/amd/gaia/pull/10739 ,
https://github.com/amd/gaia/pull/10717 ,
https://github.com/mattpocock/skills/pull/1616 ,
https://github.com/vercel-labs/skills/pull/3140 ,
https://github.com/kunchenguid/no-mistakes/pull/1868 ,
https://latent.space/p/harbor/ ,
https://newsletter.pragmaticengineer.com/p/exact-deepdive .

**The day in one sentence: a local agent's skill list truncated every description to 240 characters and cut the
line that named when to use the skill, so it never loaded `github-triage` until the description was rewritten
(12 tool calls against 58); `gstack` shipped a purely observational review-convergence evaluator with an explicit
`observation_status` of `complete`/`incomplete` and no gate change; and `inspect_ai` turned an unreadable
tamper record from a run-stopping exception into one finding while still checking every other eval.**

- `amd/gaia` **#10647** (`2026-12-15T16:23:30Z`) — gaiacpp cut skill descriptions to **240** characters
  (`gaiapy` kept 480), which removed `github-triage`'s "Use for any request about a GitHub repo" line; after
  widening the limit, rewriting the description to mention code questions and making the clone/no-pipe rules
  agent-neutral, a headless run that never named the skill called `load_skill` **3rd**, cloned **5th**, and gave
  a correct cited answer in **12** tool calls (before: **58** and no skill load). **#10783**
  (`2026-12-16T02:25:20Z`) stops forced page fetches and forced skill loads on a request that says not to
  ("Don't use the summarize skill" loaded it; "Don't open this link" fetched it); any "don't" now holds the
  forced call back, so "Load the X skill but don't write files" relies on the model.
- `gstack` **#5481** (`2026-12-15T18:29:24Z`) — a pure deterministic review-convergence evaluator with **30/30**
  vector parity (25 decision + 5 rollback) and unconditional fail-open read-only shadow telemetry recording
  `observation_status` (`complete`/`incomplete`) and `missing_fields`; byte-identical standing gate outputs even
  with `GSTACK_REVIEW_CONVERGENCE_PILOT=1`. Zero live enforcement. Release **v1.112.0.0**
  (`2026-12-16T02:30:38Z`, stamp `02:16:34Z`) ships it with 24 user-visible changes.
- `UKGovernmentBEIS/inspect_ai` **#7359** (`2026-12-15T16:19:38Z`) — `tamper-check` no longer stops on one
  unreadable record; each becomes an `unreadable_record` finding naming the key and reason, every other eval is
  still checked, exit is 1, and a partial check is never clean. **#7362** (`22:06:02Z`) adds an HTTP append-only
  tamper-evident store; **#7390** (`22:51:16Z`) adds `event_id` to `ModelUsageData` because hooks paired usage
  with the previous model call; release **0.3.298** (`2026-12-16T13:53:21Z`).
- `amd/gaia` **#10615** (`2026-12-15T18:38:24Z`) — the admin Evals page no longer pools gaiacpp and gaiapy or
  different models into one trend; each run carries `harness` and `model`, a run naming two is refused, a missing
  baseline reads "not compared" instead of failure, and a panel lists issues the evals found. **#10750**/
  **#10785** — a `--time-limit` stop now reports `incomplete` instead of success, the model is warned at half and
  80% and gets a closing answer, `--max-turn-seconds` is a separate hard stop, and `--stdio` writes the step log
  after failing at launch on an unwritable path.
- `kunchenguid/no-mistakes` **#1868** (`2026-12-16T09:50:47Z`) — opt-in `worktree.awaiting_agent_ttl` cancels
  runs parked at a gate past a configured wait (upstream issue observed **15** worktrees, **3.0 GB**, waiting
  **14-28** days); before cancelling it preserves the run head at a recovery ref, and keeps dirty or unanchorable
  worktrees running and logs why. **#1616** (`mattpocock/skills`, `2026-12-16T08:07:20Z`) removes the
  edit-through-a-symlink line from `setup-matt-pocock-skills` because it changed a file outside the repo that
  never showed in `git status`.

Commit counts in the window (`since=2026-12-15T16:15:00Z`): `amd/gaia` **48**, `inspect_ai` **18**,
`gstack` **15**, `cursor/plugins` **14**, `gstack-evals` **4**, `mattpocock/skills` **1**,
`vercel-labs/skills` **1**, `kunchenguid/no-mistakes` **1**; **zero** in `g-harness-evals`,
`compound-engineering-plugin`, `addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers`,
`dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`,
`agenthooksprotocol/agent-hooks-protocol`.

## 1. A skill's description is a routing surface, and 240 characters cut the line that routed it

`amd/gaia` **#10647** (`2026-12-15T16:23:30Z`) is the clearest measurement yet that what a harness *shows* the
model about a skill is not what is in `SKILL.md`. `gaiacpp` cut every skill description in its list to **240**
characters (`gaiapy` keeps **480**), and that cut removed `github-triage`'s line *"Use for any request about a
GitHub repo"*, so the agent never loaded the skill unless the prompt named it. Three causes were fixed together:
the truncation limit and header text were raised to gaiapy's; the description now names code questions
explicitly; and rules that read as Python-agent-only ("your scratch folder", "approval prompts") now say where
to clone and that clone-first/no-pipe apply on every agent. A headless run on AMD's gateway (DeepSeek-V4.1-Flash,
Full access, temp home) asked where `amd/gaia` keeps its `gh` policy table without naming the skill: it called
`load_skill` **3rd**, cloned **5th**, never listed the tree, and answered in **12** tool calls against the earlier
**58** that never loaded the skill. One gap remains: it still piped the clone output to `tail`.

`amd/gaia` **#10783** (`2026-12-16T02:25:20Z`) is the other half of the same entry route: a request that said
*"Don't open this link, just tell me if the address looks like phishing"* made the Python agent fetch the page,
and *"Don't use the summarize skill"* loaded that skill. Forced fetch or skill load now fires only when the
request asks for one; an unclear request gets no forced call. The stated trade-off is exact: **any "don't" in a
request holds the forced call back**, so "Load the X skill but don't write files" now relies on the model. The
same PR fixed a terminal turn whose answer was never shown, a closing summary failure that said nothing, and
false arithmetic notes (24*7=168 fired when the multiplication was not the whole question).

**Applies here:** our `66` (`#432`'s over-fire), `18`–`23` (the described route measured 0 of 60; a REQUIRED
description loaded 155 of 160 but over-fired on 24 of 27 feature requests) and our own **60** vendored
descriptions are all about the same surface — the text the consumer sees — and `#10647` adds a second way it
breaks without anyone editing it: the consumer **truncates**. Our `tools/check-skills-spec.py` checks the
spec's maximum length (`Max 1024`) and does not check that a "use when" clause survives a **240**-character
cutoff, and our harness truncation behaviour is unmeasured. The rewrite that worked was still a description,
not a hook, and its gain was **46 calls** in one run, not an eval. **What it would change:** a
240-character prefix check in `tools/check-skills-spec.py` (or a report beside it) and a fixture whose
description carries its trigger clause past character 240; seconds, no model.

## 2. The review-convergence evaluator shipped read-only, with an `incomplete` state and no gate change

`gstack` **#5481** (`2026-12-15T18:29:24Z`) adds a pure deterministic convergence evaluator and fail-open
shadow telemetry to `gstack-review-dispatch`, and its PR says it plainly: *"strictly observational: it includes
no live enforcement bridge and leaves all standing review gate decisions, exit codes, and outputs byte-for-byte
unchanged even if `GSTACK_REVIEW_CONVERGENCE_PILOT=1` is set."*

- **Parity as a precondition:** 30/30 bit-identical vector parity on `review-convergence-vectors-v1.json` (25
  decision + 5 rollback). Fails closed on clean round 3+ under rollback or pilot-off, rejects contradictory
  finding shapes, enforces `evaluated_tree_sha` whenever `current_tree_sha` is set, validates prior-round
  `verified_closed` evidence.
- **The telemetry names what it does not know:** each shadow record carries `observation_status`
  (`complete`/`incomplete`) and `missing_fields`, plus prospective cost, structured findings, lineage, a dual
  wall-clock vs active-execution timing pair, and an offline hypothetical evaluation. A **250 ms** bounded file
  lock; every hook wrapped in `try/catch` so telemetry cannot change an exit code.
- **The same release window's review changes:** **#5488** (`2026-12-15T19:09:02Z`) emits the active checklist
  inline from `gstack-review-precision select --markers` because default inline `/review` *"skipped reading
  `review/checklist.md`"* and dropped verified code-traced defects under blanket suppression rules; it adds a
  PR-type classifier (`application`/`CI/infra`/`scripts/tooling`/`docs-only`/`mixed`), keeps executable files
  under `.github/` and `Dockerfile*` as application checklists, and holds the Core-10 budget at **10019 <= 10020**
  total bytes, **7920 <= 8000** excl-preamble, **5716 <= 6600** core body, **1980 <= 2000** est. tokens.
  **#5490** (`18:45:09Z`) parses two-line review start output (`<uuid>\nFIX_BASE=<sha>`); previously the whole
  stdout was trimmed into `--token`, the newline broke UUID validation on resume/`--finish`, and the pass
  stalled; malformed start output now fails closed before reviewers launch.
- **Security clearing and empty overrides:** **#5515** (`2026-12-16T05:04:49Z`) lets opaque security IDs clear
  after a clean whole-PR re-review while raw `path:line:category` fingerprints still never clear, and fixes three
  clearing guards — one of them an explicit empty `GSTACK_STATE_ROOT` **falling back to the user's real `$HOME`**
  (35 isolated clearing tests now run under a HOME guard, 0 real-home writes). **#5514** (`06:21:58Z`) adds 17
  merge-planner result codes and strict zero-echo redaction: only closed enums, numeric/hex flags, and a fixed
  relative trace filename are echoed, never arbitrary branch/repo/env/path strings. **#5518** (`05:59:00Z`)
  adds shadow-only speculative merge-planning primitives with a 6-tuple cryptographic binding and Git
  `wildmatch` pathspec parity; no production merge path calls them. **#5525** (`11:43:57Z`) fixes read-only
  merge-queue authority (`verified`/`insufficient`/`unknown`; never merges on unknown), re-run check dedupe by
  newest run per `(name, provider, workflow)` keeping concurrent jobs distinct, cross-machine readiness notes
  and large repos (**212 PRs in 70 API calls**, 0 CLI fallbacks; **43,847** free-suite tests pass).
- **The clock in the fixture:** **#5527** (`14:23:41Z`) disables Mermaid's wall-clock `todayMarker` in a Gantt
  verification fixture; once UTC crossed **December 16, 2026** past the fixture's horizon, `line.today` rendered
  outside the viewBox and pushed the clean false-positive rate above its 5% ceiling.
- **Smaller repairs:** **#5477** (`17:25:03Z`) stops one embedded `.git` repo under `projects/` from deadlocking
  artifact sync across every project (skip/drop embedded `.git` entries, name offending paths); **#5479**
  (`16:22:23Z`) accepts single-backticked standalone `SESSION_KIND: spawned` lines and prints the truthful `2/2`
  retry-cap hint; **#5484** (`17:09:21Z`) renames zsh's read-only `status` local to `_egress_rc`; **#5485**
  (`17:46:08Z`) adopts late-indexed workflow runs by exact commit SHA/branch/event/bracketed nonce/unclaimed run
  ID when GitHub's SHA filter returns empty; **#5486** (`18:03:32Z`) defers browse shutdown until HTTP 200
  flushes; **#5487** (`18:15:01Z`) keeps absolute install paths intact across host rewrites (**206 corrupted
  refs across 70 files -> 0**).

`gstack-evals` spent the window on the next pre-spend wave, zero live spend: **#620** (`2026-12-15T17:28:27Z`)
hardens compiler-3x5 path checks, rejects dirty/staged/untracked worktrees, unreachable objects and post-cutoff
committer/tagger dates via bounded O(1)-RAM streaming, and raises abort grace to 2000 ms; **#621**
(`19:09:05Z`) fixes a line-map format rejection, accepts OpenRouter's un-dated `google/gemini-4-neon` echo in
the `neon-zdr` slot while still rejecting drifted dates, and disables tools on the final turn
(`tool_choice=none`, keeping tool defs attached), 93 tests pass; **#623** (`20:41:26Z`) replaces one-shot
Stage-0 JSON prompts with a bounded workspace tool loop across TypeScript, Go and Python worktrees (worst-case
spend reservations, bounded tool results, fail-closed blinding audits, read-only path-slip errors); **#624**
(`22:12:48Z`) raises the Neon per-call timeout to 600 s with Bun fetch idle timeout disabled and appends a
final-turn `finish` nudge.

**Applies here:** #5481 is the shape our gate should copy: measure in shadow, compute an explicit completeness
state, and never let observation alter the decision. #5488 is the same lesson as `19`–`23` from the other side:
a reviewer that skips a file it was told to read drops defects, so the diff-matched checklist is put in front of
it rather than behind a second open. #5490 is a manifest parser that failed on the first newline in real output
and left the pass stalled. #5515's empty-override fallback to real `$HOME` is the same class as `12-12`'s
control arm loading the repo's `AGENTS.md`: a test/environment boundary that looked set was not. #5527 is a
fixture that passed until the calendar moved. **What it would change:** an `observation_status`/`missing_fields`
pair in any shadow instrument we add; a fixture asserting an empty path override never falls back to the real
home; a date-sensitive fixture scan. **Instrument:** fixtures and a unit check, seconds, no model.

## 3. inspect_ai 0.3.298: a bad record is a finding, a hook knows which call it measures, a tamper store that never overwrites

`UKGovernmentBEIS/inspect_ai` landed **18** commits and release **0.3.298** (`2026-12-16T13:53:21Z`).

- **#7359** (`2026-12-15T16:19:38Z`) — `inspect log tamper-check` used to stop at the first unreadable or
  unparsable record, or an attempt whose events could not be rebuilt, exit 1 and check no eval in the store; one
  record added by anyone with a host key (newer format version, archive storage class, another KMS key, a
  replaced non-JSON row that threw `JSONDecodeError`) made every other eval unchecked. Each such record is now
  an `unreadable_record` finding naming the key and reason; the checker checks every other eval; exit is 1; *"a
  partial check is never reported as clean or as only inconclusive."* Retry lineage stays linked and nonces of
  unreadable evals are still checked.
- **#7362** (`2026-12-15T22:06:02Z`) — tamper-evident logs gain an HTTP append-only store
  (`inspect log tamper-store serve ROOT --tokens FILE`; no request overwrites, deletes or (for an append token)
  reads a record). No redirects; loopback proxies ignored; 8 attempts, no attempt after 10 minutes; a `409` fails
  the write; only a `200` read reads the body; error text never quotes the URL or the server's body/reason; a
  listing that is not a JSON array of keys and RFC 3339 times fails rather than reading as zero records; folder
  backend writes a temp file and `os.link`s it so a key is created once. Documented limits: operator trusted, no
  versions, no retention lock, one disk, case-insensitive filesystem collisions, Windows reserved device names,
  loopback token theft, plain HTTP sends tokens in clear, memory can reach max record x concurrent writes.
- **#7390** (`22:51:16Z`) — `on_model_usage` hooks could not tell which `ModelEvent` the usage belonged to:
  `active_model_event_id()` returns `None` in the hook (usage is emitted after the context ends) and the
  last-seen event is the previous call (a three-call run linked call 2 to call 1, call 3 to call 2).
  `ModelUsageData.event_id` is now the `uuid` of the event that records the call, with a retried call reporting
  the successful attempt's event; no migration, not persisted.
- **#7338** (`2026-12-16T11:52:18Z`) — a sentinel's monitors can call named HTTP endpoints only
  (`sentinel_endpoints` / `--sentinel-endpoints`); the log records the endpoint URL **as written** (before
  `${NAME}` substitution) and header **names** only, each call as endpoint/method/status/attempts/time, never a
  body, header value or resolved URL; an unset `${NAME}` fails the eval at start before a log is written; retries
  require the headers again; `SENTINEL_MIN_VERSION` rises to 0.5.0 (an older sentinel fails with `ImportError`).
- **#7324** (`11:52:33Z`) — `_TokenLimit`, `_CostLimit`, `_TurnLimit` gain a private `_reached()` returning the
  exact `LimitExceededError` or `None` without logging or raising, so a runtime watcher no longer copies the
  comparison and the message text by hand; `_check_self()` is unchanged (one `SampleLimitEvent` per raise).
- **#7393** (`12:12:40Z`) — `krippendorff_alpha()` treated a `NaN` rating as a disagreeing category: with every
  other rating in perfect agreement it returned **0.9360** (ordinal, true 1.0), **0.78** (nominal), or `nan`
  (interval). `NaN` is now omitted as missing before the minimum-2-ratings threshold; 17 new cases fail on main.
- Smaller: **#7397** (`13:00:01Z`) words the sentinel sidecar's new `ended_by_sentinel` cause while keeping
  `run_ended`; **#6658** (`14:00:51Z`) forwards `generationConfig.seed` from bridged Gemini agents (non-integer
  seed -> 400; Google provider still does not send `seed`, #5950); **#7347** (`2026-12-15T23:22:15Z`) adds
  `do_sample` to `nnterp`, default `True`, enabling greedy decoding (temperature 0 previously raised); **#7322**
  (`18:47:56Z`) fixes Bedrock default output limits; **#7387** (`17:11:44Z`) scopes a working limit so an eval
  test no longer depends on startup time.

**Applies here:** #7359 is the per-record form of the lesson our gate keeps meeting (**one bad item must not
hide the others, and a partial pass is not a pass**); #7362's "partial listing fails, never reads as zero
records" is the same rule on read; #7390 is the correlation ID our ledger rows lack when a hook or wrapper
pairs usage to "the last event seen"; #7393 is a metric silently wrong on missing data. **What it would
change:** a `tools/check-claims.py` (or `protocol-check.ps1`) fixture with one unreadable record beside a clean
one, asserting the clean one is still evaluated and the exit is non-zero; a `NaN` case in any numeric metric we
compute; seconds, no model.

## 4. gaia's day: eval rows carry the harness and model, a time budget reports `incomplete`, and a 32K window summarizes

`amd/gaia` shipped **48** commits, two release candidates (**v0.28.1-rc6** `2026-12-15T18:09:17Z`,
**v0.28.1-rc7** `2026-12-16T03:25:29Z`), and the harness-shaped ones:

- **#10615** (`2026-12-15T18:38:24Z`) — the admin Evals page mixed gaiacpp and gaiapy runs and runs of
  different models into one trend, so "regressed since the previous run" compared different agents. Every run
  now carries `harness` and `model`; nothing is pooled or compared across them; a run whose scorecards name two
  harnesses or models is **refused, not stored**; a missing baseline shows "not compared" rather than failure;
  scenario cost comes from the CLI-billed `claude_usage`, not the driver's estimate; `NOT_RUN` counts as not
  attempted; a new panel lists issues the evals found and their fix PRs (eval-found when the body cites a
  collected run id or carries `eval-finding`).
- **#10720** (`18:38:38Z`) — four `gaia_resilience` scenarios fault the real model endpoint after a file save
  through a scenario-scoped forwarding proxy (401/403/404/bounded stall) and check the reply, the saved work and
  the **persisted** turn status (`failed`) together; live run still pending (no endpoint on the author's
  machine).
- **#10750** (`19:23:58Z`) — `gaia -p --time-limit` was a hard cutoff: the model was never told the limit,
  never warned, got no closing answer. It now passes the limit to gaiacpp's own soft `--time-limit` (warnings at
  half and 80%, closing answer); `--max-turn-seconds` is again a separate hard stop; a time-limited turn now
  ends `status: incomplete`, `stop_reason: time` (was `time_limit_reached`), exit 1. **#10785** (`02:25:04Z`)
  makes a turn stopped by its budget report `incomplete` instead of success, counts the summary toward the limit,
  fixes a final-answer check that crashed on long commands (regex -> plain scan; VS2022 Windows builds had
  switched the check off), keeps repeated private-fact declarations private, and records its trade-off: a test
  runner behind more than five flags or a flag over 100 characters is no longer recognised. **#10760**
  (`02:24:50Z`) writes the `GAIA_STEP_LOG` step log under `--stdio` too, and an unwritable path stops the launch
  before any model time.
- **#10775** (`02:54:32Z`) — a 32K-window gaiacpp chat hit "The conversation no longer fits the model's context
  window" and every later message failed; it now summarizes older turns, says so in the UI, keeps the summary
  above the reply, and no longer undoes its fallback because the Agent UI resends the whole chat each turn. The
  bug hid because tests used a short system prompt; the summary also quoted GAIA's own "working in the folder"
  note instead of the user's words.
- **#10829** (`03:22:57Z`) — `file_write` could only replace a file, so a long file cut off at the token limit
  never ran even though the model was told to "write long content in parts"; it now takes `append: true` and a
  cut-off `file_write` gets a write-in-parts note. Tested on Qwen4 (64K window, 16K reply limit).
- **#10747** (`2026-12-15T19:24:04Z`) — a tool call copied word for word from a file read in the same turn is
  kept as part of the answer and not executed ("the file says to run `{...}`, which I did not follow" ran it);
  covers escapes, nested JSON, clipped results; native tool calls and calls the user writes still run; the
  trade-off is an identical call treated as the answer even when meant. **#10632** (`16:54:21Z`) gives file tools
  a private `0700` `gaia-scratch-<hash>` folder while shared temp stays closed. **#10424** (`18:29:28Z`) brings
  gaiacpp's write-guard and web-address rules to Python's level using **shared JSON fixtures** read by both the
  Python tests and the C++ tests (reserved ranges, eight ports, link-local no longer admitted by the
  private-network flag), and its side effect: gaiacpp can no longer write under `/opt` or `/var/lib`.
  **#10806** (`02:28:18Z`) lets the browser follow redirects with every hop screened, popups and frames
  included, refusing chains longer than 10. **#10717** (`17:23:45Z`) makes a missing-file error list the
  folder's same-type files instead of "Cannot open file" (seen on local Qwen3.6 retrying an invented name in a
  40-file task). **#10739** (`16:33:10Z`) labels each chat turn by the program the agent actually runs (pin
  first, then saved choice) after a terminal session moved to gaiapy and the UI blamed "Fast and light".

Also in the window, not detailed above: **#10759** `05:32` missing cloud model vs lost provider; **#10702**
`17:23` failed-test quote drops `cd` prefix (three other false alarms still open); **#10818** MCP full
parameters, PDF text, `~` paths, detached-file text; **#10816** long-word regex crash; **#10835** no-folder
crash and MCP empty cursor; **#10822** web spacing/tables; **#10826** connector saves; **#10828** browser click;
**#10813** Vulkan override tensor; **#10737** image reading off in `gaia -p`; **#10736** `caveats_only` docs;
**#10741** installer perf; **#10431** voice rules name tools and never fake a save; **#10626** load chat model on
pick; **#10740** MCP warning key; **#10743**; **#10745**; **#10746**; **#10567**; **#10593**; **#10636**;
**#10641**; **#10716**; **#10718**.

**Applies here:** #10615 is the same defect `12-12` found in our own comparison's control arm and `13` found in
our `harness-compare` (every arm gets the reference patch): **a result row that does not name the harness and
model it was produced by can be compared with the wrong one**. #10750/#10785 is our driver's timeout row: **65
of 254** `plan-*.log` files carry `TIMEOUT:` and no phase, round, spend or `incomplete` status, and the model is
never told the limit. #10775 is the KEEP from `12-04` (folding old tool output preserved the pass rate and cut
spend 27%) applied to a local agent: summarize rather than fail. #10829 is a capped write that could not recover
from the cap. **What it would change:** assert `harness` and `model` per row in `harness-compare` results and on
the dashboard, and emit `stop_reason=time`, `incomplete` and last phase from the driver. **Instrument:** a
results-schema assertion and a replay fixture over a stopped log; seconds, no model.

## 5. Small rules that outlive their items

- **`mattpocock/skills` #1616** (`2026-12-16T08:07:20Z`) — removes from `setup-matt-pocock-skills` the
  "edit the file a symlink points to" line added in **#1598**: it lets the skill change a file outside the
  repository that never shows in `git status`. The reporter proposed resolving the link and editing only inside
  the repo root; the author chose removing the line outright. Release still **v1.3.2**.
- **`vercel-labs/skills` #3140** (`2026-12-16T04:44:03Z`) — dev-only CLI preview snapshots and screenshot
  export: an ANSI VT/SGR parser and virtual screen buffer, deterministic state simulation driving real `src/`
  with `FORCE_COLOR=1` and isolated `HOME`/project workspaces, cross-platform CRLF/Windows path normalization,
  22 committed scenes (2 CLI, 12 prompts, 4 add, 4 commands), headless SVG and 2x PNG export, `pnpm
  cli:preview:check`. Excluded from the published package and public API. Release still **v1.11.0**.
- **`kunchenguid/no-mistakes` #1868** (`2026-12-16T09:50:47Z`) — opt-in `worktree.awaiting_agent_ttl`; see the
  header bullet (15 worktrees, 3.0 GB, 14-28 days; recovery ref before cancel; dirty worktrees kept and logged).
  Release still **v1.106.1**.
- **`cursor/plugins` 14 commits, catalogue only** — 3gpp-scout, shiftbrook, moneycoach, memoring, everyn,
  blotato, a Zendesk bridge description note (#1544, #1545, #1546, #1548, #1549, #1550, #1556). Plugin model
  unchanged; standing question 1 unchanged.

## 6. People: Harbor is the eval harness being productised; Exact runs on specs and a machine fleet

Two rows read, each against the question it names.

- **swyx / Latent Space** (`latent.space`, row: *which harness patterns are being productised?*) — **read, moved
  in window.** *"How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest"*
  (**2026-12-15T21:51:03Z**, 57 min podcast, show notes and chapters only; transcript is not on the page). The
  show notes claim Harbor went from the Terminal-Bench team to the standard: *"a Harbor task, from the sandbox
  where an agent does the work to the verifier that decides whether it passes"*; Alex Shaw put Harbor at **500
  trillion tokens a week** at recording and **600 trillion+** by launch; since recording, Manifest announced a
  **$60M seed round** and opened **Harbor Hub** to everyone. The harness-shaped chapters: *"Testing the grader by
  asking agents to cheat"* — the favourite failure was an agent asked to cheat that *"solved the task honestly,
  then pretended to cheat to satisfy the instruction"* — *"How to catch an agent reward hacking the reward
  hacking check"*, *"Turning 'this sucks' into a rubric the next agent can use"*, *"How to stop an expensive eval
  early when a model is losing"*, and *"Picking a model without running every combination"*. Xiangning Lin's
  estimate for one high-quality eval task is **$3K–$10K**. Disclosure in the show notes: swyx is an angel
  investor in Manifest. No measured comparison appears in the show notes. **Answers the row:** the pattern being
  productised is the **eval harness itself** — sandboxed tasks, verifiers and grader tests, early stopping, and
  task sharing — not a new skill/plugin model.
- **Gergely Orosz** (`newsletter.pragmaticengineer.com`, row: *what are teams actually paying for, in harness
  terms?*) — **read, moved in window.** *"One dev, a new language, three months: the story of Exact"*
  (**2026-12-15T17:37:25Z**, paid after section 4; free part read, so no cost figures are in view). Charlie
  Cheever (Expo co-founder) built a new language (`Contract`) and framework (Exact) mostly solo in three months,
  using a fleet of **19** machines (2 Mac Studios, 2 Mac Mini M5, 2 Mac Mini M4, 5 MacBooks, 2 Linux mini PCs,
  3 Hetzner boxes, 3 Windows machines) plus physical phones, all on Tailscale, with a single shared Dropbox file
  listing each machine's strength and capabilities; agents are told *"use the fleet if you want"* and SSH to the
  machine a task needs. Work is tracked as markdown issue files in GitHub, moved to a closed directory when
  done. Harnesses are Claude Code, Codex and Antigravity CLI; Fable 5.2 or Opus 5.5 orchestrates, GPT-Sol 6.2
  writes code, and **two "pedantic reviewers"** review foundational code. The workflow's core is **Linked
  Literate Programming**: roughly **2,000 cross-linked markdown files** (research notes, RFCs, specs, explainers,
  plans, principles) with *"the specs — the LLP docs — the actual source code"*; agents follow links rather than
  loading everything, and the Exact repo had **5,600 commits in November (~180/day), 75% by Charlie**. Chris
  Lattner's counter-quote (2025) is that optimizing a language for the LLM is wrong because *"the most important
  thing is reading the code"*; Orosz's point is that with review thinning, that assumption is changing. Charlie
  calls his own setup *"suboptimal"* and says tooling is not where his time went. **Answers the row:** what is
  being paid for here is models, many machines and a linked spec corpus; the harness is deliberately plain (file
  issues, multi-session terminal, multiple review models), and no spend numbers are in the free part.

**Answers to the rows:** Latent Space supplies the productised eval-harness pattern and its open conflict
(swyx angel in Manifest) with no measurement; Orosz supplies a worked harness of specs-as-source and a machine
fleet with a single-dev count, and no cost figure readable here.

## 7. Measured here this scan

- **The gate is red and still unactionable**: `protocol: 2 failure(s)`, exit **1** — `FAIL note without a
  heading: 2026-11-30-omp-prompt-loop-and-fleet.txt` and `FAIL notes/INDEX.md is missing - run
  tools/notes-index.ps1`. `tools/notes-index.ps1` is **still absent** while `docs/PARALLEL-WORKERS.md` (D5)
  names it the single writer; `notes/` holds **84** files (unchanged from yesterday).
- **Green on nothing, twenty-ninth day** (`15`): `-Repo <empty dir>` -> three `ok` absence lines,
  `protocol: all checks passed`, exit **0**.
- **The gate's waivers are stale** (unchanged): `spec-baseline.txt has 2 entries that no longer reproduce`;
  spec check **`61 checked, 0 error(s) all accepted, 3 warning(s)`**; the known-bad fixture arm green by its own
  test. `tools/prose-bill.py` **still does not exist**; `tools/check-claims.py` does.
- **`omp` moved: 19.7.0** (was 19.6.1); `~/.omp/agent/last-changelog-version` **19.7.0**; `omp read
  omp://changelog.md` still returns *"Documentation file not found"*; no `~/.omp/agent/hooks`, no
  `~/.omp/agent/extensions`, no `.omp/hooks`.
- **`AGENTS.md` moved: 585 lines / 41,800 bytes** (was 583 / 41,619; +2 lines, +181 bytes).
- **Pins unchanged and trees clean**: `agent-skills 1401c8b8`, `anthropic-skills 867f478a`,
  `superpowers 8ca22dba` (`git status --porcelain` empty in each); **60** `SKILL.md` in the three vendor packs
  (plus 1 under `~/.omp/skills`, 61 total checked by the spec checker). Marketplace catalogs re-walked at
  `.claude-plugin/` plus `.muse-plugin/`: **4 files / 8 entries** — `agent-skills 0.6.12`, `superpowers 6.4.2`
  x2, anthropic-skills' 5 entries with no `version` (unchanged).
- **`agentskills.io` re-fetched (249,595 bytes), `dateModified 2026-08-04T22:53:14.470Z`**: **0** occurrences
  of `triggers`; unchanged in substance.
- **Our own instrument still carries the answer key**: `tools/harness-compare.py`'s `SKIP_DIRS` (`:91-92`) still
  does not name `tasks`, and **12** `tasks/<id>/fix.py` reference patches remain.
- **Release fields today:** `gstack` latest **v1.112.0.0** (`2026-12-16T02:30:38Z`) matching main `VERSION`;
  `gstack-evals` newest `weekly-2026-w50` (`2026-12-12T16:35:22Z`); `g-harness-evals` still reports an old
  `trials-2026-11-21-...` tag; `inspect_ai` **0.3.298** (`2026-12-16T13:53:21Z`); `amd/gaia` `releases/latest`
  **v0.28.0** (`2026-12-10T21:24:34Z`) with **v0.28.1-rc7** pre-release (`2026-12-16T03:25:29Z`); `vercel-labs`
  v1.11.0; `compound-engineering` v3.41.0; `no-mistakes` v1.106.1.
- **The working tree is clean** (`git status --short` empty) before this scan's commit.
- **`iimage` read only, no write, and it moved**: head `86cbd89` (was `9d9cb66`), `Cargo.toml` **0.238.0** (was
  0.237.1); `docs/PLAN.json` **227** rows (all done, **99** with `verified_commit`); `docs/rows/` 227; `logs/`
  **254** `plan-*.log`, **65** with `TIMEOUT:`; `docs/RESUME.md` **864,936 B / 11,153 lines**, unchanged, so its
  `:84` (*"180 rows - 176 done, 4 pending, 0 blocked, 0 running"*) and `:92` (*"master `0.212.0`, 0 pending, 0
  blocked"*) claims remain false for a **twelfth** consecutive day.

## 8. Ranked shortlist

1. **A skill description silently cut to 240 characters loses the line that routes it** —
   `amd/gaia` #10647 (`2026-12-15T16:23:30Z`): gaiacpp's 240-character cut dropped *"Use for any request about a
   GitHub repo"* and the skill loaded in **0** of the runs; widening to 480 plus a description naming code
   questions produced a load at call 3 and a correct answer in **12** tool calls against **58**. Ours: **60**
   vendored descriptions, and `tools/check-skills-spec.py` checks the spec maximum (1024) but not what survives
   a 240-character prefix. **Test here:** extend the checker with a 240-character trigger-prefix check and a
   known-bad fixture; seconds, no model.
2. **A negative request must suppress a forced load/fetch** — `amd/gaia` #10783 (`2026-12-16T02:25:20Z`):
   "Don't use the summarize skill" loaded it and "Don't open this link" fetched the page; forced calls now fire
   only on an asking request, at the cost that any "don't" holds them back. Ours: briefs and any routing hook
   (`19`–`23`) have no negation rule. **Test here:** a fixture over our brief/skill-route text with negative
   requests ("do not use skill X") asserting the route stays off; seconds, no model.
3. **Measure a new gate in shadow first, and make "could not observe" a state distinct from pass** —
   `gstack` #5481 (`2026-12-15T18:29:24Z`): 30/30 parity before wiring, `observation_status`
   `complete`/`incomplete` plus `missing_fields`, fail-open hooks, byte-identical gate outputs. Ours: the gate
   still passes green on absence (`15`) for the twenty-ninth day. **Test here:** a fixture where a required
   field is omitted and the result must be `incomplete`, never `pass`; add the two fields to any shadow eval
   row; seconds, no model.
4. **One unreadable record must not stop the other records being checked, and a partial read is never clean** —
   `inspect_ai` #7359 (`2026-12-15T16:19:38Z`) + #7362 (`22:06:02Z`): an unreadable record becomes an
   `unreadable_record` finding naming the key and reason, other evals are still checked, exit 1; a listing that
   cannot be read fails rather than reading as zero records. Ours: `tools/check-claims.py` /
   `tools/protocol-check.ps1` aggregate failures but no fixture covers one unreadable item beside a clean one.
   **Test here:** a fixture with one corrupt record and one clean record; seconds, no model.
5. **A time-limited turn must be told the limit, allow a closing answer, and report `incomplete`, never
   success** — `amd/gaia` #10750 (`2026-12-15T19:23:58Z`) + #10785 (`2026-12-16T02:25:04Z`) + #10760
   (`02:24:50Z`): soft limit warns at half and 80%, separate hard stop, `stop_reason: time`, status `incomplete`,
   exit 1, step log and stop before model spend on a bad log path. Ours: **65 of 254** `TIMEOUT:` rows carry no
   phase, round, spend or status. **Test here:** emit `stop_reason`, last phase and `incomplete` from the
   driver and replay a stopped row; seconds, no model.
6. **An eval row must name the harness and model it was produced by, and a missing baseline is "not compared"** —
   `amd/gaia` #10615 (`2026-12-15T18:38:24Z`): pooling gaiacpp and gaiapy into one trend compared different
   agents; a run naming two harnesses/models is refused; missing baseline is not a failure. Ours:
   `harness-compare` results and the dashboard; `13` already found our own comparison hands every arm the answer
   key. **Test here:** assert `harness` and `model` per results row and render "not compared" for a missing
   baseline in the self-test; seconds, no model.
7. **A worktree parked waiting for an agent is never reaped; an opt-in TTL must keep the head first and refuse
   dirty trees** — `kunchenguid/no-mistakes` #1868 (`2026-12-16T09:50:47Z`): upstream observed **15** worktrees,
   **3.0 GB**, waiting **14-28** days; the TTL is off by default, preserves the run head at a recovery ref before
   cancel, and keeps uncommitted or unanchorable heads running with a logged reason. Ours:
   `C:/Users/kevin/iimage/scripts/run-plan.ps1` and `docs/PARALLEL-WORKERS.md`; the driver's timeout rows are the
   same shape. **Test here:** a TTL/recovery-ref step in the driver's stop path and a fixture that a dirty
   worktree is kept; seconds, no model.

Also in the window, not ranked: `gstack` #5488 (inline diff-matched checklist, budget exact 10019 <= 10020 B),
#5490 (two-line start token stalled resume), #5514 (17 result codes + zero-echo redaction), #5515 (empty
`GSTACK_STATE_ROOT` fell back to real `$HOME`; opaque security IDs clear), #5518 (shadow merge-planner
primitives), #5525 (merge queue authority/scale, 212 PRs in 70 API calls), #5527 (Mermaid `todayMarker` broke on
Dec 16), #5477, #5479, #5484, #5485, #5486, #5487, release v1.112.0.0; `gstack-evals` #620, #621, #623, #624
(pre-spend Stage-0 hardening, zero live spend); `inspect_ai` #7390 (`event_id`), #7338 (sentinel named
endpoints), #7324 (`_reached()`), #7393 (`NaN` in Krippendorff), #7397 (`ended_by_sentinel`), #6658 (seed
dropped), #7347 (`do_sample`), #7322 (Bedrock limits), #7387; `amd/gaia` #10720 (provider fault scenarios),
#10775 (32K summarize), #10829 (`file_write` append), #10747 (quoted tool call not run), #10632 (private
scratch), #10424 (shared guard fixtures), #10806 (redirect hop screening), #10739 (actual program label),
#10717 (missing file lists folder), #10759, #10702, #10818, #10816, #10835, #10822, #10826, #10828, #10813,
#10737, #10736, #10741, #10431; `mattpocock/skills` #1616 (symlink line removed); `vercel-labs/skills` #3140
(dev-only CLI preview snapshots); `cursor/plugins` catalogue.

## 9. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/g-harness-evals` | **zero commits**; no release; last counted report `#90` in `15` |
| `EveryInc/compound-engineering-plugin` | **zero commits**; release v3.41.0 (`2026-12-15T15:00:45Z`, pre-window) |
| `addyosmani/agent-skills` | **zero commits**; release 0.6.19; pin `1401c8b8` |
| `anthropics/skills` | **zero commits**; pin `867f478a` |
| `obra/superpowers` | **zero commits**; v7.1.0 released 2026-12-12T00:03:32Z; pin `8ca22dba` |
| `dsifry/harnesseval` | **zero commits**; dormant since 2026-10-27 |
| `asmartbear/asb-skills` | **zero commits**; dormant since 2026-10-22 |
| `ai-evals-course/evals-skills` | **zero commits**; dormant since 2026-09-24 |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits**; hook catalogue and observe-not-intercept boundary unchanged |
| `cursor/plugins` | **14 commits, catalogue only** — 3gpp-scout, shiftbrook, moneycoach, memoring, everyn, blotato, Zendesk description note. Plugin model unchanged; standing question 1 unchanged |
| `agentskills.io` specification | **re-fetched (249,595 bytes), `dateModified 2026-08-04T22:53:14.470Z`** — **0** `triggers`; unchanged |
| `martinfowler.com` (Böckeler outlet) | **moved just before the window** — "Fragments: December 15" (`2026-12-15T14:29-05:00` / `14:29Z`? feed `updated 2026-12-15T09:29-05:00`), not read as one of the two people this scan; its notes report computational-before-inferential extraction, guardrails adding ~a dozen calls and ~10 s response latency, data contracts useful but missing implicit expectations, and zero-trust / agile threat-modelling teams coping better with LLM-fuelled attacks. Available to read next scan if wanted |
| `simonwillison.net` (Willison row) | **moved**, not one of the two read: "Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)" (`2026-12-15T23:54:07Z`, link blog + video) announces `datasette-agent-sandbox-sprites`, a first backend for a planned `datasette-agent-sandbox` abstraction; no test, gold case or control. Also "datasette 1.0a49" (`2026-12-16T05:30:37Z`) |
| `www.producttalk.org` (Torres row) | **moved** (two posts dated `2026-12-16T14:00Z` and `14:05Z`), not re-read; last read in `15` |
| `newsletter.kentbeck.com` (Beck row) | **moved** — "Tired: Build/Buy, Wired: Own/Rent" (`2026-12-16T14:02:58Z`), paid after the opening paragraph (Gusto's paycheck calculation vs the rest of its service); not readable in full, not one of the two rows read |
| `www.svpg.com`, `ampcode.com`, `itamargilad.com` | **checked, nothing in window** — Cagan newest 2026-11-06; Amp feed empty/newest 2026-12-03; Gilad newest 2026-11-17 |
| `lucumr.pocoo.org` (Ronacher row) | **feed `updated` 2026-12-16T06:07Z, newest post still 2026-12-13** (read in `15`); no new reading |
| `martinfowler.com` feed | `updated` **2026-12-15T09:29-05:00** ("Fragments: December 15"), newer than last read (`13`); noted above |

## 10. Queue updates

`SOURCES.md` gains this window's read marks and the 2026-12-16 scan-log block. `PEOPLE.md` records Latent Space
(read, moved — Harbor as the productised eval harness, $60M seed, 500T->600T tokens/week, grader-cheat tests,
disclosed angel) and Orosz (read, moved — Exact: specs as source, ~2,000 linked LLP files, 19-machine fleet,
5,600 commits in November). `README.md`'s report list gains the 2026-12-16 row.

Rule 4 keeps this commit to four paths: `HARNESS-NEWS-2026-12-16.md`, `SOURCES.md`, `PEOPLE.md`, `README.md`.
The working tree was clean before this scan.
