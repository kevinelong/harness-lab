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

## Q70 resolved - the three dirty `main` trees were cleaned by the owner at 10:03 (measured 2026-12-20 10:15)

`harness-manager-android` committed `WireTest.kt` (`5d1c4ab` 10:03:06), `15ball-scoresheet` gitignored `bin/` and
`server/tmp-fixture/` (`74fb35e` 10:03:30), `musictag-lab` gitignored raw scanner dumps and fixed `apply_genre.py`
(`4172d65`, `7a14121` 10:03:21). All three trees show `git status --short` empty; preflight with declared `-Main main`
returns released for android `qr-pairing-payload-parser` and 15ball `current-winner-after-resubmit`. The musictag-lab
round `ingest-by-album-artist` was claimed at 10:14:14 and is running.

## Q73 - harness-manager-android main carries a landed branch this loop never recorded, with a 0.1.5 patch bump on a feature row (measured 2026-12-20 11:19)

At 11:17:17-11:17:28 `C:\Users\kevin\harness-manager-android` `main` gained merge `3679c11` (`Merge branch
'plan/qr-pairing-payload-parser'`) and commit `f9741cb` (`0.1.5: QR pairing payload parser lands on main`, README +
`app/build.gradle.kts` 0.1.4 -> 0.1.5, versionCode 4 -> 5), pushed to origin. No driver log, `runs.log` entry, or live
process wrote it; the 10:44 round had blocked at 10:51:39 on the bare-gradle worktree gate and left row
`qr-pairing-payload-parser` blocked. The manager recorded the row done at `f9741cb` after measuring acceptance
`python tools/gate-qr-pairing.py` PASS on that trunk. Question for Kevin: was the merge+bump yours (and is 0.1.5 the
intended number for a `kind: feature` row - the version rule says minor, i.e. 0.2.0 - or should the class of
unrecorded merges be treated as a checker gap)?
