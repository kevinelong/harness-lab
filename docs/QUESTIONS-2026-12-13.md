# Questions for Kevin - 2026-12-13

Each is a decision a manager cycle may not make. The cycle took the conservative choice beside every one and continued.

## 1. Does PR #23 merge on a hand-run acceptance, or does its row need an executable acceptance first?

iimage PR #23 (`plan/doc-counts-reads-a-total-from-any-binary-count`, `needs-human`) carries
`Gate result: exit 0` and `Acceptance result: not run (this row names no executable acceptance)`. The manager contract
requires both lines at exit 0, so it was left held.

Two shapes, one decision: (a) run the row's acceptance by hand on the branch and append the result to the body, then a
person merges; or (b) treat "this row names no executable acceptance" as a row-spec defect and re-queue the work with a
machine-runnable acceptance, closing #23 without merging. The body's own note says the driver refused because the change
touches the judge, which is a third reason the call is a person's.

## 2. The iimage lint gate is red on master and nothing pins the toolchain - is a pin part of the fix?

Measured 2026-12-13 at `0a298a0` in a clean tree: `cargo clippy --all-targets -- -D warnings` exits 101 with five
findings in `src/view.rs` and two in the file `build.rs` generates. iimage has **no `rust-toolchain` file**, and the
installed toolchain is rustc/clippy 1.96 (2026-05-25), so the lint set moves with `rustup update` and this red arrived
without a commit.

The queued row (`the-lint-gate-is-green-at-base-again`) fixes the seven findings. Whether iimage gains a pinned
toolchain is not that row's business and not a manager's call: a pin trades "the trunk can go red overnight" for "the
trunk needs a deliberate toolchain bump row". Conservative choice taken: no pin, the findings are fixed.

## 3. fc's six blocked rows: does `aa-1..aa-5` get its acceptance run, and does `c2-4` get its declaration widened?

- `aa-1..aa-5` were built on master on 2026-12-10 and are now `blocked` as worker reports: each needs its own
  acceptance run by a person before it is `done`. `aa-6` is `depends_on: aa-5`, so fc has nothing a worker can claim.
- `c2-4-register-the-export-guard` is blocked by the scope gate for
  `2 file(s) outside the declaration: spec\sdk\export-goldens.json, spec\sdk\export-test.mjs`.

The first is a person's measurement, not a manager's. The second is a question about what the row is: widening a row's
declared files after the fact is how the scope gate stops meaning anything, so it was left blocked rather than edited.
