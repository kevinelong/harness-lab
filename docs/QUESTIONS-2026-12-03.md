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
3. **May a gate be run beside a round in the same checkout?** Measured 2026-12-03 17:00: two `node tools/checks.mjs
   --strict` runs in fc collided (`EADDRINUSE` 8095 and 8097, `401 not signed in` because both servers shared
   `apid/data`), so a person's proof run is invalid while the driver's own gate is live. Conservative choice taken:
   the collided run was recorded as invalid, not green (`docs/MANAGER-CYCLE-2026-12-03.md`, cycle 2). Options: give the
   gate ephemeral ports and a per-run data dir, or take the same named-desk mutex the benches take - the second is
   cheaper and matches `Global\iimage-plan-benches`.
