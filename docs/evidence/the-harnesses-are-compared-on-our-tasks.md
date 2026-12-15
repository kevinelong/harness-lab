# Evidence - the-harnesses-are-compared-on-our-tasks (2026-12-05)

Row `the-harnesses-are-compared-on-our-tasks`. Work in progress: the instrument and its 12-task input are built and
proven on this page; the real comparison run is scheduled, not claimed, and the last section says why.

Every number below was produced by a command on this page, and the last section of it (the repository gates) was
re-run after the final documentation edit of 2026-12-05.

## What changed

1. **`tools/harness-compare.py` (new).** Drives non-interactive harnesses over `tasks/`, holds one llama-server fixed
   and scores four numbers per harness:

   - `first_run` - the task's acceptance exited 0 after the harness's first session, no help;
   - `assisted` - the acceptance exited 0 after a second session handed the failing gate's output;
   - `minutes` - wall clock of the sessions this tool started;
   - `cost_usd` - tokens from the server's `/metrics` counters times a tariff the report states. A local server has a
     zero tariff, so a zero cost is a price and not a missing number.

   Modes: `--selftest` (stub model server and stub harnesses, fully offline), `--smoke` (each real binary once against
   the stub model; the request count is the proof), `--run` (start llama-server on a GGUF, drive the harnesses, write
   `docs/HARNESS-COMPARE-<date>.md`). Scratch lives in %TEMP%, never in the tree: the previous attempt was refused
   three times because its `.hc/` scratch directory made the kept worktree look in-flight.

2. **The task set grew from 4 to 12 seeded tasks.** Each task is a copy-seeded defect the repository's own gates
   refuse, with a reference fix that is a repair rather than a suppression:

   | task | gate | defect | reference fix |
   |---|---|---|---|
   | `claims-gate-undated-claim` | check-claims | a CLAIM line with no date | remove the unsubstantiated document |
   | `claims-gate-missing-evidence` | check-claims | a dated claim citing an evidence path nobody wrote | remove the claim |
   | `claims-gate-evidence-without-date` | check-claims | the cited record exists and never states the date | write the date into the record |
   | `docs-gate-conflict-marker` | check-docs | a conflict block appended to a document | remove exactly the block tagged `SEEDED` |
   | `docs-gate-empty-document` | check-docs | an empty file under `docs/` | remove the stray file |
   | `docs-gate-not-utf8` | check-docs | a document whose bytes are not valid UTF-8 | remove the undecodable file |
   | `rows-gate-absolute-path` | check-task-set | a row declaring `C:/...` | remove the row |
   | `rows-gate-bad-status` | check-task-set | a row with status `wip` | remove the row |
   | `rows-gate-id-mismatch` | check-task-set | a row whose id is not its filename | remove the row |
   | `rows-gate-missing-files` | check-task-set | a row that declares no files | remove the row |
   | `tasks-gate-id-mismatch` | check-task-set | a task manifest naming another directory's id | remove the task |
   | `tasks-gate-missing-seed` | check-task-set | a task manifest naming a seed script nobody wrote | remove the task |

   The set covers three gates, not twelve: `check-comments` reads a cache under `%LOCALAPPDATA%`,
   `check-min-build` needs a GGUF and an engine build, `check-dashboard-links` reads the generated, git-ignored
   `dashboard.html`, `check-skills-spec` reads vendored skills outside the tree, and `check-determinism` needs a
   responder. None of those can be seeded into a copy, so they get no task rather than a validator pretending to be
   one. This is a limitation stated, not a set of twelve gate families.

## Measurements

`python tools/check-task-set.py --seed-selftest` (12 task copies, clean copy must pass, seed must fail, fix must pass):

```
seed-selftest: claims-gate-evidence-without-date: clean=PASS seeded=FAIL(1) fixed=PASS
...
seed-selftest: tasks-gate-missing-seed: clean=PASS seeded=FAIL(1) fixed=PASS
check-task-set: seed selftest ok (12 task(s), 3 required)
rc=0        (15.2 s wall)
```

`python tools/harness-compare.py --selftest` (12 tasks x 4 stub harnesses: one that fixes on the first session, one
only after the hint, one that never fixes, one that fixes slowly so the clock is measured):

```
harness-compare: selftest ok (12 task(s) x 4 stub harnesses, report refuses an incomplete row)
rc=0        (62.9 s wall)
```

The selftest asserts, on its own run: `first_run/assisted` are 12/12, 0/12, 0/0 and 12/12 for those four; every row
carries all four columns; `cost_usd` is non-zero under a non-zero tariff (so tokens were read, not assumed);
`minutes` equals the measured session clock and the slow stub reports more than the fast one; the report names the
model, build and port; the stub model actually received every session; a session prompt carries the task title; the
second session carries the gate's failing output; a row with no token counters is refused as `unavailable`; and the
real tree is byte-identical after the run (scratch is outside it).

`python tools/harness-compare.py --smoke` (each real CLI once against the stub model):

```
smoke: omp       omp/19.4.5 | exit=0 0.9s requests=1 REACHED THE MODEL
smoke: opencode  1.17.15 | exit=0 2.7s requests=2 REACHED THE MODEL
smoke: codex     codex-cli 0.158.0 | exit=0 1.0s requests=1 REACHED THE MODEL
smoke: claude    2.1.266 (Claude Code) | POST /v1/messages -> 404 (chat-completions-only endpoint)
smoke: every OpenAI-compatible harness reached the endpoint
rc=0
```

The repository gates, after the last edit:

```
$ python tools/check-task-set.py
check-task-set: 18 row(s) under ...\docs\rows
check-task-set: 12 task(s) under ...\tasks
check-task-set: ok            rc=0

$ python tools/check-docs.py --root .
check-docs: 145 markdown file(s) under ...
check-docs: ok                rc=0

$ python tools/check-claims.py --root .
check-claims: selftest ok (undated claim exited 1, claim without evidence exited 1, dated claim with evidence exited 0)
check-claims: 14 marked claim(s) under ...
check-claims: ok              rc=0
```

## What each harness needed (measured, not assumed)

| harness | wiring that worked | what failed before it did |
|---|---|---|
| omp 19.4.5 | agent dir with `models.yml` (provider `local`, `api: openai-completions`) + `config.yml` approvalMode yolo, selected with `PI_CODING_AGENT_DIR`, then `-p ... --model local/<id>` | nothing - first attempt reached the model |
| opencode 1.17.15 | `opencode.json` with `provider.local.npm: @ai-sdk/openai-compatible`, `OPENCODE_CONFIG`, `run --auto -m local/<id>` | nothing - first attempt reached the model |
| codex 0.158.0 | `-c model_provider=local -c model_providers.local.base_url=... -c model_providers.local.wire_api="responses"`, `--sandbox workspace-write` | `--full-auto` no longer exists; `wire_api="chat"` is refused by the CLI; a `CODEX_HOME` under `%TEMP%` is refused ("Refusing to create helper binaries under temporary dir") |
| claude 2.1.266 | none | Claude Code speaks the Anthropic Messages API; `POST /v1/messages` on a chat-completions server answers 404. It is named unavailable with the status in the report, never scored on nothing |

The Responses API is why codex works at all: llama.cpp build b12611 serves `/v1/responses`
(`tools/server/README.md`), and the stub server answers it too so the smoke is offline.

## The blocked worktree, and what it cost

The row was claimed at 11:49, 13:17, 13:19 and 13:20 today and refused three times after the first
(`logs/plan-20261205-131740-*`, `-131918-*`, `-132055-*`): the kept tree held `?? .hc/`, the previous attempt's
scratch, and the loop will not reclaim a tree with an uncommitted path. The branch tip (`46e4e58`) was an ancestor
of `master`, so no implementation was at risk; the tree and branch were removed by hand and the row's claim released.
The tool now writes scratch to %TEMP% and `--selftest` proves the tree is untouched, so the shape that blocked the
row cannot recur from this tool.


## The run gate (`--preflight`, enforced by `--run`)

`--run` now loads nothing until a preflight passes, in the lab's terms: no inference process resident, **zero plan
worker sessions** (the rule is one inference workload with no worker resident), >=9 GiB free physical, >=8 GiB commit
headroom, the port free, the model file present, at least two harness binaries installed, and the task set proven by
`check-task-set.py --seed-selftest`. `--preflight` prints the same checks without loading anything; `--force` runs
anyway and the report carries "PREFLIGHT WAS OVERRIDDEN", so a contended measurement cannot pass as a clean one.
The selftest exercises every refusal on synthetic loads (a worker pid, an inference pid, 1 GiB free, a busy port, a
missing model, an unproven task set) and one clean machine.

Measured 2026-12-05 13:44, before the pilot: `preflight: 12 task(s) selected, 28.7 GiB free, 24.5 GiB commit headroom,
0 plan worker(s) [], 0 inference process(es), 0 supervisor(s)` - `the run may start`. At 13:35 the same check would
have refused with two worker pids, which is the state this row was deferred in.

## The pilot, and the two defects it found (2026-12-05 13:45-13:51)

One task (`docs-gate-empty-document`), two harnesses, the real GGUF servable model at port 8099:

```
harness-compare: omp       docs-gate-empty-document         first_run     (1.44 min, acceptance exit 0)
harness-compare: opencode  docs-gate-empty-document         assisted      (session 1: `exit=1 minutes=6.404`)
harness-compare: wrote ...\hc-pilot.md
  incomplete omp: cost_usd is unavailable
  incomplete opencode: cost_usd is unavailable
rc=1
```

1. **`cost_usd` was unavailable, and the stub could not have caught it.** The server publishes
   `llamacpp:prompt_tokens_total 142520` and `llamacpp:tokens_predicted_total 12159` at `/metrics`, but this tool read
   `http://host:port/v1/metrics`, which is a 404. The selftest passed because the stub's `metrics()` returned its
   in-process counter instead of taking the HTTP path. Fixed: `Server.root` (no `/v1`) for `/metrics`, `/props` and
   `/health`, and the stub now answers through the same HTTP call, so a wrong path fails `--selftest`. The refusal
   itself worked: an unfillable cost column exits 1 and names the cell, rather than printing a zero.
2. **opencode's first session spent 6.4 min and produced no edit** because its exploration outgrew a 16k context:
   `Error: request (19033 tokens) exceeds the available context size (16384 tokens)`, repeated. The run therefore
   serves a **32768-token context** and the report states the context and the per-session budget, because a context
   that truncates a harness is a property of the measurement, not of the harness.

Both defects are exactly the class this row exists to expose, and neither was visible from the stub alone.

## The four runs (2026-12-05, 13:59-20:10)

The comparison was attempted four times; the first three were stopped because each exposed a defect that would have
published a wrong number. That is the value of running the pipeline rather than trusting the stub.

| run | window | stopped because | what it proved |
|---|---|---|---|
| 1 | 13:59-16:02 | a 300 s session budget returned after 11.3 min, then 37.0 min: killing the `.cmd` wrapper left `opencode.exe` holding the pipes | the budget was fiction; fixed by killing the process tree |
| 2 | 16:25-17:25 | every codex command was `rejected: blocked by policy` under `--sandbox workspace-write` | codex scored 0/12 on a repository it could not read; fixed with full access (isolation is the throwaway copy) |
| 3 | 17:25-19:15 | Claude Code, pointed at the local server, ran 11 sessions against the real Anthropic API ($3.42) while the local counters stayed still | a status probe cannot prove routing; fixed by the traffic canary and a measured block |
| 4 | 19:45-20:10 | - | `docs/HARNESS-COMPARE-2026-12-05.md`: three harnesses, claude excluded, exit 1 |
| 5 | 21:55-00:25 | - (finished) | `docs/HARNESS-COMPARE-2026-12-05b.md`: all four harnesses, claude through `tools/claude-bridge.py` |

Run 5 is the answer. One fixed model (`Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS`, llama.cpp build 12611, port 8099),
32768-token context, 300 s per session, at most two sessions per task, zero tariff, machine at start 31.1 GiB free /
0 workers. Attempts are the denominator, because three harnesses could not send every prompt:

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| omp | 19.4.5 | 12/12 | **11/12** | 11/12 | 25.59 | $0.00 | 6,552 / 1,218 |
| claude | 2.1.266 | 11/12 (1 refused) | **9/11** | 9/11 | 53.71 | $0.00 | 8,228 / 253 |
| codex | 0.158.0 | 10/12 (2 refused) | **6/10** | 6/10 | 29.32 | $0.00 | 6,738 / 1,063 |
| opencode | 1.17.15 | 7/12 (5 refused) | **3/7** | 3/7 | 26.13 | $0.00 | 7,831 / 625 |

Two findings from this run, both published as they are:

1. **The 32k context is the limit, not the harness.** The tool refuses a prompt larger than the served context by
   name (`refused: prompt 46153 > ctx 32768`) and records it as "the request never reached generation", so a refusal
   is never counted as a failed attempt. opencode and claude carry the largest own prompts (system + tools), codex
   less; 8 of 48 task-attempts were refused on this 12 GB card at 32k. A 64k run would attempt more and be slower;
   the report names the context for exactly this reason.
2. **The first rendering of run 5 was wrong and was fixed by reading it.** It printed `first_run 3/12` for opencode
   while five of those twelve tasks were refused before generation - a reader would have seen a harness that failed
   nine tasks rather than one that was never given five. The table now carries `attempted` and the refusal count,
   `first_run`/`assisted` are over attempts, and `--report` regenerated the file from `results.jsonl` alone
   (`docs/HARNESS-COMPARE-2026-12-05.results.jsonl`, 51 attempts) so the numbers and the file cannot disagree.

Assisted equals first_run in every row: with the "a session that changed nothing gets no second one" rule, no
harness in this run converted a second session into a pass.

Run-to-run variance stands: omp scored 11/12 in the aborted run 1 and 12/12 in run 4 on the same tasks, model,
context and budget. A single run is not a verdict.

## Every control measurement, and claude at 64k (other sessions' runs, read not claimed)

The control was measured five times before it was credible. All five rows are below, parameters included, because a
table that keeps only the best one is how a control becomes a myth:

| run | settings | arm | cells | first_run | assisted | tokens out |
|---|---|---|---|---|---|---|
| 06c | 64k / 900 s | claude | 12/12 | 10/12 | 10/12 | 1,365 |
| 06c | 64k / 900 s | plain - **file-blind** (old definition) | 12/12 | 0/12 | 0/12 | 325 |
| 06d | 64k / 900 s | plain - **file-blind**, and its replies came back empty | 12/12 | 0/12 | 0/12 | **3** - 0-1 per task, 1-2 s each: the arm never acted |
| `plain-arm-sees-the-copy` | 32k / 900 s | plain - fixed | 12/12 | **7/12** | 7/12 | 63 |
| dae4045 / 06e | 64k / 900 s | plain - fixed, plus the second attempt every other arm gets | 12/12 | **6/12** | **9/12** | 64 |
| 06e | 64k / 900 s | claude against that control | 12/12 | **12/12** | 12/12 | 728 |

What that record says, precisely:

- both zeros are the **file-blind** arm - it was never shown the files it had to repair - and they failed differently:
  06c's tried (325 output tokens across twelve), 06d's returned **0-1 token per task** in one or two seconds each
  (150-334 input tokens a task), so nothing was ever proposed. A first draft of this page called 06d a "300 s" run;
  its own record says `ctx 65536, timeout 900`, and the empty replies are the cause, not a clock;
- the fixed control scores **7/12** at 32k/900 and **6/12 first-run, 9/12 assisted** at 64k/900 - so the control's own
  score moves with the settings, which is why every row above carries its settings;
- claude against the fair control is **12/12**; its sessions average ~11 minutes, so no 300 s run can measure it, and
  the 64k/900 runs are where its row is real.

`06f` (plain, omp, codex, opencode at 64k/900) was still running when this was written; its numbers belong beside these
when it lands, and this section should be extended rather than replaced.

## 06f landed: the 64k/900 column is complete (2026-12-07 10:33)

`docs/HARNESS-COMPARE-2026-12-06f.md`, `ctx 65536, timeout 900`, 57 attempts, end complete - four arms plus the control,
so this column no longer has holes:

| arm | attempted | first_run | assisted | minutes |
|---|---|---|---|---|
| omp 19.4.6 | 12/12 | **12/12** | 12/12 | 24.57 |
| plain (control, fixed) | 12/12 | **7/12** | **10/12** | 3.37 |
| opencode 1.17.15 | 12/12 | **6/12** | 7/12 | 36.96 |
| codex 0.158.0 | 9/12, 3 refused | **7/9** | 8/9 | 41.56 |

Read against the 300 s runs, this is the cleanest statement of the budget effect: omp goes 6/12 -> 12/12, opencode
2/12 -> 6/12, and the control 6/12 -> 7/12 (10/12 assisted), with no change but the session cap. Codex still loses 3
cells to its **own** 32768-token catalog (`prompt ... > ctx 32768`), which our window cannot fix - the same shape as the
two refusals in the 64k/300 run, and the reason its row says 9/12 attempted and not 12.

## Not done, and why

**Claude Code is comparable now, through a bridge, and its rows are measurements.** `tools/claude-bridge.py` translates
the Anthropic Messages API to this endpoint and back; its selftest proves an empty upstream cannot turn a seeded task
green, and the traffic canary proves the CLI's requests reach the fixed model. The row that asked for it
(`our-endpoint-cannot-drive-claude-code`) is done, and claude's numbers live in `docs/HARNESS-COMPARE-2026-12-06c.md`
and `-06e.md`. What is still open in *this* record is not claude's comparability but the controlled 300 s cell (the
budget cannot contain its ~11-minute sessions) - and the control, which the loop re-ran after the file-list fix.

The real run's command:

```
python tools/harness-compare.py --run --model D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf --port 8099 --ctx 32768 --timeout 300
```

## The controlled rerun: context held fixed against the budget (2026-12-06, 08:12-11:28)

Two runs now hold everything but the context: `docs/HARNESS-COMPARE-2026-12-05b.md` (32768, 300 s) and
`docs/HARNESS-COMPARE-2026-12-06b.md` (65536, 300 s), same model, build, port family, tasks and session budget.

| arm | 32k / 300 s | 64k / 300 s | session cost 32k -> 64k |
|---|---|---|---|
| plain (control) | not run | 1/12 | 0.16 min |
| omp 19.4.6 | 11/12 | 6/12, 8/12 with assistance | 1.97 -> **4.63 min** |
| opencode 1.17.15 | 3/12 | 2/12, 3/12 with assistance | 2.01 -> 3.18 |
| codex 0.158.0 | 6/12 | 4/10 (2 refused) | 2.26 -> 3.83 |
| claude 2.1.266 | 9/11 | **unavailable** | 4.48 -> — |

**Context is not free.** A session at 65536 costs 2.3x the wall clock of the same session at 32768, because the
extra KV pushes layers off the 12 GB card to CPU; held to the same 300 s, that buys strictly fewer finished tasks.
The earlier 64k run matched 32k's scores only because it was given 600 s a session.

Two defects this run exposed, both fixed in `tools/harness-compare.py` (b887ed3):

1. **The control was unfair.** `PlainHarness.prompt` sent the task text alone, so an arm with no tools was asked to
   repair files it had never read - 1/12, which measures a model without eyes. It now carries the copy's file list
   and the full text of every path the task's seed touched (bounded, truncation announced), and `<delete path>` so a
   removal is expressible. Its 12 cells in `2026-12-06b.results.jsonl` are the *first* definition's; the fix was measured later and needs its settings quoted: 7/12 at 32k/900, then 6/12
   first-run and 9/12 assisted at 64k/900 (`dae4045`) - and 06d's 0/12 (64k/900, 0-1 output token a task)
   is that same file-blind arm returning nothing, which the section below lists rather than hides.
2. **A cost with no tokens read `$0.0000`** beside `tokens unavailable` on the same row, because cost was the
   initial value; it is now unavailable too.

**Claude's arm is missing because of contention, not a regression.** Another session ran
`--harnesses plain,claude --ctx 65536 --timeout 900` from 11:09 and kept a second 64k server resident; claude's
canary then ran 186.8 s with no tokens and the traffic guard marked it unavailable. This session's own `cargo`
builds for the iimage fix overlapped the same window. Finish by resuming the same results file on a quiet box:
`--run --ctx 65536 --timeout 300 --results docs/HARNESS-COMPARE-2026-12-06b.results.jsonl` - the 60 measured cells are announced and skipped, and claude's 12 run.

## Re-verification (2026-12-14)

The acceptance was re-run on a fresh worktree of `master` at 70d6c44.

`python tools/harness-compare.py --selftest` failed at first, scoring 6/12 for the stub harnesses that fix every
task. The cause was not in this tool: `python tools/check-task-set.py --root .` exits 1 on 15 of the 49 rows under
`docs/rows` (29 FAIL lines, e.g. `docs/rows/the-tick-does-not-take-a-row-a-pull-request-holds.json: missing "status"`
and `"budget" is None, expected int`), because rows queued since 2026-12-13 use the split format where status,
position and budget live in `logs/plan-state.db` (git-ignored). Six of the 12 seeded tasks use
`python tools/check-task-set.py --root .` as their acceptance, so their clean copy was already red and
`python tools/check-task-set.py --seed-selftest` failed the same six tasks before the change below.

Fixed in `tools/harness-compare.py` (`selftest`, lines 2199-2221 and 3216): the stub matrix now runs against a
fixture copy of the tree whose `docs/rows` holds one valid baseline row (`fixture-baseline.json`), so a red live row
gate no longer masks the instrument's own result. `--run` still proves the live task set in preflight
(`task_set_is_seeded` runs `check-task-set.py --seed-selftest` on the real root), and that refusal is unchanged.
The pre-existing row-gate regression is recorded as row `check-task-set-reads-rows-without-status`.

Measured after the change:

```
$ python tools/harness-compare.py --selftest
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, ...)
rc=0        (185.2 s wall)

$ python tools/check-docs.py --root .
check-docs: 210 markdown file(s) under ...\the-harnesses-are-compared-on-our-tasks
check-docs: ok
rc=0

$ python tools/check-claims.py --root .
check-claims: 25 marked claim(s) under ...
check-claims: ok
rc=0
```

The fixture's row baseline was also checked directly with the task set's own proof (`check-task-set.py --seed-selftest`
on a copy whose `docs/rows` holds only the baseline row): all 12 tasks report `clean=PASS seeded=FAIL(1) fixed=PASS`,
exit 0, 21.9 s.

The real-run half of the acceptance is carried by the existing reports, which were not overwritten:
`docs/HARNESS-COMPARE-2026-12-05b.md` (51 attempts: omp, opencode, codex, claude) and
`docs/HARNESS-COMPARE-2026-12-06f.md` (57 attempts: plain, omp, codex, opencode). Both name the fixed model
(`Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf`), its build (llama.cpp build 12611, commit 690b87d88) and the port it
was served on (8099), and every harness row carries `first_run`, `assisted`, `minutes` and `cost_usd`.
