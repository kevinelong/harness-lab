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
4. **May a landing land without its version bump, and under someone else's number?** Measured 2026-12-03 17:06:38:
   iimage's `f4fb05f` changes only `scripts/run-plan.ps1` - `git show f4fb05f:Cargo.toml` is `0.213.1`, the same as its
   parent `7170915` - while its subject reads `0.212.1: A task tree that git worktree remove deregisters is cleared...`,
   a version neither commit carries; the bump to `0.213.2` then appeared uncommitted in `Cargo.toml`, `Cargo.lock` and
   the README at 17:07:41. The loop's own rule is one bump written once by the landing (`Write-MergedVersion`), and
   `AGENTS.md` forbids walking a version backwards, and both were bypassed because the landing was made by hand.
   Conservative choice taken: **recorded, not queued** - another writer held iimage's trunk for the whole window, so an
   uncommitted row file would make `test-plan-rows.ps1` red (85 of 88, cycle 3's measurement) and a committed one would
   race that landing's push. Designed for the next idle iimage cycle: `a-landing-names-the-version-it-carries`
   (fix, small), acceptance `powershell -NoProfile -File scripts/gate-version-claims.ps1` exits 0 with fixture cases -
   subject/Cargo.toml/README all `0.301.2` passes; subject `0.301.2` against a tree at `0.213.1` fails naming the sha and
   both numbers; the f4fb05f walk-back shape fails naming the parent; a subject with no version prefix is not judged.

5. **Is a misreporting signal a checker defect the manager may fix in place?** Measured 2026-12-03 17:19:
   `scripts/plan-status.ps1 -Repo C:\Users\kevin\fc` printed `driver alive: True` with pids 21584 and 9828 - both
   iimage's - while fc read `running 0` and had deleted its own `logs/run-plan.pid`; the processes section matches any
   `run-plan` command line with no repository term, so every repository's status reports the whole machine's drivers.
   The contract's step 2 covers "a block ... proven a CHECKER defect"; this is a false *signal*, not a block, and it
   needs a test rather than a one-line patch, so it was queued as iimage position 168
   (`the-status-command-names-only-its-own-repository`) instead of being edited during a live round. Question: should a
   proven false signal be patchable in place by the manager (with its fixture in the same commit), or always go through a
   row? Conservative choice taken: queued, not patched.
