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

Measured 2026-12-05 15:40, before the pilot: `preflight: 12 task(s) selected, 28.7 GiB free, 24.5 GiB commit headroom,
0 plan worker(s) [], 0 inference process(es), 0 supervisor(s)` - `the run may start`. At 14:45 the same check would
have refused with two worker pids, which is the state this row was deferred in.

## The pilot, and the two defects it found (2026-12-05 16:00)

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

## Not done, and why

**The real run has not been started.** It is one inference workload of 12 tasks x 3 drivable harnesses (up to two
sessions each) against one GGUF, and the machine's rule is one inference workload at a time with no unattended
workers resident. Measured at decision time (2026-12-05 14:45): 28.1 GiB free physical, 24.7 GiB commit headroom,
RTX 5070 with 12,227 MiB of which 2,450 MiB was in use, and **six** `run-plan.ps1` supervisors live. The model
candidates are `D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (about 17 GB, so hybrid
offload on a 12 GB card) or `D:/models/bonsai/Ternary-Bonsai-2.5-27B-Q2_0.gguf` (7.3 GiB resident, fits, weaker).
The command is ready:

```
python tools/harness-compare.py --run --model D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf --port 8099 --ctx 32768 --timeout 300
```

The pilot above is this command restricted to one task and two harnesses (`--tasks ... --harnesses omp,opencode
--out %TEMP%/hc-pilot.md`), and it drove the real model end to end.

**Claude Code is unavailable on this wire** and will be a row carrying the 404, with the reason, unless a translating
proxy is built. That is a finding, not a missing number.

## What is now fragile

- The stub server's Responses stream implements the events codex's client reads today (0.158.0); a codex upgrade can
  move that contract, and `--smoke` is the cheap detector.
- `--smoke` is not part of `--selftest`: an offline acceptance cannot depend on three installed CLIs.
- The task set's 12 tasks cover three gates. Growing it to the other instruments needs their inputs in the tree
  first (a comments cache fixture, a GGUF build fixture), which is its own row.
