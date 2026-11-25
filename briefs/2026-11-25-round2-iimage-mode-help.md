# Brief: iimage — `--help <mode>` answers for that mode

**Target repo:** `C:/Users/kevin/iimage` (private)
**Branch / worktree:** `agent/mode-help` in `C:/Users/kevin/iimage-worktrees/mode-help`, cut from `origin/master`
**Prepared:** 2026-11-25 by the manager, with its acceptance gate already committed (`5888a85`)

## Goal (one sentence)

`iimage --help --split-names` (and every other advertised mode) prints that mode's own help instead of repeating the
general usage, while `iimage --help` alone still prints the whole thing.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-mode-help.ps1
```

**Exit 0 is done.** Then, once, because this task changes code:

```
powershell -NoProfile -File scripts/test.ps1
```

The gate is committed and fails today, quantified: every mode prints the general usage, **1081 characters against
1081**, so **8 of its 18 checks** fail (corrected 2026-11-25 - the brief first said fifteen, and the worker counted the
lines: build and plain `--help` make two, then four checks over four modes make sixteen). Run it first and see that.

## Context

`docs/RESUME.md`, "Still open here", second bullet: *"`--help` is not page-by-mode help (`iimage --help --split-names`
prints the general usage); nothing asks for it."* Today `cli::early_answer` looks only at the *first* argument, so
`--help --split-names` is `Early::Help` and the rest is ignored. `USAGE` already lists every mode, and its own doc
comment says `cli_tests` fails when the text and the modes disagree — so the modes are known in one place.

## Change

1. Run the gate. Record that it fails and why (the two numbers above).
2. Make the early answer aware of a mode argument: `--help <mode>` (and `-h <mode>`) answers with text for that mode.
   Keep the existing shape — the app name and version line, a blank line, then the block — and keep every mode's page
   naming its own flag, because the gate asserts it.
3. A mode with no page yet must still answer something sane rather than panic or fall back silently to silence; the
   gate only covers the four advertised modes, so decide the fallback and test it.
4. Extend `cli_tests` with the new behaviour, in the module's existing style (it already asserts both the answer and the
   text it produces).
5. Re-run the gate until exit 0, then `scripts/test.ps1`.

## Non-goals

- **Do not edit `scripts/gate-mode-help.ps1`.** It is the acceptance criterion. If an assertion is wrong, stop and say
  which and why.
- **Do not touch `README.md` or `docs/RESUME.md`** — another worker owns both this round. Write your note in
  `docs/MODE-HELP-2026-11-25.md` instead, and the manager folds it into `RESUME.md` at merge.
- **No version bump in this branch.** The README's `Version` line and history belong to the other worker; the manager
  applies the minor bump (new help pages are new surface) at merge, in one commit, with the README edit.
- Do not change the gallery, the render modes, or `USAGE`'s existing lines beyond what the pages need.

## Files you may touch

`src/cli.rs` (including its `#[cfg(test)]` module), `src/process.rs` (**the call site only** - see below) and
`docs/MODE-HELP-2026-11-25.md`.

**Amendment, 2026-11-25, after the brief was read:** the first version of this list omitted `src/process.rs`, which made
the task unsatisfiable - `early_answer` is only ever called from `process.rs:59` as
`args.get(1).and_then(|arg| early_answer(arg))`, so the second argument never reaches `cli.rs` and no `cli.rs`-only change
can see the mode. Changing that one line to pass the mode through is **in scope**. Anything else in `process.rs` is not:
do not restructure the dispatch, do not touch `stray_flag`, and keep the diff to the early-answer call. Say so in the
commit body, so the deviation from the original list is on the record.

## Rules

- Work only in this worktree on branch `agent/mode-help`; commit locally and stop. The manager merges — last round a
  worker's push was rejected for a 39-commit-stale base, and that check belongs to whoever merges.
- Report back: the gate's output before and after, the `scripts/test.ps1` result, the commit sha, and the fallback you
  chose for a mode with no page.
