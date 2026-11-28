# Brief - the driver bumps `version.py`, and refuses a branch that states it

**Goal:** `scripts/run-plan.ps1` treats `version.py` the way it treats `Cargo.toml`: a repository whose version lives in
`version.py` gets that version bumped on landing, and a branch that states the version itself is refused.

**Why, measured.** 2026-11-28, pointed at `C:/Users/kevin/ai_bench/zimage-scenes` - `version.py` holds
`VERSION = '0.3.0'` and its README says `**Version 0.3.0**` - the driver printed

    version: nothing to bump - this repository states no package version, so a merge carries its change and no number

That sentence is false about a real repository, and the rule it skips is Kevin's: a change carries the number it earns
(a bug fix ships the patch, a feature ships the minor with patch 0).

## What to build, in `scripts/run-plan.ps1` only

1. **Detection.** A tree has a package version if it has `Cargo.toml` (as today) **or** a `version.py` whose text matches
   `^VERSION\s*=\s*(['"])(\d+)\.(\d+)\.(\d+)\1\s*$` in multiline mode. Quote style is either `'` or `"`; keep the one
   the file already uses when writing.
2. **The bump** (`Write-MergedVersion`, which already writes `Cargo.toml` + `Cargo.lock` + the README's `Version x.y.z`
   line): for `version.py`, bump by the same kind (a `fix` entry -> patch, `feature` -> minor with patch reset, `none` ->
   nothing), write `VERSION = 'x.y.z'`, and update the README's line in BOTH shapes it already appears in here -
   `**Version x.y.z**` and ``Version x.y.z`` inside prose. Nothing else in `version.py` changes.
3. **The rollback.** `Undo-MergedVersion` restores the paths it is given; the new path must be in that list so a refused
   merge leaves the number exactly as it was.
4. **The refusal.** `Find-VersionEdits` decides whether a branch illegally stated the version. It must count `version.py`
   as one of those files, so a worker that edits it is refused with the same message shape as `Cargo.toml`, and the
   message names the file.
5. **The sentence.** Where the driver says a repository states no package version, it must only say it when neither
   `Cargo.toml` nor such a `version.py` exists. When `version.py` is the source, the line names it, e.g.
   `version: 0.3.0 -> 0.3.1 (kind fix (declared on the entry)), committed on version.py, README.md before the merge`.

## Acceptance

```
powershell -NoProfile -File scripts/gate-version-py.ps1     # must exit 0, 3 checks
powershell -NoProfile -File scripts/gates.ps1               # every gate that is not app-driven or awaiting its task
```

`gate-version-py.ps1` fails today 3 of 3: `version.py` stays `0.1.0`, the README does not follow it, and the
version-less sentence is printed. **Do not edit any gate** - if a gate is wrong, say so in your report with the line and
the measurement.

## Non-goals

- No `pyproject.toml`, `setup.py`, `package.json` or any other manifest: `version.py` is the one shape the next queue
  needs, and adding speculative formats is the same mistake as a fallback nobody asked for.
- Do not touch `Cargo.toml` handling, the worktree landing path, or the register/lock code.

## Windows notes

- PowerShell 5.1. No bash quoting in the script: no `|` inside argument strings (it truncates), and `$` re-expands unless
  written as a literal.
- The script must stay parseable: run the parser check before you call it done.

## When done

Commit on your branch with a message that carries the measurement, and stop.

**Branch:** `agent/version-py` **Tree:** `C:/Users/kevin/iimage-worktrees/wt-version-py`
