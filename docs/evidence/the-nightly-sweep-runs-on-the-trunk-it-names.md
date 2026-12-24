# Evidence: the-nightly-sweep-runs-on-the-trunk-it-names

## Gate before the change (2026-12-24 03:44)

`python tools/gate-nightly-stale-trunk.py` -> exit 1, 0/5:

```
FAIL  behind: nightly exits 0 after fast-forwarding the tree :: exit=1 out=2026-12-24T03:44:42 behind: sweep FAIL in 0s exit 1
FAIL  behind: the tree now carries the upstream marker :: marker='old'
FAIL  behind: nightly log names the fast-forward :: log='2026-12-24T03:44:42 behind: sweep FAIL in 0s exit 1\n    \n'
FAIL  locked: the sweep never runs on the stale tree :: out='2026-12-24T03:44:43 locked: sweep FAIL in 0s exit 1\nnightly: 1 failed - locked sweep\n'
FAIL  locked: skipped by name in the summary and the log :: out=...
```

Both fixture sweeps ran on stale trees: `behind` did not see the upstream `marker.txt` (`fresh`), and `locked` was swept
despite its local commit.

## What changed

`tools/nightly.ps1` now runs a trunk preflight before either sweep kind:

- `Get-TrunkState` fetches the branch's remote and classifies the tree against `@{u}` with full-output git reads
  (`Invoke-GitRead`): `behind` (HEAD is an ancestor of upstream), `ahead`, `current`, `skip` (diverged / fetch failed),
  `detached`, `nousp`, `nogit`.
- `Invoke-TrunkUpdate` fast-forwards a `behind` tree with `git merge --ff-only @{u}` and writes
  `<stamp> <name>: fast-forward <branch> <old> -> <new> from <upstream>` to the project's `logs/nightly.log` and the
  summary. A tree it cannot fast-forward writes `<stamp> <name>: skipped - cannot fast-forward ...; sweep not run` to
  both and skips both sweep kinds. Up-to-date, ahead, non-git and no-upstream trees sweep as before.

Measured pitfall in the implementation: `git ... | Select-Object -First 1` kills the native process and leaves
`$LASTEXITCODE = -1` (in PowerShell, verified on a temp fixture 2026-12-24 03:45, where `rev-parse` printed `true`
yet `$LASTEXITCODE` was -1), so the first version classified every repository as `nogit` and the gate stayed 0/5.
`Invoke-GitRead` collects the full output instead.

## Gate after the change (2026-12-24 03:46)

`python tools/gate-nightly-stale-trunk.py` -> exit 0:

```
ok   behind: nightly exits 0 after fast-forwarding the tree
ok   behind: the tree now carries the upstream marker
ok   behind: nightly log names the fast-forward
ok   locked: the sweep never runs on the stale tree
ok   locked: skipped by name in the summary and the log
5/5 checks passed
```

`tools/nightly.ps1` parses with no PowerShell parser errors. The informational lines (`fast-forward ...`,
`skipped - cannot fast-forward ...`) do not match `tools/manager.py`'s `_NIGHTLY_SUMMARY_RE` (which requires a
`PASS|FAIL` verdict), so nightly triage records are unchanged.
