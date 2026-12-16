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
