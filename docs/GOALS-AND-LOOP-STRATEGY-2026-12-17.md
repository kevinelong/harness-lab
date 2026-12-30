# Goals and the agent / management loop strategy

**Written 2026-12-17.** This is the current operating picture: what we are trying to achieve, how individual agents
are looped over work, how the management loop decides what happens next, and where every piece lives. Detailed
history and measured cases are in `docs/LOOP-MANAGEMENT.md`, `docs/MANAGER-CYCLE.md`, `docs/PARALLEL-WORKERS.md`,
`plan-loop/docs/PLAN-LOOP-WORKFLOW.md`, `plan-loop/docs/CONCURRENCY.md`, and `local-llm-lab/AGENTS.md`.

## 1. What we are trying to achieve

The work is a measured, unattended software and research factory on this machine:

1. **Build useful projects that can be tested.** Every active project has a repository, a runnable gate, a row queue,
   and a versioning rule. Work lands only when a machine-checkable acceptance and the project's gate pass.
2. **Keep the queues moving without a person in the inner loop.** A worker claims one row, implements it in its own
   worktree, proves it, and lands it either directly or as a pull request. A manager cycle looks after the gaps:
   reading queues, triaging blocks, merging held pull requests that pass the contract, and queueing the next rows.
3. **Prefer evidence over opinion.** Every claimed result carries a command, an exit code, an artifact, a date, and
   the versions that moved under it. `local-llm-lab` follows the stricter lab-evidence-discipline rules.
4. **Keep human decisions human.** Publication, repository visibility, licenses, release pushes, deleting someone
   else's work, lowering a gate, and policy questions are not automated. A manager turns a question into a dated
   `docs/QUESTIONS-<date>.md` line and continues with the conservative choice.
5. **Use research to create work.** Daily reading scans feed dated reports and shortlists; shortlist testing turns
   verified changes into measured tests and then into rows or declarations. When behind, the newest changed
   thing (newest tag/build/model/release) is tested first, not the oldest backlog.
6. **Leave the machine usable.** No inference while workers are resident, respect memory/commit gates, shut down
   WSL when idle, keep repositories clean and pushed, and leave frozen evidence untouched.

### Active projects and their domains

| project | path | purpose / current shape |
|---|---|---|
| **plan-loop** | `C:\Users\kevin\plan-loop` | The shared plan-loop engine: claim, worktree, brief, session, verdict, merge/PR, status store. Not a product queue owner. |
| **harness-lab** | `C:\Users\kevin\harness-lab` | Fleet registry, fleet/overnight/manager loops, loop documentation, daily harness research scan and market sweeps. |
| **local-llm-lab** | `C:\Users\kevin\local-llm-lab` | Local model and harness lab: daily lab news scan, measured engine/model tests, declarations, evidence and reports. |
| **first-circle** | `C:\Users\kevin\first-circle` | Xevious/1942-style Gobekli Tepe vertical shooter (game, Rust). Always call the game **first-circle**; do not abbreviate it as FC. |
| **fc** | `C:\Users\kevin\fc` | Plain-English fantasy console/language and tooling (JS). `fc` is reserved for this project (and `fc-app` / `fc-releases`). |
| **iimage** | `C:\Users\kevin\iimage` | Windows image gallery and metadata viewer (Rust). |
| **lumen** | `C:\Users\kevin\lumen` | Terminal music player / audio workspace (Rust workspace). |
| **rust_lessons** | `C:\Users\kevin\rust_lessons` | Introduction to computer programming, taught in Rust (sixteen lessons). |
| **sim** | `C:\Users\kevin\sim` | turb2d, a 2D turbulence lab. |
| **tile-lab** | `C:\Users\kevin\tile-lab` | Reproducible experiments in tile-based GPU programming (TileLang/CUDA on the RTX 4060). |
| **model-pack-safety** | `C:\Users\kevin\model-pack-safety` | Checks that model packs declare the engine and format they need. |
| **local-video-models** | `C:\Users\kevin\local-video-models` | Local video-model evaluation project. |
| **local-voice-models** | `C:\Users\kevin\local-voice-models` | Local voice-model evaluation project. |
| **kevin-long-resume-project** | `C:\Users\kevin\kevin-long-resume-project` | Private resume archive: frozen bases, custom revisions, portrait studies and decision notes. |
| **freecad-keeper** | `C:\Users\kevin\freecad-keeper` | Keeps FreeCAD installed, verified and current for every account on this machine. |
| **quotes** | `C:\Users\kevin\quotes` | Pithy lines with checked provenance (claims ledger). |
| **micro** | `C:\Users\kevin\micro` | Research notes on streaming a 7-foot pool table to OBS. |
| **tek-tube** | `C:\Users\kevin\tek\tek-tube` | Tektronix 4010/4014 direct-view storage tube display emulator (Rust). |
| **zimage-native** | `C:\Users\kevin\zimage\zimage-native` | Native Win32 Rust UI for the picture folder (native engine; sibling of zimage-scenes). |
| **goproverbs** | `D:\projects\goproverbs` | Experimental Rust Go player with weighted, explainable heuristics. |
| **ace-shot-diagrams** | `C:\Users\kevin\projects\ace-shot-diagrams` | Interactive pool/billiards shot diagramming tool (web, Playwright gate). |
| **zimage-scenes** | `C:\Users\kevin\ai_bench\zimage-scenes` | zimage scene set; its path sits under the `ai_bench` `noRounds` prefix, so the fleet rotation skips it. |
| **alien-alley** | `C:\Users\kevin\aa` | Alien Alley game (Rust mechanics, HTML build and browser regressions, Android APK; gate `python tools/run_regressions.py`). Registered 2026-12-19. |
| **harness-manager-android** | `C:\Users\kevin\harness-manager-android` | Android harness manager app (Gradle unit tests). Registered 2026-12-19. |
| **stopmotion250** | `C:\Users\kevin\stopmotion250` | Blender stop-motion scene and motion check (`tools/check_motion.py`). Registered 2026-12-19. |
| **strata** | `C:\Users\kevin\strata` | Node project with a `node --test` gate. Registered 2026-12-19. |
| **15ball-scoresheet** | `C:\Users\kevin\score-ref\15ball-scoresheet` | Pool scoresheet web app plus Go server (`node --test && cd server && go test ./...`). Registered 2026-12-19. |
| **musictag-lab** | `C:\Users\kevin\musictag-lab` | Music tagging experiments (gate `python -m py_compile album_split.py ingest.py`). Registered 2026-12-19. |
| **diagram-bench** | `C:\Users\kevin\ai_bench\image-models-20261020` | Image-models benchmark workbench; its path sits under the `ai_bench` `noRounds` prefix, so it is frozen evidence and not an active rotation project. Registered 2026-12-19. |
| **score** | `C:\Users\kevin\score` | Android score app (race and scores checks, release check; gate `powershell -NoProfile -File scripts/gates.ps1`). Registered 2026-12-23 with its agent workflow; `C:\Users\kevin\score` has no `noRounds` prefix, so the rotation runs it. |
| **swarm-lab** | `C:\Users\kevin\swarm-lab` | Evaluation lab for local multi-agent (swarm) architectures on one llama-server model load with `-np N` slots (gate `powershell -NoProfile -File scripts/gates.ps1`). Registered 2026-12-30. |

`tools/check-goals-doc.py --root .` keeps this table and `devloop.json` in step: it fails when an active project in
the rotation is missing from this doc or when a backticked absolute path named here does not exist.

The project list and each project's test command, sweep command, version surface, branch, budget, and dependency stores
are in `C:\Users\kevin\harness-lab\devloop.json`.

## 2. Agent looping strategy (one worker, one row)

The loop engine is `C:\Users\kevin\plan-loop`. It drives any repository that provides the five-part contract:

| product provides | loop reads it |
|---|---|
| `docs/rows/<id>.json` (or one-file `docs/PLAN.json`) | the queue of row specs |
| status store under `logs/` (`scripts/plan-state.ts` writes SQLite `logs/plan-state.db`) | claim, owner, minutes, status, verified commit |
| `scripts/gate-installed-binary.ps1`, or none | post-merge artifact check by convention |
| `Cargo.toml` / `version.py` | what the integration step bumps |
| a clean trunk worktree | where a task branches from |

### Row shapes

- A row is one executable unit: an id, a title, an acceptance command/text, declared `files`, size (`small`/`medium`/
  `long`), optional `depends_on`, optional `land` (`direct` or `pr`), and a base-failing check or gate when the row
  introduces new behaviour.
- Rows are content and are tracked in git. Row **status** is runtime state and lives only in `logs/plan-state.db`;
  `docs/PLAN.json` is a generated view, not a record.
- A row is created from a real gap (roadmap/backlog item, measured defect, market sweep, research shortlist), with
  an acceptance a machine can run. Before queueing, preflight checks that the gate/acceptance fails at base (a
  `released` verdict); a green-at-base row is refused because it does not prove new work.
- A new row is synced into the store with `scripts/plan-state.ts sync` and checked with the project's status script.

### One round

1. **Claim.** The driver takes one pending row under an atomic claim record in `.git/plan-claims` (ids, not status
   alone, guard against two workers taking one row).
2. **Worktree.** The row gets its own linked worktree `C:\Users\kevin\<project>-work\<row>` and branch
   `plan/<row>`. The main checkout stays on the trunk. Dependency stores are linked, not copied (per `devloop.json`).
3. **Brief and session.** One `omp` session receives a generated brief: the row, its files, the acceptance, the
   gate, the project rules, and what evidence to leave. One session handles one row only. Workers can read and edit
   only their declared files; they cannot merge or write `done`.
4. **Work and local proof.** The worker implements, runs the row's acceptance and the project gate, writes evidence
   or notes where the project requires them, and commits on the branch. A user-visible change updates the user
   manual in the same branch; an internal refactor says no user-visible change.
5. **Verdict from the tree, not from the worker.** The driver checks, in order: the tree settled (two identical
   readings 500 ms apart); the acceptance command actually ran and exited 0; the branch changed only declared files;
   the driver (not the branch) owns any version bump; the project gate is green; post-merge smoke/read-back passed.
6. **Landing.** The driver merges directly when the row allows it, or pushes the branch and opens a PR when the
   row edits `scripts\*.ps1`, touches more than 20 files, or declares `land: pr`. For a PR the driver stops and marks
   the row blocked on review; a person or manager merges and records the trunk merge commit.
7. **Record.** `done` is written only with `verified_commit` equal to a commit the trunk actually carries
   (`plan-status.ps1 -Finish` for PR merges). The store refuses a `done` without such a commit. A timeout is not a
   verdict: loose commits are preserved and the row reports branch state and minutes measured.

### Concurrency and safety rules for agents

- **One writer per file**; one row per worktree/branch; merges are serialised by a lock.
- **No two workers on the same repository**; the fleet's default is one active worker at a time, with two allowed
  only when they are on disjoint repositories and the machine gates are open. Current `fleet-round.ps1` gates on
  no live `run-plan.pid`, so the scheduled loop runs one worker.
- **Resource gates before a round:** free physical >= 9 GiB, commit headroom >= 8 GiB, no loaded model server, no
  other live round. Model servers are detected by process (and `ollama ps`), never by service/tray name alone.
- **Serial test truth:** UI/bench tests use `--test-threads=1` and named cross-process mutexes where needed; the app
  and tests stay on private fixtures/PIDs, never the person's real data.
- **Freeze what must not move:** gates, floors, thresholds, and historical evidence are not edited to make work fit.
  No skipped checks, no lowered bar; new tests are only added for real edge cases or requested cases.
- **Clean state for the next round:** note files and bookkeeping are committed before a round starts; a dirty working
  tree stops a round and is a management defect to fix, not ignored.

### Engine, model, effort and budget

- The engine is chosen for the tools the row needs; the model is chosen for the judgment; thinking effort is chosen
  for how deeply it must investigate; budget (time/tokens) is a separate cost decision.
- Working assignment: strong planner at medium effort for planning, capable worker at high effort for execution,
  fast/low-effort workers for mechanical work against a validated gate, and no model decision for claim/verdict/
  merge (all deterministic in `run-plan.ps1`).
- New work starts fresh from the project state note/brief (`omp-fresh` pattern); sessions are phase-sized and end
  with the state note current. Do not treat a stale transcript as the plan.

## 3. Tools, LLM harnesses and custom work

### 3.1 Fleet architecture (what talks to what)

```mermaid
flowchart TD
    P["Kevin / person<br/>starts, stops, approves publication and PR policy"] --> SCHED["Windows Task Scheduler<br/>omp-fleet-round / omp-manager-cycle<br/>omp-nightly-loop / devloop-nightly / daily scans"]
    SCHED --> FLEET["fleet-round.ps1 / overnight.ps1<br/>memory gates, one rotating project"]
    SCHED --> MGR["manager-loop.ps1 + MANAGER-CYCLE.md<br/>read, queue rows, merge held PRs, write note"]
    SCHED --> NIGHT["devloop-nightly.ps1<br/>project sweep tests"]
    SCHED --> SCANS["daily harness scan + daily lab news scan"]
    FLEET --> ENGINE["plan-loop engine<br/>run-plan.ps1 + dispatch/merge/settle/state"]
    ENGINE --> STORE[("logs/plan-state.db<br/>SQLite status store")]
    ENGINE --> WORKTREE["per-row worktree + branch plan/<id>"]
    WORKTREE --> WORKER["omp worker session<br/>one row, declared files only"]
    WORKER --> GIT["git + gh<br/>direct merge or pull request"]
    GIT --> REPO["project repository<br/>rows, gates, version, evidence, manual"]
    GIT --> MGR
    MGR --> ROWS["new rows docs/rows/*.json"]
    ROWS --> ENGINE
    SCANS --> REPORTS["dated NEWS / HARNESS-NEWS / shortlist"]
    REPORTS --> ROWS
    NIGHT --> REPO
    MGR --> NOTES["MANAGER-CYCLE / QUESTIONS / STATE notes"]
```

### 3.2 Specific LLM and agent harnesses

| layer | tools used | role in our loop |
|---|---|---|
| Agent CLI / coding harness | **omp** (`omp.exe` on Windows; `omp` 19.4.9 in WSL; config in `C:\Users\kevin\.omp\agent\config.yml`, versioned in `omp-config`) | primary worker/manager/research session. Config uses DeepSeek models (`default` is flash/vision-exp tier, `slow` DeepSeek pro, `smol`/`plan` flash; fallback chains), `approvalMode: yolo`, skills and browser relay. `omp-fresh.cmd` / `omp-fresh.sh` start a fresh goal session from the project state note. |
| Other agent harnesses compared | **Claude Code**, **OpenCode**, **Codex**, **Aider** | `harness-lab/tools/harness-compare.py` drives real omp / OpenCode / Codex against one local `llama-server` over 12 seeded tasks; Claude Code reaches a local model through `claude-bridge.py`. Results and caveats live in `harness-lab/docs/HARNESS-COMPARE-*.md` and `HARNESSES.md` in local-llm-lab. |
| Local inference engines | **llama.cpp** (`llama-server`, `llama-cli`, `llama-bench`, CMake/CUDA builds such as b13385, KLD/logits tooling), **Strata** (streaming engine, `Niko1221/Strata`), **Ollama** (model store on D:\ollama), **LM Studio**, **Colibri**, **Magnitude** (catalog throughput only, not a quality engine) | llama.cpp is the main local engine and the source of per-build tests; Strata handles streamed low-bit giant models; Ollama/LM Studio for desktop serving. Magnitude is never used for a quality verdict. |
| Local model candidates | Qwen3.6-35B-A3B Q4_K_M; Qwen3.8-Flash-Next Q2_0 (Strata); Qwen4-35B-A3B Q4_K_M and DFlash2 drafters; MiMo 9B; MiniCPM5; NVIDIA/Qwen4 experiments | measured in `local-llm-lab` under frozen tasks, gates and version pinning. Current recorded recommendation: Qwen3.6-35B-A3B Q4_K_M on llama.cpp provisioned (131,072 context) as best overall, with Strata Qwen3.8-Flash-Next Q2_0 as the lower-RAM streaming tie; a 9B class model for fast local work. Nothing changes that recommendation without new measurements. |
| Remote/cloud model access | DeepSeek API via `DEEPSEEK_API_KEY` in the user environment; Claude/Codex CLIs where configured | `omp` sessions use the configured provider; no key is ever printed or committed. |
| Harness internals | skills packs (`agent-skills`, `anthropic-skills` vendored under `.omp\vendor`; lab `lab-evidence-discipline` under `.omp\skills`), MCP tools, Chrome relay extension/native host | `using-agent-skills` selects the process; `lab-evidence-discipline` governs every lab report; browser relay lets sessions drive real Chrome tabs. |
| System/build tools | Rust/Cargo, Node/Bun, Python, PowerShell, WSL Ubuntu (uv, inspect, ffmpeg, just, ripgrep, jq, gh, hyperfine, shellcheck) | project gates and instruments run on this toolchain; WSL is shut down when idle because it costs ~4.7 GiB. |

### 3.3 Custom work built for the loop and labs

| custom component | what it does |
|---|---|
| **plan-loop** (`C:\Users\kevin\plan-loop`) | Shared engine: `scripts/run-plan.ps1` (claim -> worktree -> brief -> session -> settle -> gate -> land), `run-plan-bg.ps1` detached wrapper, `plan-state.ts` SQLite store, `plan-status.ps1`, `plan-dispatch.ps1`, `plan-merge.ps1`, `plan-settle.ps1`, `plan-claim-fields.ps1`, and its own `gates.ps1` + dispatch/worktree/rows policy suites. |
| **harness-lab loop tools** | `devloop.json` registry; `tools/fleet-round.ps1`; `tools/overnight.ps1`; `tools/rounds.ps1`; `tools/manager-loop.ps1` + `MANAGER-CYCLE.md`; `tools/manager.py` (desk/HTTP/phone surface), `manager-mcp.py`, `manager-start.ps1` / `manager-stop.ps1`; `tools/schedule.ps1` (installs/checks the 15-minute tasks); `tools/nightly.ps1`; `tools/worker-dashboard.ps1` and `dashboard.html`; `round-watch.ps1`. |
| **harness-lab checkers and research** | `tools/check-docs.py` (runs `check-goals-doc.py` on the harness-lab tree), `check-goals-doc.py`, `check-claims.py`, `check-comments.py`, `check-skills-spec.py`, `protocol-check.ps1` (exit + JSON + known-bad fixture + baseline), `check-fleet-alive.ps1`, `check-project-drivable.ps1`, `harness-compare.py`, `claude-bridge.py`, `daily-harness-scan.cmd`, `verify-scan.ps1`, `discover.py`, `watch-later-harvest`. |
| **local-llm-lab instruments** | `tools/gate.py` (lab repo gate); `daily-news-scan.cmd`, `scan-topics.md` (bookmark-derived watchlist), `verify-scan.ps1`; `check-docs.py`, `check-rows.py`, `check-task-set.py`; `task_factory.py`, `rubric.py`, `harness_swap.py`, `arm_with_model.py`, `gradient-probe.py`, `evidence-size.py`, `tool_call_assertion.py`, `gate-dflash2-declaration.py`, `gate-tool-call-assertion.py`; frozen ranked batteries and `DECLARATION-TEMPLATE.md` declarations. |
| **per-project gates** | `first-circle/scripts/gates.ps1` (M3-M12 gates, row specs, shading/art checks); `lumen/scripts/gates.ps1` (workspace tests + per-row gate scripts such as gate-ratings, gate-crossfade, gate-equalizer, gate-queue-edit); `fc/tools/checks.mjs --strict` (language, port, visual goldens, embed/parity); `iimage/scripts/gates.ps1` (Rust library/docs/render/app-driven gates); harness-lab's own checkers. |
| **scheduled tasks** | `omp-fleet-round` (15 min), `omp-manager-cycle` (15 min), `omp-nightly-loop` (nightly batch), `devloop-nightly` (02:30), `omp daily harness scan` (07:45), `omp daily lab news scan` (06:30), `omp-loop-claim`, `omp-morning-check`, `omp-watch-later-harvest`. |
| **project-specific work** | first-circle (Xevious/1942-style Gobekli Tepe shooter, shaded sprites, relic options, display scaling); lumen (terminal music player with queue, counts, ratings, crossfade, equalizer); fc (fantasy console, language, SDK/export parity, CRT display effects); iimage (image gallery and metadata viewer); local-llm-lab (qwen4 loop patch, DFlash2 attn_input/draft-depth sweeps, build/model reports); harness-lab (this fleet and management layer). |

### 3.4 One round lifecycle (diagram)

```mermaid
sequenceDiagram
    participant T as Scheduled loop
    participant D as run-plan.ps1 driver
    participant W as omp worker
    participant G as Project gate
    participant R as Trunk / GitHub
    T->>D: claim next pending row (devloop registry)
    D->>D: create worktree plan/<row>, write brief
    D->>W: start one session with row + acceptance + files
    W->>W: implement, test, write evidence/manual, commit
    W-->>D: session exit (tree may still be moving)
    D->>D: settle tree (2 equal readings, 500 ms)
    D->>G: run acceptance and full gate
    alt green and direct land
        D->>R: version bump + merge + push, read back origin
        D->>D: Set row done with verified_commit
    else PR policy (scripts edit, >20 files, land:pr)
        D->>R: push branch + open PR, row blocked "awaits merge"
        Note over R: person/manager merges, then -Finish records commit
    else refusal / timeout
        D->>D: keep branch, name the reason, release claim
    end
```

### 3.5 Research-to-test-to-row loop (diagram)

```mermaid
flowchart LR
    S["daily scan<br/>harness-lab + local-llm-lab"] --> N["dated NEWS / HARNESS-NEWS<br/>sources + shortlist"]
    N --> L["rank newest changed item first"]
    L --> ST["stage build/model<br/>verify hashes, check space"]
    ST --> RUN["run under lab gates<br/>one inference workload, memory gates"]
    RUN --> EV["report + raw artifacts<br/>version, quant, context, seed, n"]
    EV --> DEC["update declarations / VOID rules / recommendations"]
    EV --> ROW["queue follow-up row in project"]
    ROW --> PLAN["plan-loop worker"]
    PLAN --> REL["release / docs / state note committed and pushed"]
```

## 4. Management looping strategy

There are two scheduled loops above the workers, plus the human steering surface.

```mermaid
flowchart TD
    S1["Windows Task Scheduler<br/>omp-fleet-round every 15 min"] --> F["fleet-round.ps1<br/>gate machine, pick one project"]
    S2["Windows Task Scheduler<br/>omp-manager-cycle every 15 min"] --> M["manager-loop.ps1<br/>one manager cycle max 10-20 min"]
    F --> R["run-plan.ps1<br/>claim one row, worker session, verdict, land"]
    R --> Q[("plan-state.db")]
    R --> GH["PR or direct merge"]
    M --> Q
    M --> GH
    M --> ROWS["queue new rows<br/>docs/rows/*.json"]
    O["overnight.ps1<br/>until 07:00"] --> F
    N["devloop-nightly 02:30"] --> SW["project sweep tests"]
    G["daily scans 06:30 / 07:45"] --> REP["dated reports + shortlists"]
    REP --> ROWS
```

### Fleet execution loop (`fleet-round.ps1`)

- Registered as scheduled task **`omp-fleet-round`**, every 15 minutes, `IgnoreNew`.
- Before starting: measures free physical, commit headroom, model residency, and existing `logs/run-plan.pid` across
  projects. It skips the round and logs the exact reason if any gate is closed.
- Picks one project in rotation from `devloop.json` that has pending rows, or a hand-pinned project from
  `logs/fleet-round-next.txt` (one name; consumed by the launch). It runs one row in that project via the configured
  runner (`plan-loop/scripts/run-plan.ps1`), with a project cap (default 16; a person may override explicitly and the
  log says so) and the project's budget.
- Logs to `C:\Users\kevin\harness-lab\logs\fleet-round.log`; state of the last project in
  `logs/fleet-round-state.json`. The lock is `logs/fleet-round.lock`.

### Overnight loop (`overnight.ps1`)

- Runs until a stated wall clock (normal 07:00), repeatedly invoking a fleet round, tracking pending counts before
  and after each round, and distinguishing a real round from a short refusal:
  - short round with pending unchanged and a refusal marker is a refusal, not a stall;
  - a real round or an explicit refusal is reported with row, exit, minutes, pending delta;
  - repeated stalls drop the project from scope for the night and are reported rather than hidden.
- Logs to `logs/overnight-<date>.log`. It is the nightly bulk drain; the every-15-minute task is the tick.

### Manager loop (`manager-loop.ps1` + `manager-cycle` contract)

- Registered as scheduled task **`omp-manager-cycle`**, every 15 minutes. One cycle is at most 10-20 minutes of a
  session, then stops. It is skipped cheaply (one line, no model spend) when there is no held PR, no blocked row, and
  no dry queue. The last reasoned state is memorised in `logs/manager-last.json`; only a successful exit updates it.
- The contract is `docs/MANAGER-CYCLE.md`. What the manager may do:
  1. **Read everything:** `devloop.json`, each repository's `plan-status.ps1`, open PRs with labels/bodies, recent
     round logs, state notes, and `docs/BACKLOG` / `docs/QUESTIONS` / market notes.
  2. **Queue rows:** write `docs/rows/<id>.json` with a machine-runnable acceptance and a base-failing check/preflight;
     when in doubt queue a row rather than make a judgment call.
  3. **Fix a checker when a block is proven false:** only with a reproduction showing the same command passes where it
     should and fails only because of the checker, plus a test or dated measurement.
  4. **Merge a held PR only when all hold:** body shows `Gate result: exit 0` and `Acceptance result: exit 0`; no
     visibility/license/`AGENTS.md` change; any version bump is the one the version rule calls for and matches all
     surfaces (`Cargo.toml`, `Cargo.lock`, `README.md`, `version.py`), with old and new versions named; the merge is
     the reviewer's decision and the cycle note records what was checked; record the merge commit with
     `plan-status.ps1 -Finish`.
  5. **Write the record:** append the cycle note to `docs/MANAGER-CYCLE-<date>.md` and update the state note read.
     Commit notes before the cycle's last action so the next round does not start on a dirty tree.
  6. **Restart the monitor if absent; shut down WSL if idle.** Do not touch a live round.
- What it must not do without Kevin: change visibility, push releases/tags, edit `AGENTS.md`, delete work not its own
  (owned branches, kept trees with uncommitted changes, `plan-stale/*`), lower a gate or merge with a red gate line,
  start local inference while a round is resident, run two workers on one repository. It never pauses for a question:
  the question becomes a line in `docs/QUESTIONS-<date>.md` and the cycle continues with the conservative choice.
- Stop conditions (report, do not proceed): `nvidia-smi` not answering twice 5 s apart; free physical < 6 GiB or
  commit headroom < 4 GiB; another manager holds the lock or a worker round is writing the same tree; budget spent.
- Steering from anywhere: `python tools/manager.py --say <repo> --text "<judgement>" [--row <id>]` writes a pushed,
  committed, audited review note; `tools/manager-mcp.py` exposes the same verbs over MCP. The phone/HTTP manager
  surface (tokens, audit log, `--status`, `--selftest`) is the same model's remote door.

### Nightly sweep and research loops

- **`devloop-nightly`** (02:30): runs each registered project's deterministic `sweep` command (and app-driven sweeps
  after, on a private desktop), records results in the project's nightly log; it does not replace the per-row gate.
- **`omp daily lab news scan`** (06:30): one reading-only `omp` run over the local-LLM lab sources; writes a dated
  `NEWS-<date>.md`, updates declarations/notes, and commits; shortlist items become measurements or rows. Watchlist
  topics come from `local-llm-lab/tools/scan-topics.md` (including bookmarked topics). The scan never downloads or runs
  models; the lab tests what it finds under the lab gates and evidence rules.
- **`omp daily harness scan`** (07:45, scheduled): reading-only harness workflow research; writes
  `HARNESS-NEWS-<date>.md` with sourced, dated claims and a ranked shortlist; a market sweep files 3-5 dated rows
  checked against our own surface. Watch-later harvest and morning check are separate scheduled tasks.
- **Research -> test -> row loop:** shortlist the newest changed item first; stage with checksum verification; run
  under explicit gates; keep raw artifacts and a dated report; declare build/model/quant/context/seed; commit and push;
  only then queue follow-up work or promote a declaration.

## 5. Human (Kevin) contract

- **The person starts/stops work, approves PR merges where the policy says review, publishes, changes visibility,
  licenses, or makes a destructive change.** Managers and workers do the rest.
- **Every project is a private git repo from its first commit**, with a dependency-store `.gitignore` block in that
  first commit; no dependency stores or build outputs in git. `LICENSE.md` = FSL-1.1-MIT (or ALv2 if explicitly
  chosen) before any repo becomes public.
- **Versioning:** `major.minor.patch`; patch for bug fixes, minor for features (patch resets), major only on official
  releases; one constant is the source of truth; show it in the window's bottom-right; the driver writes the bump on
  landing.
- **Per-turn discipline:** update the project README/state note and commit/push every turn's work; do not batch a
  turn's work into the next turn's push. Never `git add -A` with other writers in the tree; stage named paths.
- **Documentation moves with user-visible changes:** update the user manual in the same branch; otherwise say no
  user-visible change.
- **Lab gates:** one inference workload at a time, no model resident while inference or workers run, >=9 GiB free
  physical and >=8 GiB commit headroom before loads, WSL shut down when idle; preserve frozen evidence.
- **Downloads:** may be downloaded without asking, but check free space, choose the target drive deliberately (`D:`
  for model weights; `C:` is the system drive), and record source/revision/hash beside the project note.

## 6. Current snapshot (2026-12-17 morning)

- Queues: **first-circle 17 done, lumen 38 done, fc 36 done, harness-lab 59 done, iimage 229 done, local-llm-lab 18
  done**; all six are `pending 0 | running 0 | blocked 0`. Other registered projects have no pending rows (zimage-native
  has one blocked decide-fate row; zimage-scenes has one timed-out blocked row). No worker is running.
- The last overnight rounds landed lumen `0034-ratings`, `0035-crossfade`, `0036-equalizer`, fc
  `c4-4-list-noun-auto-image`, `c4-5-scene-backgrounds`; iimage PR #31/#32 were merged by hand and recorded;
  current `main`/`master` heads are pushed.
- Host headroom at last gate: **~36 GiB free physical / ~24 GiB commit**, WSL stopped, no model resident. The normal
  next step when a queue is empty is for the manager cycle to file new rows from project backlogs/roadmaps or market
  sweeps, or for the person to ask for a specific row.

## 7. Commands people actually run

```powershell
# What is in a project's queue and what is running
powershell -NoProfile -File C:\Users\kevin\plan-loop\scripts\plan-status.ps1 -Repo C:\Users\kevin\first-circle

# One bounded plan round in one project (detached wrapper exists as run-plan-bg.ps1)
powershell -NoProfile -File C:\Users\kevin\plan-loop\scripts\run-plan.ps1 -Repo C:\Users\kevin\lumen -Main main

# Fleet tick (gates + one rotating project) and overnight drain
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\fleet-round.ps1
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\overnight.ps1 -Until 07:00

# Manager cycle: dry run, one cycle, or schedule status/install
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\manager-loop.ps1 -DryRun
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\manager-loop.ps1 -Cycles 1 -Minutes 20
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\schedule.ps1 -Status

# Research scans
python C:\Users\kevin\local-llm-lab\tools\gate.py
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\protocol-check.ps1
```

## 8. Non-negotiable failure lessons baked into the above

- A checker must catch a known-bad case; a gate that cannot fail is not a gate.
- A fallback must announce itself; an unannounced fallback hides a lifecycle bug.
- Ids for entities, names for display, indexes only within a frame; status is never a tracked file.
- A `done` names a commit the trunk carries; a worker's self-report is not the verdict.
- A timeout is not a verdict; keep the branch and report commits and minutes.
- A dirty tree, stale STOP marker, missing dependency store, or a changed version surface looks like a product failure
  until ruled out; check the harness before blaming the model or code.
- Silence is failure: every skip, refusal, gate trip, and stop must name its reason in the log.
- Report the newest thing first when the queue is behind; do not let an old backlog displace a new measured change.
- Keep the record: date, command, exit code, artifact, versions, and any deviation. If it is not written down where the
  next reader looks, it did not happen.
