# Questions for Kevin, 2026-12-03

A line here is a question the unattended manager did not stop for; each carries the conservative choice it took instead
(`docs/MANAGER-CYCLE.md`).

1. **Where does a fleet-runner defect go?** `harness-lab/tools/rounds.ps1` can return while its driver's worker lives -
   measured 2026-12-03 10:52, two driver pids (60700, 55292) on iimage, one repository, duplicate stopped by hand
   (`docs/STATE-2026-12-03.md`, failure catalogue). It lives in a repository no plan queue covers, so no row can carry
   it, and the manager cycle may not edit the runner while a round is live. Conservative choice taken: not touched,
   recorded here. Options: a row in iimage whose branch edits `harness-lab/tools/rounds.ps1` (wrong repo for an
   acceptance), a small `plan-*` queue for `harness-lab` itself, or a hand fix by Kevin.
2. **Does a test-gap row count as a row?** Position 163 is queued as a `fix` whose product is a test for behaviour that
   is already right (the sweep filed no behaviour row for it). If the loop's version rule should not bump a patch for a
   proof-only change, say so and the row moves to a different shape.
