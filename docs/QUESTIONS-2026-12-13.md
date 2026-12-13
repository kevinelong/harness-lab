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

## 4. Does the engine get a ledger, so a verdict defect can be queued like any other row?

Measured 2026-12-13 11:20 by the cycle that found it: `C:\Users\kevin\plan-loop\scripts\run-plan.ps1:3918` records a red
acceptance as `acceptance fails on the branch: <command>` - the command, never the failing line, and never compared with
the base. iimage's one blocked row is the proof: its acceptance (`scripts/isolated.ps1 -SplitOnly`, whose first stage is
`cargo clippy -D warnings`) exits 101 at master `516dbf2` for seven findings in `src\view.rs`, so the block describes a
base failure as a branch failure and the row's own work was never judged.

Two shapes, one decision:

- (a) Give the engine a ledger - `docs/rows` plus a store - so the fix is a row like any other, runnable by the same
  loop. Cost, measured in the same read: `scripts/gates.ps1:131` tests for `docs\rows` or `docs\PLAN.json` and turns
  `SKIP plan-state check - no ledger in ...` into a check that must pass on **every** engine gate run, and a row is only
  claimable once plan-loop is in `devloop.json`, which puts the fleet's own tooling behind the fleet's rotation.
- (b) Leave the engine ledger-free and land the fix by hand as an engine commit with its case in
  `test-plan-dispatch.ps1` (676 checks today), the shape 0.2.0 took.

Conservative choice taken: neither, this cycle - it queued nothing and wrote the finding here and in
`docs/MANAGER-CYCLE-2026-12-13.md`. The defect is real and will mislabel the next red-trunk block in any repository.

## 5. The test-weakening detector blocks a green branch - does the manager land the engine fix, or does plan-loop get a ledger first?

Measured 2026-12-13 11:20-11:35 by this cycle: iimage round `the-lint-gate-is-green-at-base-again` finished **green on
its own acceptance** at `2232e80` - `cargo clippy --all-targets -- -D warnings` exit 0 (was 101, seven errors) and
`scripts/isolated.ps1 -SplitOnly` exit 0, 12/12 checks - and was recorded blocked because
`plan-loop/scripts/plan-dispatch.ps1:749` treats an assertion that moved to a `const _: () = assert!(…)` as a deleted
assertion: it collects removed lines matching `(?i)assert` and never asks whether the same text is on an added line.
The diff is one line, in and out, with the assertion text identical.

The fix is three lines plus a case in `test-plan-dispatch.ps1` (676 checks, ~350 s). What is not decided:

- (a) the manager lands it as an engine commit with its case, in a cycle whose budget covers the suite (the shape 0.2.0
  took), or
- (b) plan-loop gets a ledger and the fix is a row (§4), or
- (c) the lint branch is merged by hand at `2232e80` and the detector bug is recorded but not fixed, in which case every
  future `const`-form assertion blocks its round the same way.

Conservative choice taken this cycle: **(c)'s record, none of its actions** - nothing merged, nothing edited in the
engine, the branch left intact as the evidence, the detector's fix named here and in
`docs/MANAGER-CYCLE-2026-12-13.md` with its exact line.
