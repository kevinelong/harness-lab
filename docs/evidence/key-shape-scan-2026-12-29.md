# Key-shape scan of notes/, photos-posts/ and git log (2026-12-29)

Read-only scan for key/password shapes in the versioned records of this repository.
No file was modified by the scan, and **no secret value was printed**: every table below
carries counts and paths only, with matched values redacted. Where a pattern name appears
below it is the pattern itself, not a matched credential.

Row: `docs/rows/key-shape-scan-of-notes-and-photos-posts.json`
Gate: `python tools/gate-key-shape-scan.py` (exits 0 with this file present).

## Scope and method

- Working tree: `notes/` and `photos-posts/` (487 files total, 189 text files scanned;
  the 298 binary image files under `photos-posts/raw/` were skipped as non-text).
- History: `git log -p --no-color --no-ext-diff HEAD` over 2,781 commits; only added
  (`+`) lines were matched, each attributed to the file path in its `+++ b/` header.
- Patterns (regex, matched per line; `sk-`, `ghp_`, `github_pat_` and `AKIA` require a
  non-alphanumeric boundary before the prefix so words like `task-`/`disk-` do not count;
  the raw substring form of `sk-` was also counted to show the difference):

| pattern | regex |
|---|---|
| `sk-` | `(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{8,}` |
| `sk-` (raw substring, for reference) | `sk-[A-Za-z0-9_-]{8,}` |
| `ghp_` | `ghp_[A-Za-z0-9]{8,}` |
| `github_pat_` | `github_pat_[A-Za-z0-9_]{8,}` |
| `AKIA` | `AKIA[0-9A-Z]{8,}` |
| `BEGIN PRIVATE KEY` | `BEGIN [A-Z ]*PRIVATE KEY` |
| `password=` | `password\s*=\s*\S+` (case-insensitive) |

## Working tree: `notes/` and `photos-posts/`

Hit counts by pattern (lines) and by path:

| pattern | hit lines | paths |
|---|---|---|
| `sk-` (boundary) | 0 | 0 |
| `sk-` (raw substring) | 24 | 12 |
| `ghp_` | 0 | 0 |
| `github_pat_` | 0 | 0 |
| `AKIA` | 0 | 0 |
| `BEGIN PRIVATE KEY` | 0 | 0 |
| `password=` | 0 | 0 |

The 24 raw-substring `sk-` lines are all inside ordinary words ending in `sk-`
(`task-`, `disk-`), which is why the boundary form reports 0. Paths and line counts:

| path | `sk-` substring lines |
|---|---|
| `notes/2026-12-05-a-task-is-a-seeded-defect-not-a-validator-worker.txt` | 3 |
| `notes/2026-12-14-a-resumed-comparison-checks-the-task-it-measured-worker.txt` | 3 |
| `notes/2026-12-14-a-task-is-a-seeded-defect-not-a-validator-worker.txt` | 3 |
| `notes/2026-12-14-check-task-set-reads-rows-without-status-worker.txt` | 4 |
| `notes/2026-12-14-market-sweep-2026-12-06-worker.txt` | 1 |
| `notes/2026-12-14-the-comparison-carries-a-plain-arm-worker.txt` | 1 |
| `notes/2026-12-14-the-control-can-pass-a-task-with-a-second-response-worker.txt` | 3 |
| `notes/2026-12-14-the-harnesses-are-compared-on-our-tasks-worker.txt` | 2 |
| `photos-posts/057.md` | 1 |
| `photos-posts/116.md` | 1 |
| `photos-posts/234.md` | 1 |
| `photos-posts/TLDR.md` | 1 |

## Git history: `git log`

Hit counts by pattern across all added lines in 2,781 commits, and the subset whose path
is under `notes/` or `photos-posts/`:

| pattern | hit lines | paths | commits | in `notes/` + `photos-posts/` (lines / paths) |
|---|---|---|---|---|
| `sk-` (boundary) | 0 | 0 | 0 | 0 / 0 |
| `sk-` (raw substring) | 115 | 59 | 52 | 24 / 12 |
| `ghp_` | 0 | 0 | 0 | 0 / 0 |
| `github_pat_` | 0 | 0 | 0 | 0 / 0 |
| `AKIA` | 0 | 0 | 0 | 0 / 0 |
| `BEGIN PRIVATE KEY` | 1 | 1 | 1 | 0 / 0 |
| `password=` | 1 | 1 | 1 | 0 / 0 |

- The `sk-` substring hits in `notes/` (20 lines, 8 paths) and `photos-posts/` (4 lines,
  4 paths) are the same 12 paths listed in the working-tree table above.
- The other 91 substring hits / 47 paths are outside the scan scope, in history for
  files elsewhere: `docs/` 23 paths / 40 lines, repo root 15 paths / 19 lines,
  `logs/` 7 paths / 29 lines, `tools/` 1 path / 2 lines, `tasks/` 1 path / 1 line. All
  are the same `task-`/`disk-` word-substring false positives; the boundary `sk-`
  pattern reports 0 in history as well.
- The single `BEGIN PRIVATE KEY` hit and the single `password=` hit are both in
  `docs/rows/key-shape-scan-of-notes-and-photos-posts.json` (commit `c295b1e`), which
  is this row's own `note` naming the patterns to scan for. They are pattern names, not
  a secret; no other commit and no file under `notes/` or `photos-posts/` matched either
  pattern.

Conclusion: no key-shaped or password-shaped value was found in `notes/`,
`photos-posts/`, or commit history. Counts and paths are reported here; no matched value
was printed and every match is redacted by construction.

## `destructive_guard` posture (gstack v1.116.1.0, #5995, #5952)

Source: `HARNESS-NEWS-2026-12-29.md` §2.2 and §5 item 1.

- **gstack #5952** (`2026-12-28T19:26Z`, security fix): gbrain notes had saved real
  secrets; the update does not scrub existing notes, so users must change affected keys
  and clean with gbrain >= 0.60.893.0. This scan is the same question asked of our own
  versioned `notes/` and `photos-posts/`: both are clean (above).
- **gstack #5995** (`2026-12-29T09:41Z`): `destructive_guard` gained a third value
  `wipes`, now the default. It only refuses to wipe a disk, the home folder, or a system
  or personal folder; project-local `rm -rf`, `git reset --hard`, force-push and
  `DROP TABLE` run without a question or warning in Claude Code and Codex. `on` restores
  the full `/careful` check; `off` disables everything. If the check cannot run, the
  command runs.
- **Our posture**: `C:/Users/kevin/.omp/agent/config.yml` line 18 sets
  `approvalMode: yolo` (WSL copy `~/.omp/agent/config.yml` line 22 the same). A grep of
  both configs for `destructive`, `wipe`, `guard` and `yolo` returns only the
  `approvalMode: yolo` lines: there is **no wipe guard of any kind** in our omp setup,
  and `tools.approvalMode: yolo` ignores the critical destructive bash override, so
  project `rm -rf`, `git reset --hard`, force-push and `DROP TABLE` run unattended with
  no refusal and no warning. That is recorded here as the measured posture; no config
  change was made by this read-only row.
