# Discovery sweep, 2026-12-13: every folder the notes name, in three buckets

Kevin, 2026-12-13: *"there are more projects and project candidates than that maybe on D drive or alternate
kevin home folders"*, and then the lens that changes the rule: **a registry entry needs a trunk and a gate. Software has
both by construction; task-shaped work has neither until someone writes them, so a repo-only sweep under-counts
`ai_bench`, `D:\Codex`, `D:\backup`.**

Method, so this can be re-run: **`python tools/discover.py`** (added with this note; `--json` for the
machine-readable form, `--root`/`--droot`/`--since` to change scope). It walks for `.git`, dates each repository, and
applies the note-file lens; 12 s on this machine.

Denominators, named so they are not conflated: a bare `fd -H -t d -d 4 '^\.git$' ~` finds **392** repositories, of which
**227 were the plan-loop gate suite's fixtures in `%TEMP%` on the day of the sweep**, and most of the rest are
`Dropbox\IdeaProjects`, `OneDrive` and vendored packs. The tool excludes the sync trees, scratch, foreign clones (origin
without `kevinelong`) and the driver's own `*-work` worktrees, and reports **93 repositories, 78 with a commit since
2026-09-01, 15 registered, 50 trunked candidates**. My first ad-hoc pass said 28; it was under-counting, which is the
reason to keep a script.

The note lens covers every top-level folder on `C:\Users\kevin` and `D:`, and `ai_bench\*`, `D:\projects\*`,
`D:\Codex\*` - a `.md`/`.txt` whose name carries `PLAN`, `QUEUE`, `NEXT`, `CONTINUE`, `RESUME`, `STATE`, `STATUS`,
HANDOFF`, `TODO` or `ROADMAP`, plus a count of date-named files. Junctions were not followed (`Application Data` and
`Local Settings` are legacy aliases into `AppData` and produced 50,000 false files).
`AppData` and produced 50,000 false files), and `*-work` folders were skipped: they are the driver's worktrees.

## Bucket 1 - a trunk, recent work, not registered

Software-shaped. Each already has a surface, so the gate is implied or a wrapper away; none is registered.

| project | last commit | surface | gate evidence today |
|---|---|---|---|
| `quotes` | 2026-12-12 | none (1 md) | `check.py`, `tools/` - a verifier exists |
| `musictag-lab` | 2026-12-12, **2 dirty** | none (4 md) | `verify.py`, `check_edges.py`, `tools/` |
| `aa` | 2026-12-12 | none (3 md) | `tools/`; 0.11.2 in the commit subject |
| `alien-alley-releases` | 2026-12-12 | none (3 md) | the `<project>-releases` pattern; publishes `aa` |
| `harness-manager-android` | 2026-12-07 | none (1 md) | **none**; README states `Version **0.1.4**`; gate would be the APK build |
| `stopmotion250` | 2026-12-06 | none (2 md) | `tools/`; README `Version **0.6.0**`; it already runs a 03:00 job |
| `art` | 2026-12-04, **227 dirty** | none (3 md) | `tools/`; the dirty tree is 227 `renders/*.json` - outputs tracked as sources |
| `omp-config` | 2026-12-08 | none (2 md) | `sync.ps1`; configuration, not a project to run rows against |
| `tc`, `textcrush-android`, `textcrush-ios` | 2026-12-01 | none | real projects, but **frozen by Kevin's rule** (commit locally, never push); registration would fight that |
| `clvrclvr` | 2026-11-03 | `version.py` | `scripts/`; `VERSION = "0.1.1"` |
| `tradcomm` | 2026-10-19 | none (3 md) | none named; signing/deploy commit |
| `tyg` | 2026-10-15 | none (2 md) | none |
| `micro` | 2026-10-15 | none (6 md) | `test_claims.py` - the row shape this project already uses |
| `score`, `score-ref/15ball-scoresheet` | 2026-10-15 | none | last `018:` row; `score-ref` is a non-git container around a repo |
| `projects/ace-shot-diagrams` | 2026-10-16 | `package.json` | **twelve** `verify-*.js` scripts - the strongest gate of the set |
| `fc-app`, `fc-releases` | 2026-10-15 / 10-14 | none | siblings of the registered `fc` |
| `tek/tek-tube`, `tek/tek-tube-releases` | 2026-10-31 | `Cargo.toml` 0.3.4 | a cargo gate, so implied |
| `zimage/zimage-native` | 2026-11-05 | `Cargo.toml` 0.1.0 | cargo gate implied |
| `ai_bench/zimage-web`, `ai_bench/zimage-native` | 2026-10-28 | none | a web app; `zimage-scenes` is the registered sibling |
| `D:\projects\goproverbs` | 2026-10-12 | `Cargo.toml` 0.1.0 | cargo gate implied; `SESSION-HANDOFF.md` + three NEURAL-LED plan docs |
| `tmp/llama-loop` | 2026-12-03 | `pyproject.toml`, **detached, 2 dirty** | an unregistered llama.cpp checkout with local edits - needs a decision, not a registry entry |

Not candidates, though they are repositories: third-party clones inside `ai_bench` (`harness-research-20260928/goose`,
`localharness`, `mini-swe-agent`, `staged-bespoke-20261005/nimble`, `staged-strata-*`) and vendored packs
(`.omp/vendor/agent-skills`, `anthropic-skills`, `superpowers`).

## Bucket 2 - intent, no trunk

The class a repo sweep misses. Each has a note that says what is wanted and dated files that show it is being worked;
none has `.git`, so none can hold a row today.

| folder | note | dated files | shape |
|---|---|---|---|
| `~\ai_bench` | `CONTINUE-HERE.md`, `tyg-state-2026-10-12.md` | 83 | the lab's working area: models, fixtures, comparisons, and several finished tracks |
| `~\ai_bench\new-items-20261007` | `RESUME.md` | 0 | item triage that never became rows |
| `~\ai_bench\candidates-20261007-v2` | `RESUME.md` | 0 | 165 files: a scoring round |
| `~\ai_bench\candidates-20261007-v7` | `RESUME.md` | 12 | 333 files |
| `~\ai_bench\candidates-20261007-v8` | `RESUME.md` | 6 | 250 files |
| `~\ai_bench\bespoke-suite-2026100{5,7}-v1`, `20261010-v1` | `RESUME.md` each | 0 | benchmark suites with a minimium boot under them |
| `~\ai_bench\queue-20261008-gpt-oss-120b` | `RESUME.md` | 0 | 2 files: a queue stub |
| `D:\projects\goproverbs` | (bucket 1 - it does have a trunk) | | |
| `D:\Codex\ai_bench\decomp-test\claude-transparent` | `PLAN.md` | 0 | a decompilation study |
| `D:\Codex\House Rules 2026 v3` | `START_HERE_Plan_v01.txt`, revision reports | 10 | 143 GB of a writing/graphics project; task-shaped throughout |
| `~\score-ref` | (container; the repo inside is bucket 1) | 0 | |

Two of these are exactly the 2026-11-17 case: `image-models-20261020` and `blender-assets` were bare directories until
the private-repo rule was set **because promotion later means the record starts mid-work**. Both are still bare and still
not registered; `blender-assets` keeps its contact sheets and manifest in git only because it is a repo.

## Bucket 3 - outputs, not projects

`D:\models` (351 GB), `D:\ai_bench-models` (157 GB), `D:\build` (35 GB), `D:\backup` (1.5 GB), `D:\renders` (696 MB),
`D:\packs`, `D:\ollama`, `D:\WSL`, `D:\music`, `D:\downloads`, `ai_bench\staged-*` (copied model sets, not candidates),
`~\dsq-runs` (gate logs), `~\tmp-relay`, `~\ssh`, `~\tmp\vsim*` (the dispatch test's fixtures - deleted today).

`art` shows the hazard this bucket creates: 227 files under `renders/` are **tracked**, so every run leaves the tree
dirty. A worker there would find a dirty tree by design and the driver's clean-tree checks would refuse by name.

## The gap this sweep proves, and the smallest way to close it

`devloop.json` carries no `gate` field at all - 15 entries, `gate=None` on every one - because the driver derives the gate
from the surface (`cargo test`, `npm test`, a project's `scripts/gates.ps1`). A task-shaped folder has no surface, so
registering one first and discovering that at the gate is the expensive order Kevin named.

Two pieces, in this order:

1. **`tools/gate-note.ps1 <repo> <doc> <checklist-json>`** - asserts a document's checklist: every line `- [ ]` must be
   `- [x]`, or a named count must match a file count, with the exit code as the gate. Cheap, and it makes "the checklist is
   complete" a gate rather than an opinion.
2. **A row shape for it**: acceptance = `{ kind: "note", path, rule }` instead of an executable command, and the driver's
   "names no executable acceptance" refusal becomes "names no acceptance" with the note form accepted.

Until both exist, bucket 2 stays where it is and bucket 1 is registrable one project at a time, gate first.

## What the second pass changed

- **50 trunked candidates, not 28.** The tool dates every repository and excludes four classes my first pass counted by
  hand: the gate suite's fixtures, `Dropbox`/`OneDrive` clones, other people's repositories, and the driver's worktrees.
- **`D:\Codex\House Rules 2026 v3` is a git repository**, not an intent-only folder: 143 GB, `main`, four dirty files. It
  is bucket 1 with a large body, and its gate would have to be written.
- **Several projects exist twice on disk**: `kevin-long-resume-project` and `kevin-long-resume-archive` under both `~` and
  `D:\Codex`, `zimage-scenes` under `ai_bench` (2026-11-28, the registered one) and `~\zimage` (2026-11-05),
  `omp-prompt-loop` under `D:\projects`. The registered path is the current one in each case checked, so this is a
  duplicate-checkout pattern to be aware of, not a stale registry.
- The engine itself, `plan-loop`, is **not** registered and should not be: it holds no rows of its own.

## Registered 2026-12-13 (six, gate first)

| project | gate | measured before registering | drivable in a task tree |
|---|---|---|---|
| `quotes` | `python check.py` | exit 0, 204 entries (7 disputed, 2 inscription, 11 misattribution, 15 popular-attribution, 92 unattributed, 77 verified) | exit 0 in a throwaway worktree |
| `micro` | `python test_claims.py` | exit 0: 7 table rows, the 34 in threshold, 4 threshold statements, the fisheye spec, the decision packet | exit 0 in a throwaway worktree |
| `tek-tube` | `cargo test` | exit 0 at 0.3.4 | checker read ok=131 in both trees |
| `zimage-native` | `cargo test` | exit 0 at 0.1.0 | ok=42 in both trees |
| `goproverbs` | `cargo test` | exit 0 at 0.1.0 | ok=65 in both trees |
| `ace-shot-diagrams` | `npm test` (playwright) | exit 0, 139 checks, 208 s | **unproven**: the checker timed out on main (12-minute budget) and read 0/0 for the tree, so its "yes" is the vacuous verdict row `the-drivability-check-reads-a-gate-it-cannot-parse-or-says-i` already names |

`musictag-lab` was measured and **not** registered: `python verify.py` dies `ModuleNotFoundError: No module named
'mutagen'`, so it has no runnable gate until that dependency exists. Registering it first would have discovered this at
the gate.

Queue size is unchanged where it matters: all six have an empty `docs/rows`, so the fleet skips them (`no pending row`)
until someone files a row. That is the honest state - a trunk and a gate are what registration buys, not work.
