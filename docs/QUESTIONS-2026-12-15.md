# Questions for Kevin — 2026-12-15

## Q63 - first-circle PR #6 (m5b pseudo-3d shaded art) is held, CONFLICTING, and its base version is stale (measured 15:20)

PR #6 `plan/m5b-pseudo-3d-shaded-art` (opened by the 14:45 manual round) carries `Gate result: exit 0` and
`Acceptance result: exit 0`, touches `scripts/gate-art.ps1` and `scripts/gates.ps1` (driver files, so `land: pr`),
and bumps version 0.6.1 -> 0.7.0 (feature, minor) with all four surfaces (`Cargo.toml`, `Cargo.lock`, `README.md`,
`version.py`) agreeing at 0.7.0 on the branch. But `git merge-tree --write-tree main plan/m5b-pseudo-3d-shaded-art`
exits 1 (conflicts in Cargo.toml/Cargo.lock - the PR is `CONFLICTING`/`DIRTY`), and `main` is now 0.6.2 (commit
`1299fb0` "chore: Cargo.lock version 0.6.2" after the grid row landed), so the bump is also stale. Manager choice per
contract: a CONFLICTING PR is not merged and not closed - left held, reported here. Kevin: most likely close and redo
m5b from main (0.6.2 -> 0.7.0); the work itself passed both of its checks.

## Q64 - first-circle m5c blocked: the row's behaviour change contradicts the respawn assertions the weakening gate protects (measured 17:30)

`m5c-scroll-bound-entities` ran eight rounds (15:29-17:14), each exit 1 with the same refusal: the worker deleted four
assertions in `src/main.rs` (`ground target should respawn`, `target should respawn`, and the wave budget/air counts).
The row's note asks to replace fixed-screen respawn with world-bound scrolling, so the old assertions encode the
behaviour the row removes, and the test-weakening gate forbids deleting or rewriting them. Blocked by the manager so
claim order moves on (`next: m7-title-pause-gameover-ui`); stored with the measured verdict. A person must either say
which assertions judge the new lifecycle (freeze them at the new expected values before the round, or name the
assertions the row may replace) or re-plan the row. Separately, plan-loop 0.2.8 fixes the driver's blocked write
failing on a double quote in the reason (PowerShell 5.1 mangling), which had left the row `running` between ticks.

## Q65 - lumen 0027 blocked: the row's acceptance requires the behaviour change its own assertions forbid (measured 19:08)

`0027-art-probe-every-frame` ran 18:59-19:08 and blocked on `the branch weakened its tests - 4 test assertions were
deleted` in `crates/lumen-cli/src/main.rs`. The row's acceptance itself asks for `cover()` to be called once per track
change, not once per frame, i.e. `art_cache_miss` must stop reporting a miss on later frames - the old test asserted
`assert!(art_cache_miss(&mut dots, &mut rgba, 1));` with the comment "the cover probe is retried" and labelled the
re-probe the bug. The worker changed the signature, inverted that assertion, added two later-frame checks plus a new
`egui_art_probe` test, and was blocked by the weakening gate (same class as Q64 on first-circle m5c). Left blocked; the
branch `plan/0027-art-probe-every-frame` (`27fb34c`) is untouched. A person must decide the policy: allow a row to name
assertions it replaces, pre-seed the updated tests on trunk, or re-plan the row.

## Q66 - preflight names powershell as the missing command when PowerShell wraps the "not recognized" term line (measured 19:16)

lumen preflight 0018-chunky and 0019-vfd report `unclassified - the command could not be found: powershell`, while
their logs show `gate-grid.ps1` failing on `target\release\lumen.exe is not recognized` (not built in the preflight
worktree). The 0.2.7 regex `The term\s+'([^']+)'\s+is not recognized` misses because PowerShell wraps the message
(`The term \r\n'...exe' is not \r\nrecognized`). Confirmed with the same regex on the log text: NO MATCH. Both stay
`unclassified` (same verdict, misleading name). Not fixed this cycle: a plan-loop fix carries a test plus the 659 s
dispatch suite; queued as a follow-up for a plan-loop cycle.

## Q67 - first-circle store holds pending rows with no specs (observed 19:44)

first-circle `logs/plan-state.db` holds `m10-scoring-and-rewards` and `m11-scoring-and-rewards` as `pending`
(updated 15:04), but there is no `docs/rows/m10-*.json` or `docs/rows/m11-*.json`, and `docs/PLAN.json` does not list
them. The 19:44:30 fleet tick printed `view-lacks-row - docs/PLAN.json does not list pending row(s) the store holds`.
Left untouched (not created by this manager); a person should decide whether to add specs, rename them, or prune via `plan-state.ts sync --prune`.

## Q68 - first-circle m9b blocked: the scoring row's table replaces the flat-score assertions the weakening gate protects (measured 20:29)

`m9b-scoring-and-rewards` ran 20:29-20:39 and blocked with `the branch weakened its tests - 2 test assertions were
deleted`: `src/main.rs: 'assert_eq!(w.score, 250);'` and `'assert_eq!(w.score, 150);'`. The row spec asks to replace the
flat 150 air / 250 ground pay with a declared per-class score table in `src/scoring.rs` (four+ distinct values per side,
formation/accuracy/reserve bonuses), so those two assertions encode exactly the behaviour the row removes - the same
class as Q64 (first-circle m5c) and Q65 (lumen 0027). Blocked in the store so claim order moved on (next:
`m9-sun-disc-and-relics`); branch `plan/m9b-scoring-and-rewards` left untouched. A person must set the policy for rows
whose spec changes tested behaviour (name the replaceable assertions, pre-seed the new expected values on trunk, or
re-plan the row).
