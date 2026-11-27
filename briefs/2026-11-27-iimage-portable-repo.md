# Brief: `iimage` — drive a repository that is not Rust

**Target repo:** `C:/Users/kevin/iimage`
**Branch / worktree:** `agent/portable` in `C:/Users/kevin/iimage-worktrees/portable`, from `origin/master`
**Prepared:** 2026-11-27 by the manager, with its acceptance gate already committed

## Goal (one sentence)

`scripts/run-plan.ps1` takes `-Test "<command>"` to run in the task tree instead of `cargo test`, and a repository with no
`Cargo.toml` is merged without a version bump instead of being refused.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-portable-repo.ps1
```

**Exit 0 is done.** It fails today with **4 of 7 checks**:

```
FAIL  it does not complain about cargo        claim kept 3 field(s): every acceptance, title and note in the ledger is byte-identical
FAIL  the task reached the trunk              fixture
FAIL  its evidence landed                     docs/evidence/python-task.md is not on master
FAIL  the ledger records it done              status is not done
```

Note the shape of the failure: the loop **exits 0 while doing nothing**. Silent success on a repository it cannot test is
worse than a refusal, so the gate asserts the effect — trunk, evidence, ledger — and not the exit code.

## Why

Four of the six ledgers on this machine are not Rust: `zimage-web` has `requirements.txt`, `fc` has `package.json`, and two
`zimage` trees have no build file at all. The loop hardcodes `cargo test` for the branch check and a `Cargo.toml` bump for
the version, so those queues cannot be driven at all — whatever the guards say.

## Change

1. **`-Test`**: default `cargo test`, so nothing Rust changes. Whatever is passed runs in the task tree, and its exit code
   is the branch's verdict exactly as `cargo test`'s is today. It must survive paths with spaces and quote its own output
   tail into the block message the way the current check does.
2. **Version surface**: when the repository has no `Cargo.toml`, there is nothing to bump. The driver must say so (one
   line), skip the bump, and merge — not refuse. When there *is* a `Cargo.toml`, the existing rule stands untouched,
   including the README's `Version` line and `Cargo.lock`.
3. **No silent success**: if the loop cannot test a repository, or cannot find the ledger fields a task needs, it says so
   and exits non-zero. The baseline's `claim kept 3 field(s)` with exit 0 is the behaviour to remove.

## Non-goals

- Do not edit any gate, or the guard scripts in `agent-plan-loop`.
- Do not port the ledger lock, the per-task tree layout or the claim/scope/evidence rules again — they are in and gated.
- Do not add language detection: an explicit `-Test` keeps the decision with the person running it.

## Files you may touch

`scripts/run-plan.ps1`, and a note: `docs/PORTABLE-2026-11-27.md`.

## Rules

- Work only in this worktree on branch `agent/portable`; commit locally and stop.
- Report: the gate before and after (7 checks), that `gate-port-claims-scope`, `doc-counts`, `gate-mode-help` and
  `gate-usage-flags` stay green, and what a Python or Node queue now needs in its `docs/PLAN.json` to be driven.
