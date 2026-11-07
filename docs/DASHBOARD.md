# Worker dashboard

Generated, never hosted: `tools/worker-dashboard.ps1` writes `dashboard.html`, one row per project.

Run: `powershell -NoProfile -File tools/worker-dashboard.ps1`, then open `dashboard.html`.

## Columns and where each number comes from

| column | source |
|---|---|
| Project, path, last commit | the configured list + `git log -1` |
| Version | `Cargo.toml` (empty when the project is not Rust) |
| Running | `docs/PLAN.json` entries with `status: running`, each with its `owner` |
| Heartbeat | age of `logs/plan-heartbeat.json` and the task it names |
| Current task | the running entries |
| Last done | last `done` entry in the ledger |
| Queue / Parked / Notes | pending+blocked+done counts, `### ` headings in `PLAN-BACKLOG.md`, files under `notes/` |
| Links | README, `notes/INDEX.md`, `PLAN.json`, `PLAN-BACKLOG.md` as `file:///` links |

## Decisions

- **Generated, not hosted.** A server would need its own loop, auth and state for the same information, and a page generated at 06:41 that
  says "generated at 06:41" cannot silently lie. Every row carries the heartbeat age for the same reason: "running" is a claim with a
  timestamp beside it.
- **Read-only.** The script never writes into the projects it reads — a dashboard that mutates what it reports is a control plane, and that
  is a different decision.
- **Staleness over cleverness.** A worker whose pid is alive but whose heartbeat is hours old shows *"running, stale ping"* rather than
  "running": the two disagree only when something is wrong, so the disagreement is worth surfacing.
- **Project list is a parameter**, so adding `rust_lessons` or a future project is one line, not a rewrite.

## Open items

- regenerate after every merge (the driver would call it at the end of a round) — not wired yet;
- a "last ping" per *worker* rather than per project, once more than one runs per project.
