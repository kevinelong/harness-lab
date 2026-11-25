# Brief: iimage — the short forms `-V` and `-h` are documented

**Target repo:** `C:/Users/kevin/iimage` (private)
**Branch / worktree:** `agent/usage-flags` in `C:/Users/kevin/iimage-worktrees/usage-flags`, cut from `origin/master`
**Prepared:** 2026-11-25 by the manager, with its acceptance gate already committed (`c15399b`)

## Goal (one sentence)

Make `docs/RESUME.md`'s open item true: the README's Run section documents `-V` and `-h`, and both keep behaving
exactly as `--version` and `--help` do.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-usage-flags.ps1
```

**Exit 0 is done. Anything else is not done.** The gate is committed at `c15399b` and it fails today on exactly two
of its ten checks:

```
FAIL  README Run documents -V  no standalone -V in the Run section
FAIL  README Run documents -h  no standalone -h in the Run section
```

Run it before you change anything, so you see the failure you are fixing, and again at the end.

## Context

`docs/RESUME.md`, "Still open here", first bullet: *"The short forms `-V` and `-h` are answered but not documented in
the README; `USAGE` lists the long ones."* `src/cli.rs` already maps both pairs to the same `Early` answer, so the
behaviour is right and only the documentation is missing — which is why the gate asserts both: the docs **and** that the
short forms still equal the long ones.

## Change

1. Run the gate. Record the two failures.
2. Edit the README's `## Run` section so a reader learns the pair. Keep it in the section's voice: it is prose plus a
   short code block, and the existing text already explains `cargo run --release`. One or two lines naming
   `--version`/`-V` and `--help`/`-h` is enough; do not add a table to a section that has none.
3. Re-run the gate until it exits 0.
4. Also run `powershell -NoProfile -File scripts/test.ps1` once — the gate builds `target\debug`, the test script is the
   repo's own way to run the suite and clean up after it. If the suite was already green, it stays green; nothing in this
   task touches code.

## Version

**No bump.** Documentation that catches up with existing behaviour is not a bug fix and not a feature, and the README's
`Version` line is asserted against `Cargo.toml` by `version::tests`, so leaving both alone keeps that test honest.

## Non-goals

- Do not change `src/cli.rs`: the mapping is already correct and `cli_tests` pins it.
- **Do not edit `scripts/gate-usage-flags.ps1`.** It is the acceptance criterion, not part of the work. If you believe an
  assertion in it is wrong, stop and say which one and why.
- Do not document `-V`/`-h` anywhere else (the version history, `docs/`, `USAGE`) — the open item is the README's Run
  section, and `USAGE` naming the long forms is what that text is for.
- Do not reformat the README, and do not touch the image pipeline.

## Files you may touch

`README.md` (the `## Run` section) and `docs/RESUME.md` (close the bullet, saying when and by what evidence).

## Rules

- Work only in this worktree on branch `agent/usage-flags`; commit locally and stop. The manager merges, because last
  round a worker's push was rejected for a 39-commit-stale base and that check belongs to whoever merges.
- One writer per file: you own `README.md` and `docs/RESUME.md` while this brief is live.
- Report back: the gate's output before and after, the commit sha, and whether `scripts/test.ps1` was green.
