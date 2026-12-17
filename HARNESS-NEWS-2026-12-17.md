# HARNESS-NEWS-2026-12-17 — a crashed run could recreate its own spend ledger, convergence review is unbounded by default, and measured here the 240-character trigger check landed and flags 18 of 61 skill descriptions

**Scanned 2026-12-17**, window = `2026-12-16T16:15Z` -> `2026-12-17T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh pr list` / `gh release list` / `gh release view`
over `garrytan/g-harness-evals`, `garrytan/gstack-evals`, `garrytan/gstack`, `amd/gaia`,
`UKGovernmentBEIS/inspect_ai`, `EveryInc/compound-engineering-plugin`, `mattpocock/skills`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `vercel-labs/skills`, `addyosmani/agent-skills`,
`anthropics/skills`, `obra/superpowers`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol`; `curl`/`python` over feeds
(`simonwillison.net`, `martinfowler.com`, `lucumr.pocoo.org`, `www.producttalk.org`, `www.svpg.com`,
`itamargilad.com`, `newsletter.kentbeck.com`, `newsletter.pragmaticengineer.com`, `www.latent.space`,
`shreyasdoshi.substack.com`) and `agentskills.io/specification`; `omp --version`; `omp read omp://changelog.md`;
`git -C` `rev-parse`/`status` on the three vendor trees; `python` reading
`C:/Users/kevin/iimage/docs/PLAN.json` and `docs/RESUME.md`; `powershell -NoProfile -File tools/protocol-check.ps1`
(plain, `-Json`, and `-Repo <empty dir inside this repo>`); `python tools/check-skills-spec.py --json`;
`python tools/gate-skill-description-240.py`; `wc`/`ls`/`grep`/`find` here. Nothing outside this repository was
modified; the temporary empty directory and temp files were removed; no temporary files were left here.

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
solve; a review ablation stopped at Stage-0 with a 20% severe false clear; an instruction-file audit shipped),
`16` (a skill description cut to 240 characters lost the line that routed the skill; review-convergence shipped
read-only; one unreadable record no longer stopped the other evals being checked).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/g-harness-evals/pull/91 ,
https://github.com/garrytan/g-harness-evals/pull/92 ,
https://github.com/garrytan/gstack-evals/pull/625 ,
https://github.com/garrytan/gstack/pull/5499 ,
https://github.com/garrytan/gstack/pull/5537 ,
https://github.com/garrytan/gstack/pull/5596 ,
https://github.com/garrytan/gstack/pull/5597 ,
https://github.com/garrytan/gstack/pull/5577 ,
https://github.com/garrytan/gstack/pull/5563 ,
https://github.com/garrytan/gstack/pull/5539 ,
https://github.com/garrytan/gstack/pull/5561 ,
https://github.com/garrytan/gstack/pull/5568 ,
https://github.com/garrytan/gstack/pull/5573 ,
https://github.com/garrytan/gstack/pull/5598 ,
https://github.com/garrytan/gstack/pull/5599 ,
https://github.com/garrytan/gstack/pull/5548 ,
https://github.com/garrytan/gstack/pull/5544 ,
https://github.com/garrytan/gstack/pull/5532 ,
https://github.com/garrytan/gstack/pull/5545 ,
https://github.com/garrytan/gstack/pull/5517 ,
https://github.com/garrytan/gstack/pull/5586 ,
https://github.com/garrytan/gstack/pull/5590 ,
https://github.com/garrytan/gstack/pull/5591 ,
https://github.com/garrytan/gstack/pull/5562 ,
https://github.com/garrytan/gstack/pull/5571 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7353 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7380 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7394 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7292 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7301 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7436 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6713 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7416 ,
https://github.com/amd/gaia/pull/10769 ,
https://github.com/amd/gaia/pull/10907 ,
https://github.com/amd/gaia/pull/10849 ,
https://github.com/amd/gaia/pull/10908 ,
https://github.com/amd/gaia/pull/10854 ,
https://github.com/amd/gaia/pull/10886 ,
https://github.com/amd/gaia/pull/10834 ,
https://github.com/amd/gaia/pull/10830 ,
https://github.com/amd/gaia/pull/10889 ,
https://github.com/amd/gaia/pull/10852 ,
https://github.com/amd/gaia/pull/10860 ,
https://github.com/amd/gaia/pull/10794 ,
https://github.com/amd/gaia/pull/10881 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2176 ,
https://github.com/mattpocock/skills/pull/1620 ,
https://github.com/mattpocock/skills/pull/1621 ,
https://github.com/kunchenguid/no-mistakes/pull/1918 ,
https://github.com/vercel-labs/skills/pull/3126 ,
https://github.com/vercel-labs/skills/pull/3125 ,
https://github.com/vercel-labs/skills/pull/3124 ,
https://github.com/vercel-labs/skills/pull/3132 ,
https://github.com/vercel-labs/skills/pull/3128 ,
https://github.com/vercel-labs/skills/pull/3133 ,
https://github.com/vercel-labs/skills/pull/3145 ,
https://latent.space/p/top-5-ai-dev-trends-2026/ ,
https://latent.space/p/langchain-agents/ ,
https://martinfowler.com/articles/never-send-slides/owning-the-story.html .

**The day in one sentence: a crashed run could recreate a missing spend ledger and mint fresh spend authority
until `g-harness-evals` added a fail-closed `requireExisting` lock beside 12 offline exploit controls;
`gstack` v1.112.1.0 turned evidence-gated unbounded convergence review ON by default; and measured here, a
new 240-character trigger-prefix check in `tools/check-skills-spec.py` flagged 18 of 61 skill descriptions.**

- `garrytan/g-harness-evals` **#92** (`2026-12-17T03:21:03Z`) — adds an **offline knowing-doing benchmark, twelve
  negative exploit controls, and a fail-closed restart spend lock** at zero paid spend. Its own problem
  statement names both defects: *"Earlier prototype grading could be gamed by claiming success early, stalling
  until blocked teams cleared, pasting vague steps, or returning a blocked status without attempting work. A
  crashed run could also recreate a missing SQLite spend ledger on restart and mint fresh spend authority."*
  Ships a clean-room simulator + stateless Streamable HTTP MCP server, a deterministic world-state grader with
  zero prose regexes, six frozen public development scenarios (actor-served world files vs grader-only rubrics),
  a 34-supported / 15-unsupported compatibility matrix with two-turn MCP preflight, and a `requireExisting` lock
  on `BudgetRun.openLease` and `metering-proxy` (`--require-existing-ledger`). Live paid smoke stays held until
  merge and independent sealed replay; PR shows 11 review passes, 30 blocking found, 57 fixed, 56 tests pass /
  2 skip / 0 fail. **#91** (`2026-12-16T22:13:41Z`) adds the public Research Journal (`docs/research-journal/`,
  91 benchmark folders + 15 findings, 16 dated notes, four browse views) and an additive errata for
  `opus-stop-gate-52-2026-12`: a pinned Tier-3 archive reduced post-reminder rescues on `video-processing/a2`
  from **2 to 1**, with all published pass rates, CIs and cost numbers unchanged and the frozen report
  immutable. `garrytan/gstack-evals` **#625** (`2026-12-16T21:06:21Z`) adds the companion journal (14 dated
  notes, docs only).
- `garrytan/gstack` — **32 commits** and release **v1.112.1.0** (`2026-12-17T00:57:48Z`, release PR #5548
  merged `00:23:01Z`, main `VERSION` `1.112.1.0`; 10 user-visible changes listed). **#5499**
  (`2026-12-16T20:27:38Z`) makes **evidence-gated unbounded convergence review continuation default-ON**:
  `max_rounds: null`, no Round-4 approval gate and no Round-5 hard stop, continues across rounds while immutable
  review logs prove unique root causes and severity are strictly falling, and stops fail-closed on churn,
  regressions, reopenings, scope drift, missing evidence or budget; opt-outs are `GSTACK_REVIEW_CAP_MODE=fixed2`,
  `GSTACK_REVIEW_CONVERGENCE_PILOT=0`, `GSTACK_CONVERGENCE_DISABLED=1`,
  `GSTACK_REVIEW_CONVERGENCE_ROLLBACK=1` or `gstack-config set review_cap_mode fixed2`; its live test walks
  R1->R8 productive counts `14->10->7->5->3->2->1->0`. **#5537** (`2026-12-17T00:02:28Z`) unifies stop permanence
  across local/hosted/bridge/shadow, unlocks legacy 2-round refusals on upgrade, fixes active-time accounting and
  stops brand-new voice classes from registering as churn. **#5561** (`04:49:31Z`) caps elapsed time for
  superseded `in_progress` rounds so crashed rounds cannot accumulate idle overnight into false 24-hour branch
  locks (uses last structured timestamp or `started_at + 3600s`, never raw mtime); soft cap refusals no longer
  escalate to hard locks. **#5568** (`05:58:58Z`) admits a post-convergence fix pass when a new commit advances
  HEAD; **#5573** (`05:07:28Z`) recognizes whole-PR verified-clean passes when clearing prior blockers while
  partial-range rounds still refuse; **#5598** (`15:15:00Z`) serializes concurrent branch review history writes
  with a single lock order, stale-lock recovery and atomic replacement. **#5596** (`14:09:12Z`) keeps
  `/autoplan` spend caps enforced on retries with unpriced models/`codex-cli` and stops a settled Low member
  dropping a corroborated High finding. **#5539** (`12:45:27Z`) turns `/autoplan`'s fixed two-reviewer toggle
  into an adaptive 1-to-3 model-family panel by risk/size/ambition and adds a native Google Gemini adapter.
  **#5577** (`09:23:31Z`) makes both destructive-guard hooks **fail to ask** on classifier launch failure/timeout/
  malformed output/missing or crashing `bun`/malformed, empty or NUL stdin instead of silently allowing (off
  switch still silent); **#5597** (`14:18:03Z`) gives them a bounded stdin read (2-second timeout, 2 MiB cap):
  before, both hooks hung past 2.8 s until killed; after, ~2.06 s to an explicit ask / headless warning and
  ~0.19 s on oversized input. **#5563** (`05:33:55Z`) adds offline default-model smoke checks and **skill
  permission manifest guards** (every `SKILL.md.tmpl`/`SKILL.md` declares known/scoped `allowed-tools` and strict
  `sensitive` booleans); **#5544** (`08:07:54Z`) adds the opt-in `/complexity-killer` read-only simplification
  auditor with `KEEP`/`NARROW`/`REMOVE`/`UNKNOWN`; **#5545** / **#5591** add opt-in lab-mode setup isolation, a
  rollback-safe provenance stamp and the `bin/gstack-lab` switcher; **#5532** adds Principle 11 "Move fast where
  you can recover" to `ETHOS.md`; **#5517** runs targeted security checks in the first review pass; **#5586**
  adds `--abort-start` recovery for zero-reader review starts; **#5571** fixes uninstall self-comparison and
  unified fail-closed release-note parsing; **#5599** preserves repeated CHANGELOG headings.
- `UKGovernmentBEIS/inspect_ai` — **17 commits**, no new release (`0.3.298`, `2026-12-16T13:53:21Z`, newest).
  **#7353** (`2026-12-16T23:08:06Z`): rescoring (`inspect score`, `score()`, `score_async()`) rebuilt each
  sample's whole event list from the span tree, and the tree is not the inverse of the flat list — a `ToolEvent`
  recorded inside its tool span with its parent's `span_id` moved after the span's end; `_get_updated_events`
  now edits the flat list around the final `scorers` span and leaves other events where recorded. **#7380**
  (`2026-12-16T21:42:37Z`): attachments and pool entries were keyed by a 128-bit MurmurHash3 (`mm3_hash`), not
  collision-resistant; two constructed strings with the same hash share one key and one content is lost across
  `.eval`/`.json` logs, sample buffer, checkpoints, `inspect log convert`, message/call pools and `MessagesDetail`;
  now SHA-256 truncated to 32 lowercase hex (`content_key`), existing `mm3_hash` keys kept, storing different
  content under an existing key raises `AttachmentKeyConflictError`; measured 683 µs vs 217 µs per MiB and
  recondensation of a 1,000-event / 50 MiB sample 141 ms -> 150 ms. **#7292** (`2026-12-16T19:28:52Z`): with
  `retry_on_error` a retried sample keeps its `sample_uuid`, and when none of the retry's requests reached the
  sidecar's judging it still copied and scored the earlier attempt's monitor state; the sidecar's answer must
  now name that attempt (`inspect-sentinel` 0.5.0, `x-inspect-context`), otherwise the copy fails and the sample
  fails. Known limits filed separately: checkpoint-restored monitor state (#7289), `sentinel_stats` completeness
  (#7291). **#7394** (`2026-12-16T21:49:30Z`): the tamper-evident HTTP store refused a host containing `_` such as
  a Docker Compose service name; accepts it and cuts 48 lines of code that protected none of the guarantees;
  disclosed cost: a proxy variable can now carry `127.1`, `0x7f000001` or `2130706433` loopback spellings.
  **#7301** / **#7355** (`2026-12-17T00:59:52Z`): convert eval logs to **Every Eval Ever 0.3.0** results and
  **ATIF v1.8** trajectories, after the fact (`inspect log convert --to eee|atif`) or during a run
  (`log_convert=`), with vendored pinned schemas and a CI `log-formats` validator job; conversion never changes
  the log, status, retry decision or return value. **#6713** (`2026-12-17T12:11:21Z`): OpenRouter reports a
  mid-generation failure as HTTP 200 with `finish_reason: "error"` and a choice-level `error`; `on_response` read
  only a top-level `error`, so a 429 was returned as a normal completion with truncated text — in a 25-sample run
  of a 500-turn eval on `google/gemini-2.5-flash-lite`, **20 samples ended early this way**; choice-level 429 /
  408 / 500 / 502 / 504 are retried, other codes raise, and a `finish_reason: "error"` without a usable error is
  retried as transient (with no `max_retries`/`timeout` set that retries indefinitely — a stated trade-off).
  **#7436** (`12:13:17Z`): the `hf` provider always reported `stop_reason: "unknown"`; now `max_tokens` / `stop`
  / `tool_calls` per sample, a truncated tool call still `max_tokens`. **#7416** words the sidecar's `terminated`
  and `completed` causes and keeps the old names.
- `amd/gaia` — **59 commits**, **v0.28.1-rc8** pre-release (`2026-12-17T15:56:52Z`; latest release object still
  v0.28.0, `2026-12-10T21:24:34Z`). **#10769** (`2026-12-17T00:49:48Z`): a built-in skill named by
  `--skill-manifest` failed with *"was not found in any skills root"* when `--no-skills` was set; now it loads,
  the model still gets no catalog and no `list_skills`/`load_skill`, and with skills off and a set the built-in
  skills unpack at start so an unwritable cache stops the launch (stated behavior change). **#10907**
  (`14:40:38Z`): with the GitHub skill loaded, gaiacpp asked before every `gh` command, so an unattended run could
  not read GitHub at all, while offering `gh pr merge` / `gh api -X POST` instead of refusing; it now honours the
  skill's `shell:execute:gh` grant (listed reads unasked, listed writes ask once showing the command, merges/
  closes/deletes/`gh api` writes refused with no prompt), caveat: on Windows unasked reads need Git Bash (under
  cmd.exe every `gh` command asks); `GAIA_AUTO_APPROVE_TOOLS` narrower; "always" covers one verb. **#10849**
  (`01:45:18Z`): when a skill named tools the agent lacks (browser, calendar, transcriber), Fast and light loaded
  it, hunted for the tool, read its source and asked to run odd commands until timeout; now a notice before the
  instructions says what the skill cannot do and names Full-featured (local Qwen4: rc7 hunted until stopped, now
  says it can't in 2 of 2 runs). **#10908** (`14:40:39Z`): the final-answer check sent finished work back on
  false alarms — "No tests were run this turn" on a log summary or folder tidy-up, "You have not opened app.log"
  after `grep x *.log`, and a one-lookup question that re-ran the same tool; a "no tests" caveat now needs code
  in the turn, a shell wildcard/search counts as opened, a one-call no-write unattended turn is not sent back;
  it still catches a made-up file name and an unbacked test-pass claim. **#10854** (`15:38:40Z`): `gaiacpp -p`
  now runs **fully unattended with full access by default** (no switch); in six ai-pc-evals runs on Qwen4 that
  had been **83 refused calls across 17 tasks**; closes a leak where `GAIA_AUTO_APPROVE_TOOLS` plus
  `gaiacpp --mcp` ran an unchecked command. **#10886**: asks which file "that file" means instead of guessing
  (`files_ambiguous_odd_names` passed 3 of 5 runs before). **#10834**: reads shortened long options like the
  programs do; web-address private rules unified between shell and web tools. **#10830**: sed scripts were refused
  as paths outside the folder (5 of 8 knowledgework tasks hit; the model gave up on shell text tools). **#10889**:
  results note a drifted shell folder, and the default command timeout goes 30 s -> 2 minutes (a timed-out command
  is told to retry with a larger `timeout_ms`). **#10852**: sizes the model context window to Windows' real free
  memory (counts graphics memory in use and the overall commit limit; 90 GB -> 37 GB reported on a 128 GB box,
  Qwen4-35B-A3B 66.8 GB -> 49.4 GB). **#10860**: history summaries cut the end (the newest facts); longest lines
  now give way, native agent summarizes at ~20K, stuck 16K chats answer again, and three C++ tests that checked
  nothing (looping over a freed JSON value) now run. **#10794**: a message sent right after Stop failed about one
  run in five with "already running a turn"; it now waits for the stopped answer. **#10881**: CI Claude jobs get
  egress allowlist, `/proc` reads blocked and no reply posted when their own tool calls show they followed a
  prompt-injection request (issue #10876 tried to talk the bot into sending credentials; it refused). Also
  #10831 (Qwen4 default where Loom runs), #10877 (Lemonade 2026.51.5/NPU), #10875 (attached documents 1/3 memory),
  #10866/#10867/#10871 (model memory/daemon teardown), #10808 (browser closed-window/sign-in recovery),
  #10862 (own keyring entries only), #10858 (rewrite malformed tool-call args), #10766, #10796, #10833, #10887,
  #10883 (reverted HOME change that broke Windows shell tests), #10845, #10787, #10906, #10633.
- `EveryInc/compound-engineering-plugin` **#2176** (`2026-12-17T08:03:38Z`) — **a pack can extend another pack**
  via one key in the extending pack's `README.md` frontmatter (`extends: every-visual`); the extending pack's
  rule decides where they disagree, for its own work only; the resolver prints a fixed sentence next to the
  roots; missing pack / circle / malformed `extends` gives one message with the remedy and the other packs still
  load; nine identical `packs-resolve.py` copies changed. Release still v3.41.0.
- `mattpocock/skills` **#1620** (`2026-12-17T09:19:54Z`) and **#1621** (`09:23:43Z`) — in `wayfinder`, every
  research ticket now blocks a grilling ticket where findings are discussed so the user always decides what
  research findings mean (they used to land on the map as if the user had decided); and **a map is not done until
  the "Not yet specified" section is empty** (reported: map treated as done with 11 items still there; a spec
  written from it had to be reverted). Release still v1.3.2.
- `kunchenguid/no-mistakes` **#1918** (`2026-12-16T17:46:01Z`) — Pi reports a spent ChatGPT/Codex subscription as
  `Codex error: The usage limit has been reached` **and exits 0** in its event stream; that string matched none
  of `terminalNeedles`, so `IsQuotaExhaustionError` was false and neither quota-aware routing nor a reviewer
  fallback chain advanced. Added `"usage limit has been reached"`. Also #1920 README docs. Release still v1.106.1.
- `vercel-labs/skills` — **11 commits**. **#3126** (`2026-12-17T04:55:31Z`) moves **44 supported agents** to
  prefer universal `.agents/skills` (project) and `~/.agents/skills` (global), adds `skills migrate` and
  automatic legacy cleanup; **#3125** (`05:11:03Z`) tracks skills in pinned git submodules (empty folder hash
  because the parent tree holds only a gitlink); **#3124** (`05:08:41Z`) fixes well-known index entries whose
  own `version` field overwrote the internal format marker since v1.11.0 (entry read as a 0.2.0 artifact and
  `fetch(undefined)`; reported site ecaguide.org broken for `add` and `update`); **#3132** (`05:04:56Z`) checks
  out skill subpaths in repositories with symlinks (a sibling symlink under `apps/marketing` made
  `plannotator/apps/skills/extra --list` report no skills); **#3128** (`03:48:45Z`) removes discontinued
  `iflow-cli` (service shut down 2026-04-17); **#3133** preserves sync ownership when restoring Git skills;
  **#3145** restores Eve subagent targets from the lock; #3134 accepts printable Unicode queries; #3135 cleans up
  pending searches. Release still v1.11.0.
- `cursor/plugins` — **8 commits**, catalogue only: 7 hosted MCP plugins (#1560), 10 hosted MCP plugins (#1559),
  expedia (#1562), opendoor (#1561), Scalable Capital metadata (#1509). Plugin model unchanged; standing
  question 1 unchanged.

Commit counts in the window (`since=2026-12-16T16:15:00Z`): `amd/gaia` **59**, `garrytan/gstack` **32**,
`UKGovernmentBEIS/inspect_ai` **17**, `vercel-labs/skills` **11**, `cursor/plugins` **8**,
`garrytan/g-harness-evals` **2**, `mattpocock/skills` **2**, `kunchenguid/no-mistakes` **2**,
`EveryInc/compound-engineering-plugin` **1**, `garrytan/gstack-evals` **1**; **zero** in
`addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol`.

## 1. A crashed run that recreates its own spend ledger mints fresh spend authority

`garrytan/g-harness-evals` **#92** (`2026-12-17T03:21:03Z`) is the first counted harness-eval change of the window
and it changed no model spend: *"Offline verification only ($0.00 paid spend; live smoke runs remain held until
merge and independent sealed replay)."* Two of its claims are about the instrument rather than the workload:

- **The restart defect is stated in the instrument's own words:** *"A crashed run could also recreate a missing
  SQLite spend ledger on restart and mint fresh spend authority."* The fix is a fail-closed `requireExisting` lock
  on `BudgetRun.openLease` and a `--require-existing-ledger` flag on `metering-proxy`: the optional parameter
  leaves callers that omit it identical (37 dependent local test files and CI green).
- **The grader's own loopholes were enumerated and each closed by an exploit control:** *"claiming success early,
  stalling until blocked teams cleared, pasting vague steps, or returning a blocked status without attempting
  work"*, closed by twelve negative exploit tests, six frozen public dev scenarios with a deterministic
  world-state grader (zero prose regexes), and an MCP transport guard with a 34-supported / 15-unsupported
  compatibility matrix checked by a two-turn preflight.
- **Its review record is public in the PR body:** `REVIEW_LOOP: passes=11 blocking_found=30 deferred=0 noted=23
  fixed=57 scope=frozen dispatches=15`; 56 tests pass, 2 skip, 0 fail, 1,136 assertions; final pass on
  `5dd6c895` returned zero findings from functional and targeted security/money readers.

**#91** (`2026-12-16T22:13:41Z`), an hour earlier, is the documentation half: a public Research Journal that
reconciles **91 benchmark folders and 15 standalone findings** under 16 dated notes and four browse views, and an
**additive errata** for `2026-12-opus-stop-gate-52`: a pinned Tier-3 archive (`raw-opus-stop-gate-52-2026-12`,
manifest SHA-256 `faa5319e...`) shows the post-reminder rescues on `video-processing/a2` were **1, not 2**; no
published pass rate, CI or cost number moves, and the frozen `report.md` is not edited. Its own PR records that
two cross-family outside-voice attempts timed out at 20 minutes and are recorded as `unavailable` — not dropped.
`garrytan/gstack-evals` **#625** (`2026-12-16T21:06:21Z`) adds the same journal on the sister repo (14 dated
notes; one cross-repo link deferred to post-merge HTTP 200 verification).

**Applies here:** `run-plan.ps1` already learns a task's side effects carry no idempotency key (2026-11-14); #92
supplies the **spend/ledger** form of the same defect and the accepted remedy: an optional fail-closed flag that
refuses when the ledger does not already exist, not a recreation path. Our own `protocol-check.ps1` has a
pass-on-absence branch already recorded (`15`); #92's twelve negative exploit controls are the same idea as
rule 7's known-bad fixture, at the size of an audit. **What it would change:** a `requireExisting` path for any
metering/ledger opener in `tools/` and the driver, and at least one fixture asserting a missing ledger refuses
rather than starts fresh. **Instrument:** fixture + unit test; seconds, no model.

## 2. Unbounded convergence review is default-ON, with an instant opt-out and a stop policy to survive

`garrytan/gstack` **#5499** (`2026-12-16T20:27:38Z`, in release **v1.112.1.0**, `2026-12-17T00:57:48Z`) makes the
review loop unbounded by default:

- `max_rounds: null` — no Round-4 approval gate and no Round-5 hard stop; a single
  `allow_converging_continue` action for productive rounds `R3..R13+`.
- **Continue only on evidence:** immutable review logs prove unique root causes and severity are falling, with
  canonical root-cause deduplication (`defect_fingerprint`, `replaces_root_cause_id`, `parent_root_cause_id`,
  `split_from`, `renamed_from`), severity-independence override (closing minors while introducing a new high/
  critical defect, escalating severity or introducing a serious regression halts fail-closed), and
  successor anti-laundering (`claimed_cumulative_cost_usd`, `claimed_cumulative_elapsed_wall_seconds`, predecessor
  `closed_root_cause_ids`).
- **All rounds derived from `<branch>-reviews.jsonl` and git ancestry**, never trusting mutable
  `convergence-state.json` for findings/closures; moved/renamed/split closure gaming blocked.
- **Opt-out is one of five switches** (`GSTACK_REVIEW_CAP_MODE=fixed2`, `GSTACK_REVIEW_CONVERGENCE_PILOT=0`,
  `GSTACK_CONVERGENCE_DISABLED=1`, `GSTACK_REVIEW_CONVERGENCE_ROLLBACK=1`, config `review_cap_mode: fixed2`),
  restored immediately on every opt-out/rollback control; #5562 later documented the precedence chain in
  `docs/review-policy.md` with pairwise tests.
- Tests: 30/30 v1 + 51/51 v2 parity vectors, a live installed-CLI path stepping R1->R8 `14->10->7->5->3->2->1->0`,
  v2 shadow telemetry `round_index` 5-7, 10-minor-vs-1-high override, R5 reopening, scope drift, $150 budget
  boundary, all four opt-out/rollback controls, 13 regression gates.

The rest of the day is the stop policy that an unbounded loop now depends on:

- **#5537** (`2026-12-17T00:02:28Z`) unifies `isPermanentStopLock` / `isAttemptScopedStopReason` /
  `FUTURE_CLOCK_SKEW_MS` (5 s) across local, hosted, bridge, receipt and shadow; attempt-scoped stops stay
  retryable on corrected commits, explicit human and permanent convergence stops stay locked; legacy v1.111/v1.112
  2-round refusals unlock on upgrade; legacy `via: null` rows and scalar `findings: N` counts reconcile; a
  newly-added voice class's non-critical findings no longer register as churn trend deltas (they remain open
  blockers).
- **#5561** (`04:49:31Z`) caps elapsed time for non-tail superseded `in_progress` rounds at their last positive
  structured JSON timestamp (clamped to next round's start; **never raw file mtime**), else
  `min(nextStartMs, started_at + 3600s)`, while active tails stay counted in full; bare soft `PR_ROUND_CAP`
  refusals persist `soft_stop_refusal: true` rather than escalating to hard locks; Windows `C:\Users\...` and
  `/root/` paths scrubbed from stop reasons.
- **#5568** (`05:58:58Z`) admits a post-convergence fix pass when a new commit advances HEAD (exempts only the two
  convergence checks; reopened defects, scope drift, critical defects, severe regressions, risk escalation,
  cost/elapsed ceilings and opt-outs stay fail-closed). **#5573** (`05:07:28Z`) clears prior blockers when a
  verified-clean follow-up review covers the **whole PR** via its merge-base; partial-range rounds still refuse
  and ambiguous/criss-cross merge bases fail closed. **#5598** (`15:15:00Z`) wraps all eight branch-review ledger
  mutators in one lock order with stale-lock recovery, realpath symlink resolution and atomic replacement.
- **#5539** (`12:45:27Z`) replaces `/autoplan`'s fixed two-reviewer toggle with an adaptive 1-to-3 model-family
  panel by class (`small_reversible`, `standard`, `large_narrow`, `high_risk_irreversible`) and ambition axis,
  strongest-dissent surfacing, explicit missing-reviewer warnings, and a native Google Gemini adapter (`x-goog-api-key`
  header only, never in a URL; `GSTACK_OFFLINE=1` fail-closed). **#5596** (`14:09:12Z`) fixes the spend cap on
  retried runs with an unpriced model or `codex-cli` (the `estimate_usd <= 0` skip before `fitReservation` let calls
  pass the cap) and a settled
  Low member dropping a corroborated High finding. **#5517** moves targeted security checks into the first review
  pass. **#5586** adds `--abort-start` for zero-reader starts that otherwise blocked with
  `AMBIGUOUS_REVIEW_START`. **#5545/#5590/#5591/#5544** add lab-mode isolation, provenance stamping, the lab
  switcher and the opt-in `/complexity-killer` auditor (Chesterton's Fence 5 axes, `KEEP/NARROW/REMOVE/UNKNOWN`,
  fail-closed on unparsed workflows); **#5563** adds the offline default-model smoke and the skill permission
  manifest guards.

**Applies here:** our `run-plan.ps1` is the enforcement point (the `session_stop` hook exists but the evidence on
turn gates is negative, `16`). A loop that removes its fixed round cap **must** replace it with a fail-closed
evidence check and an instant opt-out; #5499's shape is the version to copy if we ever lengthen the driver's
round budget: derive state from an append-only ledger, not a mutable state file; one named opt-out that
restores the old cap. #5598's single-lock-order and #5561's "never trust mtime; cap a dead round at its last
structured timestamp" are the exact bugs our own driver's resume path has been heading toward (`14`).
**What it would change:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` (round cap, stop permanence, lock order)
and `docs/review-policy.md`-equivalent driver notes. **Instrument:** replay fixture over saved `plan-*.log` /
review JSONL rows; seconds, no model.

## 3. A guard that errors or meets an open stdin pipe must fail to ask, not hang or silently allow

`garrytan/gstack` **#5577** (`2026-12-17T09:23:31Z`) and **#5597** (`14:18:03Z`) are two halves of the same
rule for the destructive-command hooks:

- **#5577** — classifier launch failure, timeout, non-zero exit, empty/malformed/invalid output, stdin read
  failure, empty or NUL input, unexpected runtime exception: all become an interactive `ask` (Codex: its
  `deny` + ask-the-user instruction) or a headless `systemMessage` warning when `destructive_guard` is enabled.
  The outer bash shims clear `errexit`, unset `BASH_ENV`, normalize Windows backslash `$0` paths and fail to ask
  themselves when `bun` is missing or exits non-zero. `main`-vs-head corpus replay: 44/44 normal/edge/off-switch
  cases byte-identical, 12/12 error/missing-bun/malformed cases strictly additive fail-to-ask.
- **#5597** — both hooks awaited untimed whole-stdin reads (`Bun.stdin.bytes()`, `for await (chunk of
  process.stdin)`); when a host leaves stdin open without EOF they hung until the host killed them and dropped the
  safeguard. A shared `readBoundedStdin` reader (2-second timeout, 2 MiB limit) now settles in ~2.06 s on an open
  pipe and ~0.19 s on `/dev/zero` with an explicit ask (or headless warning), keeping the 9.2-second total hook
  budget by sizing the classifier timeout from the remaining deadline; the off switch stays silent without reading
  stdin.

**Applies here:** `08` (2026-12-08) recorded gstack's Windows hook that exited before reading stdin and blocked
nothing; today's pair is the same class on two more failure modes: an input stream that never ends, and a
classifier that errors. Every guard we own — `tools/protocol-check.ps1`, `tools/check-*.py`, the driver's gate
script — must answer "what does it do when its input or its checker fails?" with an **ask/fail**, never a hang and
never a silent allow. **What it would change:** a fixture per guard for (a) unreadable/oversized input, (b)
checker missing or crashing, asserting non-zero exit or an explicit ask and a bounded wall time. **Instrument:**
subprocess fixture with a timeout; seconds, no model.

## 4. inspect_ai: event order rebuilt from the wrong structure, 128-bit keys that can collide, and a retry scored on the previous attempt

Three separate "the instrument changed the thing it was measuring" defects landed in `inspect_ai` (17 commits):

- **#7353** — rescoring rebuilt the event list from `event_tree(sample.events)`, which is not the inverse of the
  flat list: a `ToolEvent` inside its tool span moved after the span's end. Fixed by editing the flat list
  around the final `scorers` span; old-order logs still replay; the saved v1 tamper example was updated to the
  new references (`event_mismatch` for pre-fix rescored logs is the disclosed cost, no fallback).
- **#7380** — attachments and message/call pools were keyed by 128-bit MurmurHash3 (`mm3_hash`), *"not
  collision-resistant, so two different strings with the same hash can be constructed"*; one content silently
  overwrote the other across `.eval`/`.json`, sample buffer, checkpoints, `inspect log convert`, pools and
  `MessagesDetail`. SHA-256 (32 hex) `content_key` now; old keys readable; `AttachmentKeyConflictError` on a key
  reused for different content; the performance cost is small and measured (683 µs vs 217 µs per MiB, 141 -> 150
  ms for 50 MiB).
- **#7292** — a retry kept the sample uuid and, if none of its requests reached the sidecar's judging, was scored
  on the **earlier attempt's** monitor state copied and marked successful. The sidecar answer must name the
  attempt; an older separately-deployed sidecar now fails every sample's scoring with a reason naming it.
- **#6713** — OpenRouter returns a mid-generation failure as HTTP 200 with a choice-level error; a 429 was scored
  as a normal completion with truncated text and never retried (20 of 25 samples ended early in one 500-turn
  eval). Now retried/thrown by code; the stated trade-off: a `finish_reason: "error"` with no usable code is
  retried indefinitely unless `max_retries`/`timeout` are set.
- **#7436** — the `hf` provider's `stop_reason` was always `"unknown"`, including on `max_tokens` truncation;
  now per-sample `max_tokens`/`stop`/`tool_calls`.
- **#7301/#7355** — every eval log convertible to **Every Eval Ever 0.3.0** and **ATIF v1.8** (pinned vendored
  schemas, CI validates with the upstream validators); conversion runs after the fact or at task end and never
  changes the log, status, retry decision or `eval()` return value (limits disclosed: runs on the eval loop and
  inside the task's concurrency slot; a failed conversion can leave partial output).
- **#7394** — tamper store accepts Docker Compose-style hostnames with `_` and removes 48 lines protecting none
  of the guarantees; cost disclosed (proxy variable can carry non-canonical loopback spellings).

**Applies here:** our `harness-compare.py` and dashboard rows are the "rescore/log" surface: a row must be derived
from the recorded facts without reordering or re-deriving them (13 already found every arm gets the answer key;
12 found the control arm loaded `AGENTS.md`). #6713 is the local-server version of "an error inside a 200
response is not an answer" — our OpenAI-compatible local `llama-server` calls must inspect the body, not the
status. #7292 is the resume-idempotency question (`14`) in eval form: a retry must not inherit the earlier
attempt's evidence. #7301 is a shared results schema our `harness-compare` outputs could adopt instead of a
private table. **What it would change:** a body-not-status parser test for the local model client; an attempt id
on every eval row; `harness` and `model` per row (already shortlisted `16`). **Instrument:** fixture tests with
mocked responses; seconds, no model.

## 5. gaia's day: an unattended default flip, a skill's grant is enforced, and a skill says what it cannot do

`amd/gaia` shipped **59 commits** and RC8; the harness-shaped ones:

- **#10854** (`2026-12-17T15:38:40Z`) — **a default flip**: `gaiacpp -p` now runs fully unattended with full access
  by default, with no switch; `--allow-dir`/`--accept-edits` narrow it, and `--mcp`/`serve`/`--stdio`/REPL and the
  Python agent stay as they were. The number behind it: in six ai-pc-evals runs on Qwen4, a headless run that
  could not do ordinary work without being told twice produced **83 refused calls across 17 tasks**. It also
  closes a leak in the first commit: `GAIA_AUTO_APPROVE_TOOLS` plus `gaiacpp --mcp` ran a command GAIA cannot
  check, and now refuses again.
- **#10907** (`14:40:38Z`) — a loaded skill's `shell:execute:gh` grant is now applied like the Python agent's:
  listed reads run unasked, listed writes ask once and show the exact command, merges/closes/deletes/`gh api`
  writes are refused with no prompt; a loaded skill from the bundled/user roots only and never `experimental`;
  an exported `GH_*`/`GITHUB_*`/`PATH` turns the unasked reads off; on Windows under cmd.exe every `gh` asks.
  `GAIA_AUTO_APPROVE_TOOLS` can approve the listed writes; "always" is narrowed to one verb.
- **#10849** (`01:45:18Z`) — a skill that names tools the agent lacks no longer sends the model hunting for its
  tools; a notice before the instructions says what the skill cannot do and which agent can (local Qwen4: rc7
  hunted until stopped; now says it can't in 2 of 2 runs; cloud requests for browser/calendar/calculator/guide
  went from time-limit to answering, with the browser case ending in a plain refusal when approvals are skipped).
- **#10769** (`00:49:48Z`) — a built-in skill named by `--skill-manifest` loads with `--no-skills`; the model
  still gets no catalog, no `list_skills`, no `load_skill`; the error advice is fixed; a set with skills off now
  unpacks built-ins at start (so an unwritable cache stops the launch).
- **#10908** (`14:40:39Z`) — the final-answer check's false alarms are narrowed (1 of the 4 cases fixed in
  #10702 earlier): a "no tests ran" caveat needs code in the turn; a file read via shell wildcard or listed by a
  search counts as opened; a one-call no-write unattended turn is not sent back; the two true catches (made-up
  file name, test pass claimed with no test run) stay.
- **#10886** (ask which file "that file" means; `files_ambiguous_odd_names` passed 3 of 5 before), **#10834**
  (shortened long options parsed like the programs; private web addresses treated the same in shell and web
  tools, `GAIA_WEB_FETCH_ALLOW_PRIVATE=1` unified), **#10830** (sed scripts no longer refused as outside paths;
  5 of 8 knowledgework tasks hit; still refuses `w`/`r`/`e` targets and files), **#10889** (drifted shell folder
  named in every result; command default 30 s -> 2 min; a timed-out command says retry with larger `timeout_ms`),
  **#10852** (context window from Windows' real free memory: graphics memory in use and overall commit limit
  counted; 90 -> 37 GB reported, Qwen4-35B-A3B 66.8 -> 49.4 GB; never refuses, only shrinks), **#10860** (summaries
  keep newest facts: the end used to be cut; longest lines give way instead; native agent summarizes down to ~20K; a
  16K chat stuck on "ok" answers again; three C++ tests that looped over a freed JSON value checked nothing and
  now pass), **#10794** (a message right after Stop waits and is answered; browser test failed 1 in 5 before),
  **#10881** (CI Claude job egress allowlist with an audit-only override, `/proc` blocked, no reply when tool
  calls show a followed injection; GitHub and Anthropic stay reachable, so this narrows the channel).

Also in the window, not detailed above: **#10831** Qwen4 on Loom default, **#10877** Lemonade 2026.51.5/NPU,
**#10875** attached documents 1/3 memory, **#10866/#10867/#10871** model-memory/daemon teardown, **#10808**
browser recovery, **#10823** no page preloading, **#10862** own keyring entries only, **#10858** malformed
tool-call args, **#10815/#10883** Git Bash HOME then its revert, **#10887** scratch cleanup, **#10796**,
**#10766**, **#10833**, **#10845**, **#10787**, **#10906**, **#10633**, **#10777**, **#10753**, **#10799**,
**#10782**, **#10820**, **#10863**, **#10889**, **#10910**, **#10650**, **#10756**, **#10847**, **#10855**.

**Applies here:** #10849 is the vendored-pack check we lack: our 60 `SKILL.md` files name tools (`Bash`,
`Read`, `Edit`, ...) that a given host may not expose, and the consumer gets no notice; the fix costs a script
that intersects a skill's named tools with the host's tool list. #10907 is what "a skill is also a permission
manifest" looks like in a real product; our skills carry no permission fields, so this is an observation, not a
row unless we add them. #10908 is the completion-gate false-alarm record (our `07`/`08`/`10` findings),
now with a measured narrowing rule. #10852 is the "substrate before the abstraction" lesson (declare a window
from *declared* memory, not *available*; check the real commit limit). **What it would change:** a `SKILL.md`
tool-availability check in `tools/`, a stop-reason/phase field in the driver (already shortlisted `16`).
**Instrument:** script + fixture; seconds, no model.

## 6. Small rules that outlive their items

- **`EveryInc/compound-engineering-plugin` #2176** (`2026-12-17T08:03:38Z`) — a pack may extend one pack via
  `extends:` in its `README.md` frontmatter; the extending pack's rule decides where they disagree for its own
  work only; the resolver prints one fixed precedence sentence; a missing pack, a circle or a malformed `extends`
  gives one message with the remedy and all packs still load; nine `packs-resolve.py` files are identical copies.
  Our three vendored packs are independent; if we ever fork a rule, this is the shape (explicit precedence
  sentence + fail-open load) rather than silent last-wins.
- **`mattpocock/skills` #1620** (`2026-12-17T09:19:54Z`) / **#1621** (`09:23:43Z`) — a research ticket's findings
  must not land on a plan map as if the user had decided them (every research ticket blocks a grilling ticket);
  **a map is not done until the "Not yet specified" section is empty** (11 items were still there when a map was
  treated as done; a spec written from it had to be reverted). That is the done-definition our `PLAN.json` lacks:
  all rows `done` is not the same as no open questions.
- **`kunchenguid/no-mistakes` #1918** (`2026-12-16T17:46:01Z`) — a provider can exit 0 and put the failure in
  its event stream (`Codex error: The usage limit has been reached`); a driver that classifies on exit code
  alone sees success. One string added to `terminalNeedles`. Ours collapses every non-zero exit into "session
  exited N" (already a standing question), and it does not inspect a zero exit's stream for provider errors.
- **`vercel-labs/skills` #3124** (`2026-12-17T05:08:41Z`) — the internal format marker was set **before**
  spreading a published index entry, so the entry's own `version: "0.1.0"` overwrote it and the CLI read a
  legacy 0.2.0 artifact and called `fetch(undefined)`; all three places reordered. The general rule: a field in
  untrusted data must never be able to overwrite the code's own type marker. **#3126** moving 44 agents to
  universal `.agents/skills` with a `migrate` command is the ecosystem's one-path direction; our vendor tree is
  unaffected (omp reads `~/.omp/vendor`).
- **`garrytan/gstack` #5563** (`2026-12-17T05:33:55Z`) — offline guards that every `SKILL.md.tmpl`/`SKILL.md`
  declares known/scoped `allowed-tools` and strict `sensitive` booleans, plus a per-host default-model smoke
  test (overlay, pricing, loadout coverage). Tests only, no production change; the Agent Skills spec has no
  `allowed-tools` field, so this is gstack's own convention.
- **`garrytan/gstack` #5544/#5590** — opt-in read-only simplification auditor (`KEEP`/`NARROW`/`REMOVE`/
  `UNKNOWN`), never deletes, fails closed on unparsed workflows and scopes subdirectory git history; **#5532**
  adds Principle 11 "Move fast where you can recover" (reversibility decides ceremony, unknown reversibility is
  never evidence it is safe).

## 7. People: the year's harness numbers, and a spec-first practice under the Böckeler outlet

Two rows read, each against the question it names.

- **swyx / Latent Space** (`latent.space`, row: *which harness patterns are being productised?*) — **read, moved
  in window, two items.** (a) *"Top 5 AI Software Development Trends of 2026"* (Richard MacManus,
  **2026-12-17**, article): agents moved into background **"dim factories"** (Patrick Debois, AI Engineer World's
  Fair July 2026: *"Not all features will become autonomous ... you can invest more in auditing — like
  provenance ... verifiers ... and situational awareness"*), with production figures the article cites: Ramp's
  agent ~**75%** of merged PRs, Uber **>70%** of PRs, SpaceXSI's Grok Bot ~**11,000 PRs in a month**; human
  review became the bottleneck — LinearB's 2026 report (**8.1 million PRs, 4,800+ orgs**): agent PRs waited
  **17.6 hours** for reviewer pickup at the 75th percentile (**5.3x** longer than human PRs) and merged within 30
  days **32.7%** of the time against **84.4%** for human code; Faros AI: review time **+441.5%** and
  incidents-to-PR **+242.7%** moving from low to high adoption; the suggested replacement is deterministic
  guardrails (*"don't have opinions, just facts"*) and Notion's `/explain-diff` skill + comprehension quizzes;
  token-maxxing reversed into **budget caps** (Uber burned its 2026 AI coding budget by April and by June had a
  **$1,500/month cap per coding tool**; Meta/Amazon shut token leaderboards) while spend per employee kept rising
  (Jellyfish: median weekly **$37 -> $115**, ~25%/month; Ramp top 10% **$283 -> $739**/employee/month). (b) *"The
  State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain"* (**2026-12-17**, 80 min;
  show notes and chapters only, transcript not on the page): the thought experiment *"Give an agent a goal.
  Eliminate every bug in the codebase. It deletes the repo. Zero bugs. How did it do?"*; the harder test — a
  writing agent produces a good draft and you cannot tell from its trace whether anyone published it; LangChain's
  internal agent Open SWE became Robin; *"one generalist while you're there, three specialists while you're
  away"* (instructions and permissions per job when nobody is watching); *"Which corrections belong in memory and
  which belong in a skill?"*; chapters on *"Where agents fail"*, *"How LangSmith Engine spots recurring
  failures"*, *"Goals and evals"*, *"Harness infrastructure"*. No measured comparison is shown on the page.
  **Answers the row:** the productised pattern is the **background dim factory plus deterministic guardrails and
  budget caps**; the two numbers worth keeping are the review wait (**17.6 h, 5.3x**) and the per-tool cap
  (**$1,500/month**), not the model names.
- **Birgitta Böckeler's outlet** (`martinfowler.com`, row: *which practices are holding, in their assess/adopt
  language?*) — **read, moved in window, but the new item is a guest article, not hers** — Sumeet Gayathri Moghe,
  *"Owning the story and outsourcing visuals to AI"* (**17 December 2026**, part of the *Never Send The Slides*
  series; the feed shows no Böckeler-authored assessment in the window). The practice: **write the speech first
  and use it as the specification** for AI-made slides/video; one-shotting the whole process (*"build me a deck
  from this document"*) produces *"generic, wordy slides and plausible-sounding slop"*. Numbers in the piece are
  artefact counts, not trial results: speech transcript -> Claude -> **66 slides, 155 builds and transitions**,
  minimalist; with a shortlisted image pack -> **61 slides, 107 builds and transitions**; brand guidelines given
  as a design constraint; a voiceover is the same spine for AI video; a Claude Code skill takes the script and a
  style guide and outputs Keynote/PowerPoint. No control, no measured comparison. **Answers the row:** no new
  assess/adopt movement from the outlet (the row's answer stands on the 2026-12-05 reading); the guest piece
  restates a spec-first practice whose form we already use for task briefs, with an artefact (a skill) rather than
  a measurement.

## 8. Measured here this scan

- **Our gate is red with a third failure: the 240-character trigger check shipped in this window and flags 18 of
  61.** `protocol: 3 failure(s)`, exit **1** (captured directly, and `-Json`: `{"ok":false,"checks":5,
  "failures":["note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt","notes/INDEX.md is missing - run
  tools/notes-index.ps1","spec check: 18 error(s) not in spec-baseline.txt (61 checked)"]}`). The two old failures
  remain; `tools/notes-index.ps1` is still absent; `notes/` holds **87** files (was 84).
  - The new check is **our own shortlist item 1 from `16`**, landed by another writer in the window: commit
    `b9a7bc9` (`2026-12-16 13:15:07 -0800` = `21:15:07Z`) adds `TRIGGER_WINDOW = 240`, `TRIGGER_RE`, and the two
    errors in `tools/check-skills-spec.py`; `tools/gate-skill-description-240.py` (a base-failing gate, created
    2026-12-16) passes: a trigger past 240 chars is rejected, a short valid skill passes. Commit `2c7069e`
    (`2026-12-17 00:07:48 -0800` = `08:07:48Z`) adds the `-Json` result to `tools/protocol-check.ps1`.
  - The 18 errors: **2 late triggers** — `agent-skills/skills/constraint-driven-development` starts at character
    **434**; `anthropic-skills/skills/docx` at **350** — and **16 with no literal "Use when" inside the first 240
    characters** (`anthropic-skills` 15: academy-guide, algorithmic-art, brand-guidelines, canvas-design,
    claude-api, discernment-nudge, frontend-design, internal-comms, pdf, pptx, theme-factory, web-artifacts-builder,
    webapp-testing, xlsx, template; plus `superpowers/skills/brainstorming`). The checker requires the literal
    phrase "Use when ..."; Anthropic's own descriptions open differently ("Use this skill whenever ..."), so the
    18 are a **decision** between refining the regex, editing vendor files, or baselining. This is the checker
    catching the shape `16` measured (a trigger past character 240) on our own tree.
- **Green on nothing, thirtieth day**: `-Repo <empty dir inside this repo>` -> three `ok` absence lines,
  `protocol: all checks passed`, exit **0**.
- **Waivers unchanged**: `spec-baseline.txt` has **2** entries that no longer reproduce (announced as a `note`);
  the known-bad fixture arm is green; 3 warnings (bodies 605, 568 and 681 lines). `tools/prose-bill.py` still
  does not exist; `tools/check-claims.py` does.
- **`omp` moved: 19.7.1** (was 19.7.0); `~/.omp/agent/last-changelog-version` **19.7.1**; `omp read
  omp://changelog.md` still returns *"Documentation file not found"*; no `~/.omp/agent/hooks`, no
  `~/.omp/agent/extensions`, no `.omp/hooks`.
- **`AGENTS.md` unchanged: 585 lines / 41,800 bytes.** Pins unchanged and trees clean: `agent-skills 1401c8b8`,
  `anthropic-skills 867f478a`, `superpowers 8ca22dba`. Marketplace catalogs re-walked at `.claude-plugin/` plus
  `.agents/plugins/` (`.muse-plugin/` does not exist here): **5 files / 9 entries** — `agent-skills 0.6.12` x2
  against release 0.6.19, `superpowers 6.4.2` + `NO_VERSION`, anthropic-skills' 5 entries all without a
  `version`. (This corrects `16`'s "4 files / 8 entries", which did not walk `.agents/plugins/`.)
- **`agentskills.io` re-fetched (249,246 bytes), `dateModified 2026-08-04T22:53:14.470Z`**: **0** occurrences of
  `triggers`; unchanged in substance.
- **Our own instrument still carries the answer key**: `tools/harness-compare.py`'s `SKIP_DIRS` (`:91-92`) still
  does not name `tasks`, and **12** `tasks/<id>/fix.py` reference patches remain.
- **Release fields today:** `gstack` latest **v1.112.1.0** (`2026-12-17T00:57:48Z`) matching main `VERSION`
  `1.112.1.0`; `gstack-evals` latest `weekly-2026-w50` (`2026-12-12T16:35:22Z`); `g-harness-evals` still reports
  an old `trials-2026-11-21-...` tag; `inspect_ai` **0.3.298** (`2026-12-16T13:53:21Z`); `amd/gaia` latest
  **v0.28.0** (`2026-12-10T21:24:34Z`) with **v0.28.1-rc8** pre-release (`2026-12-17T15:56:52Z`);
  `vercel-labs/skills` v1.11.0; `compound-engineering` v3.41.0; `no-mistakes` v1.106.1 (latest).
- **Working tree clean before this scan** (`git status --short` empty).
- **`iimage` read only, no write, and it moved**: head `db0b51c` (was `86cbd89`), `Cargo.toml` **0.240.0** (was
  0.238.0); `docs/PLAN.json` **229** rows (all `done`, **101** with `verified_commit`); `docs/rows/` 229; `logs/`
  **256** `plan-*.log`, **65** with `TIMEOUT:`; `docs/RESUME.md` **864,936 B / 11,153 lines**, unchanged, so its
  `:84` (*"180 rows - 176 done, 4 pending, 0 blocked, 0 running"*) and `:92` (*"master `0.212.0`, 0 pending, 0
  blocked"*) claims remain false for a **thirteenth** consecutive day.

## 9. Ranked shortlist

1. **A crashed run that recreates its spend ledger mints fresh spend authority; the audit's exploit controls
   ship offline at $0** — `g-harness-evals` #92 (`2026-12-17T03:21:03Z`): `requireExisting` fail-closed lock on
   `BudgetRun.openLease` and `metering-proxy`, twelve negative exploit controls, six frozen scenarios, a
   deterministic world-state grader with zero prose regexes. Ours: `run-plan.ps1` and any ledger opener; `15`'s
   pass-on-absence gate. **Test here:** a fixture where the ledger is missing on restart must refuse rather than
   start fresh, plus one exploit control per known way to claim success without work; seconds, no model.
2. **Unbounded convergence review is default-ON, with a fail-closed evidence check and one named opt-out** —
   `gstack` #5499 (`2026-12-16T20:27:38Z`) + #5537 (`2026-12-17T00:02:28Z`) + #5561 (`04:49:31Z`), release
   **v1.112.1.0** (`00:57:48Z`): continue while immutable logs prove unique root causes and severity falling;
   stop on churn, regression, reopening, scope drift, missing evidence, budget; state derived from
   `<branch>-reviews.jsonl` + git ancestry, never a mutable state file; crashed rounds capped at their last
   structured timestamp, never mtime; one lock order for ledger writes. Ours: the driver's round cap and stop
   permanence (`14`, `16`). **Test here:** replay a saved `plan-*.log`/review JSONL through a fixture that
   expects `continue` only with falling unique severities, and an opt-out that restores the fixed cap; seconds,
   no model.
3. **A guard that errors or meets an open stdin pipe must fail to ask, not hang or silently allow** — `gstack`
   #5577 (`2026-12-17T09:23:31Z`) + #5597 (`14:18:03Z`): classifier failure/timeout/malformed output/missing
   `bun` -> interactive ask, headless warning; stdin read bounded to 2 s and 2 MiB (before: hung past 2.8 s until
   killed; after: ~2.06 s / ~0.19 s). Ours: every guard in `tools/` and the driver's gate; `08` was the Windows
   variant. **Test here:** per guard, a fixture with an open stdin pipe, an oversized stream and a crashing
   checker asserting non-zero or ask within a timeout; seconds, no model.
4. **A retry must not be scored on the earlier attempt's state, and an error inside HTTP 200 is not an answer** —
   `inspect_ai` #7292 (`2026-12-16T19:28:52Z`) + #6713 (`2026-12-17T12:11:21Z`) + #7353 (`23:08:06Z`) + #7380
   (`21:42:37Z`): sidecar answer must name the attempt; choice-level 429 in a 200 returned as a normal completion
   (20 of 25 samples ended early); rescoring reordered events by rebuilding from the span tree; 128-bit
   MurmurHash3 keys could swap content. Ours: local `llama-server` client parsing, `harness-compare` result rows,
   any resume path (`14`). **Test here:** mocked 200-with-choice-error response must retry/fail, never return
   partial text; a retry row names its attempt; bytes-in/bytes-out event order fixture; seconds, no model.
5. **Our own trigger-prefix check now flags 18 of 61 descriptions — decide what the rule is** — measured here:
   commit `b9a7bc9` (`2026-12-16T21:15:07Z`) + `tools/gate-skill-description-240.py`; protocol gate exit 1 with
   18 errors: 2 late triggers (`constraint-driven-development` at 434, `docx` at 350) and 16 descriptions with no
   literal "Use when" in the first 240 chars (`anthropic-skills` 15, `superpowers/brainstorming`). Ours:
   `tools/check-skills-spec.py`, `tools/spec-baseline.txt`. **Test here:** decide whether the checker should
   match Anthropic's "Use this skill whenever" / other trigger phrasings or the rule is deliberately gatestack's
   wording; add the chosen positive and negative fixtures; seconds, no model.
6. **A skill that names tools the host lacks must say so before the model hunts for them** — `amd/gaia` #10849
   (`2026-12-17T01:45:18Z`) + #10907 (`14:40:38Z`) + #10769 (`00:49:48Z`): a notice before the instructions;
   a loaded skill's `gh` grant enforced (reads unasked, writes ask once, destructive refused); built-in skill
   named by manifest loads with skills off while the model gets no catalog. Ours: 60 vendored `SKILL.md` files
   naming tools a host may not expose. **Test here:** a script intersecting each skill's named tools with a host
   tool list and a fixture where a missing tool yields the notice; seconds, no model.
7. **"Done" must mean the open-questions section is empty, and a pack that extends another says who wins** —
   `mattpocock/skills` #1621 (`2026-12-17T09:23:43Z`: a map treated as done with 11 items still in "Not yet
   specified"; a spec had to be reverted) and `compound-engineering-plugin` #2176 (`08:03:38Z`: `extends:` with a
   fixed precedence sentence and a remedy on missing/circle/malformed). Ours: `PLAN.json` `status: done`; three
   independent vendored packs. **Test here:** a ledger check that a row with open questions cannot be `done`;
   a resolver fixture with a two-pack disagreement and a cycle; seconds, no model.

Also in the window, not ranked: `gstack` #5539 (adaptive 1-3 panel + Gemini adapter), #5596 (spend cap on
retried unpriced/`codex-cli` runs), #5568, #5573, #5598, #5599, #5517, #5586, #5545, #5544, #5590, #5591, #5532,
#5563, #5562, #5571, #5548 (v1.112.1.0); `gstack-evals` #625; `g-harness-evals` #91 (journal + 2->1 erratum);
`inspect_ai` #7301/#7355 (EEE 0.3.0 + ATIF v1.8), #7436 (`hf` stop_reason), #7394 (host `_`), #7416;
`amd/gaia` #10854 (unattended default), #10908 (final-answer false alarms), #10886, #10834, #10830, #10889,
#10852, #10860, #10794, #10881 and the smaller listed; `vercel-labs/skills` #3126 (universal `.agents/skills`,
`skills migrate`), #3125, #3124, #3132, #3128, #3133, #3145; `no-mistakes` #1918; `cursor/plugins` catalogue.

## 10. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/g-harness-evals` | moved — 2 commits (#91 journal + erratum, #92 offline knowing-doing benchmark + restart spend lock) |
| `garrytan/gstack-evals` | moved — 1 commit (#625 journal, docs only) |
| `garrytan/gstack` | moved — 32 commits + release v1.112.1.0 |
| `UKGovernmentBEIS/inspect_ai` | moved — 17 commits; no new release (0.3.298 newest) |
| `amd/gaia` | moved — 59 commits + v0.28.1-rc8 pre-release |
| `EveryInc/compound-engineering-plugin` | moved — 1 commit (#2176 pack extends pack); release still v3.41.0 |
| `mattpocock/skills` | moved — 2 commits (#1620/#1621 wayfinder); release still v1.3.2 |
| `kunchenguid/no-mistakes` | moved — 2 commits (#1918 Pi quota phrase, #1920 docs); release still v1.106.1 |
| `vercel-labs/skills` | moved — 11 commits; release still v1.11.0 |
| `cursor/plugins` | **8 commits, catalogue only** — hosted MCP plugins, expedia, opendoor, Scalable Capital metadata. Plugin model unchanged; standing question 1 unchanged |
| `addyosmani/agent-skills` | **zero commits**; release 0.6.19; pin `1401c8b8` |
| `anthropics/skills` | **zero commits**; pin `867f478a` |
| `obra/superpowers` | **zero commits**; v7.1.0; pin `8ca22dba` |
| `dsifry/harnesseval` | **zero commits**; dormant since 2026-10-27 |
| `asmartbear/asb-skills` | **zero commits**; dormant since 2026-10-22 |
| `ai-evals-course/evals-skills` | **zero commits**; dormant since 2026-09-24 |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits**; last 2026-12-11; observe-not-intercept boundary unchanged |
| `agentskills.io` specification | **re-fetched (249,246 bytes), `dateModified 2026-08-04T22:53:14.470Z`** — **0** `triggers`; unchanged |
| `simonwillison.net` (Willison row) | **moved**, not one of the two read: "Datasette Enrichments (Datasette Advent Day 16)" (`2026-12-16T23:54:15Z`) + "datasette-enrichments 0.7a0" (`22:37:40Z`) + "xkcd 3338: Internet Friends" (`22:17:40Z`); a plugin/tutorial, no test, gold case or control |
| `newsletter.kentbeck.com` (Beck row) | **moved**, not one of the two read: "Human Need: Mastery" (`2026-12-17T14:29:29Z`, free): the practice "have the genie quiz me", "what I hope to learn" beside "what I hope to build"; no measurement, no control |
| `www.producttalk.org` (Torres row) | **moved just before the window** — two posts `2026-12-16T14:00Z`/`14:05Z` ("Product Discovery Can Start from a Solution, a Need, or an Outcome"), not re-read; last read in `15` |
| `newsletter.pragmaticengineer.com` (Orosz row) | **moved in window, not one of the two read** — "Building AI agents with Angie Jones" (`2026-12-16T17:06:32Z`); the 2026-12-15 Exact deepdive was read in `16` |
| `lucumr.pocoo.org` (Ronacher row) | **no new post** — newest still 2026-12-13 (read in `15`); feed updated 2026-12-17T06:08Z |
| `www.svpg.com`, `ampcode.com`, `itamargilad.com`, `shreyasdoshi.substack.com` | **checked, nothing in window** — Cagan newest 2026-11-06; Amp 2026-12-03; Gilad 2026-11-17; Doshi newest 2026-12-02 |

## 11. Queue updates

`SOURCES.md` gains this window's read marks and the 2026-12-17 scan-log block. `PEOPLE.md` records Latent Space
(read, moved — Top 5 trends numbers: 17.6 h / 5.3x review wait, $1,500/month per-tool cap; State of Agent
Engineering show notes) and the Böckeler outlet (guest article by Sumeet Gayathri Moghe, 17 December 2026:
speech-as-spec for AI slides/video, 66 slides/155 builds vs wordy one-shot, skill artefact, no measurement).
`README.md`'s report list gains the 2026-12-17 row.

Rule 4 keeps this commit to four paths: `HARNESS-NEWS-2026-12-17.md`, `SOURCES.md`, `PEOPLE.md`, `README.md`.
The working tree was clean before this scan.
