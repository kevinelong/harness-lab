# Questions - 2026-12-20

## Q72 - iimage PR #38 conflicts with trunk on the version bump that #37 already consumed (measured 2026-12-20 04:00)

PR #38 (`move-confirm-responsive-names-the-drawn-move-verb`, head `e1bc30ec`, `needs-human`) is
`CONFLICTING`/`DIRTY` against `origin/master` (`55dffa1`, containing merge `76863bd` of PR #37). Its body has both
`Gate result: exit 0` (`cargo test -- --test-threads=1`) and `Acceptance result: exit 0`
(`powershell -NoProfile -File scripts/move-confirm-responsive.ps1`); files are `Cargo.lock`, `Cargo.toml`,
`README.md`, `docs/evidence/move-confirm-responsive-names-the-drawn-move-verb.md`, `notes/...-worker.txt`,
`scripts/move-confirm-responsive.ps1` - no visibility, licence or AGENTS.md change.

Cause (measured with `git merge-tree --write-tree --name-only origin/master
origin/plan/move-confirm-responsive-names-the-drawn-move-verb`): both #37 and #38 were cut from `0.241.1` and the
driver wrote `0.241.1 -> 0.241.2` on each branch, so #38's
`0.241.2: The move-confirm responsiveness check names the Move row the picture menu draws` commit now replaces the
README Version line #37 landed at `76863bd`
(`Version 0.241.2 - The bump-subject gate expects the README's Version line to be the row's title`), and
`Cargo.toml`/`Cargo.lock` also carry the same version number.

Additionally, this cycle's steering push (`55dffa1`) carried the round's own `plan: bookkeeping (claim and turn
note)` commit (`3802faa`, already inside PR #38's branch) onto master as `619be81`, so the merge now also conflicts
add/add on `notes/2026-12-20-move-confirm-responsive-names-the-drawn-move-verb-worker.txt` (master 12 lines, branch
32 lines).

The manager did not merge, close or edit the branch (contract: a conflicting PR is reported, not merged). Left for
Kevin: rebase `plan/move-confirm-responsive-names-the-drawn-move-verb` onto master, drop the branch's duplicate
`0.241.2` bump commit (keeping the gate-script commit), resolve the note file by taking the branch's 32-line copy,
and let the landing write the next version (0.241.3 for a fix).
