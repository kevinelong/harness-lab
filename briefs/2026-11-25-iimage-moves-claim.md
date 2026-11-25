# Brief: iimage — the `moves` claim rule (the sibling of the split bug just fixed)

**Target repo:** `C:/Users/kevin/iimage` (private; origin `kevinelong/iimage`)
**Branch / worktree:** `agent/moves-claim` in `C:/Users/kevin/iimage-worktrees/moves-claim`
**Worker:** none started yet
**Prepared:** 2026-11-25 by the manager session

## Goal (one sentence)

Decide whether a `moves` entry can pool pictures that a later `split` carved out, and make that decision a test
rather than an inference.

## Context — why this, why now

The split/merge claim rule was fixed and pinned at 0.180.1: a split claims its pictures only when it came *after*
the merge that put them in the folder, and
`a_split_claims_pictures_only_when_it_came_after_the_merge` covers the four stamped cases plus the unstamped merge.
`docs/RESUME.md` names the open question explicitly, in "Still open here":

> The same question exists for `moves`: a move applies after merges and could pool pictures a later split carved
> out. Not reproduced, so not touched.

That is the whole job: it is unproven either way, and the correct outcome may be "no change, and here is the test
that says so".

## Change

1. Read `docs/DECISIONS-IN-SIDECARS.md`, `docs/CONCURRENCY.md` and the split-claim test named above, so the
   ordering rule you apply is the one already in force, not a new one.
2. Build a fixture in a temp dir: a folder whose store carries a merge, then a **split that came after** it, then a
   **move** that would pool the two pictures again. Mirror how the existing split test builds its fixture.
3. Run the real code path against it and record what happens — reproduce or refute. Write the finding down either
   way, with the log line that shows it (`log::capture` exists for this; see "How the log is captured without a
   race" in `docs/RESUME.md`).
4. If a move can pool pictures a later split carved out: fix it in the same place the split rule is applied, and
   show the new test failing before the fix and passing after, in both directions, as the split test does.
   If it cannot: add the test that proves it, and say so in the note.

## Acceptance — the only things that count as done

```
cd C:/Users/kevin/iimage
cargo test                            # expect at least 116 passed, 0 failed, 2 ignored
cargo clippy --all-targets -- -D warnings    # expect exit 0, no output
```

- A new test whose name states the rule, passing.
- If code changed: the same test fails when the fix is reverted (paste both runs into the note).
- `docs/RESUME.md` updated under "Still open here": the question is answered, and by what evidence.
- Version bumped per the project's own convention only if a behavioural change landed; a test-only, no-change
  outcome does not earn a bump.

## Non-goals

- Do not re-open the split rule itself; it is fixed and pinned at 0.180.1.
- No UI proof on the private desktop — `docs/RESUME.md` records that as a separate gap and it needs the app.
- Do not touch `scripts/split-regression.ps1` or its `-SplitOnly` guards; they predate the claim rule.
- No dependency upgrades, no reformatting, no unrelated clippy cleanups.

## Files you may touch

`src/**` (the store/claim path), `tests/**` or the module's `#[cfg(test)]` block, `docs/RESUME.md`,
and a new `docs/MOVES-CLAIM-2026-11-25.md` if the finding needs a page.

## Rules for this repo

- Per-turn: update `docs/RESUME.md` and **commit locally, then stop** — Text Crush rules do not apply here, but
  image work has had uncommitted trees before; commit every turn with measurements in the body.
- One writer per file. You own `docs/RESUME.md` while this brief is live; the manager will not touch it.
- Report back: the verdict (can or cannot), the test name, the two `cargo test` outputs, and the exact commands.
