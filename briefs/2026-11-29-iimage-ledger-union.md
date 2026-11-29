# Brief - reproduce the ledger union's conflict, then make it union again

**Goal:** a fixture that fails the way `ai_bench/zimage-scenes` failed twice, and then a union that passes it.

## What is known (measured, do not re-derive)

`scripts/gate-ledger-union.ps1` **passes 3 of 3 today**. It was written to reproduce the failure and does not: it moves
origin's ledger under the branch (a row appended the way another round's merge does), and it also hand-edits master's
ledger with Python's `json.dumps` formatting, which is what my own commits wrote into that repository. Both together
merge cleanly, and both rows survive.

What actually happened, twice, on 2026-11-28 in `ai_bench/zimage-scenes`:

- `render-the-sequence`: 809 lines of `sequence.py` and 411 of tests merged clean; `git` reported
  `CONFLICT (content): Merge conflict in docs/PLAN.json`; the version bump was undone; the round blocked. The branch was
  cut before `environment-plates` landed, so its ledger copy lacked that row.
- `grade-per-shot`: 417 + 203 lines, same story, one round later.
- Both were landed by hand at ~5 minutes each, so the cost is established; the trigger is not.

Look at those two rounds' logs in `C:/Users/kevin/ai_bench/zimage-scenes/logs/` (`plan-20261128-072327-environment-plates.log`,
`plan-20261128-+-render-the-sequence.log`, `plan-20261128-+-grade-per-shot.log`) and the commits
`d5c7931` / `73beef9` / the two `merge plan/...` commits that landed by hand. The merge commit that failed was never
created, so what you have is the driver's log line and the state of the two sides.

## Order of work

1. **Reproduce first.** Add a scenario to `scripts/gate-ledger-union.ps1` (or a new fixture inside it) that FAILS on the
   current `run-plan.ps1`. Show the failure's check name and the actual output. If you cannot reproduce it after a
   reasonable attempt, say so in your report with what you tried - that is a result, not a failure, and it means the
   union is not the cause and something else is.
2. **Only then fix.** The union's job is: master's ledger wins every row it already has; the branch's own row is applied
   from the branch's record; every other entry byte-identical; the result proved before it is written.

## Constraints

- `scripts/run-plan.ps1` is yours in this worktree; nobody else is editing it.
- Do not edit any working gate (`gate-*.ps1` are the acceptance for other work). `gate-ledger-union.ps1` is the one you
  may extend - it is the fixture for this task.
- `powershell -NoProfile -File scripts/gates.ps1` must stay green (app-driven gates are skipped automatically).
- Windows PowerShell 5.1: no bash quoting in the script, and run the parser check before you call it done.

## Acceptance

```
powershell -NoProfile -File scripts/gate-ledger-union.ps1   # exit 0, with a scenario that failed before your change
powershell -NoProfile -File scripts/gates.ps1               # unchanged greens
```

Record the reproduced failure in the commit message: the check name, the two sides' ledgers, and the line git pointed at.

**Branch:** `agent/union` **Tree:** `C:/Users/kevin/iimage-worktrees/wt-union`
