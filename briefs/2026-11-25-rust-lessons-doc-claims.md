# Brief: rust_lessons — verify the release and the documents' own numbers

**Target repo:** `C:/Users/kevin/rust_lessons` (origin `kevinelong/rust-lessons-releases` carries the videos)
**Branch / worktree:** `agent/doc-claims-2026-11-25` in `C:/Users/kevin/rust_lessons-worktrees/doc-claims`
**Worker:** none started yet
**Prepared:** 2026-11-25 by the manager session

## Goal (one sentence)

Prove or disprove the four claims `CONTINUE-HERE.md` makes about its own state, using the checkers already in the
repo, and fix only what the checkers prove wrong.

## Context

`CONTINUE-HERE.md` states: tree clean, 168 tests (167 passing + 1 `#[ignore]`d), `v0.15.0` published with 43 assets
(21 MP4 + 21 SRT), and `python scripts/check_doc_counts.py` measuring every count the documents state against the
suite. Its "Next four actions" are mostly human (send for review, institutional access for two paywalled papers),
so the machine-checkable part is what a worker should take: **the numbers and the release**, not the prose.

The project's own trap list is the reason this is worth doing: a stale count in a document is the failure this
repo has corrected publicly before, and `check_doc_counts.py` exists so it cannot recur silently.

## Change

1. `git status` and `cargo test` — record the real numbers against the claimed 168/167.
2. `python scripts/check_doc_counts.py` — record pass/fail verbatim. If it fails, it names file and line: fix
   **the document**, never the checker, unless the checker's own logic is demonstrably wrong (then show both).
3. `gh release list --repo kevinelong/rust-lessons-releases | head -3` and
   `gh release view v0.15.0 --repo kevinelong/rust-lessons-releases --json assets -q '.assets | length'` —
   expect `v0.15.0` latest and **43** assets. If assets are missing, do **not** re-upload; report it.
4. Update `CONTINUE-HERE.md`'s state table with today's measured numbers (test count, release check date), and
   strike anything the checks contradict.

## Acceptance

```
cd C:/Users/kevin/rust_lessons
cargo test                                   # record exact passed/failed/ignored
python scripts/check_doc_counts.py            # expect exit 0
gh release view v0.15.0 --repo kevinelong/rust-lessons-releases --json assets -q '.assets | length'   # expect 43
```

- `CONTINUE-HERE.md` carries today's measured values, not the 2026-11-07 ones, and says when each was checked.
- If a count was stale, the commit message names the file and line that was wrong.

## Non-goals

- Do not send anything to `users.rust-lang.org` or to a past cohort; that is Kevin's action, listed as item 1 and
  it stays his.
- Do not re-read or re-cite the five sources; 0.19.0 closed that, and the two paywalled ones stay `skimmed`.
- Do not rebuild or re-upload the video batch (~14 min, 823 s measured) unless an asset is actually missing.
- No version bump: this is a claims audit, not a feature or a fix.

## Files you may touch

`CONTINUE-HERE.md`, and any document whose stated count `check_doc_counts.py` proves stale (it names them).

## Rules for this repo

- Commit per turn with the measured numbers in the body; push to `main` (this repo is private, pushes are safe).
- Report back: the four measured values, the exit status of each check, and anything the checks contradicted.
