# Evidence - openai-agents-python #7161/#7154/#7153/#7151/#7145 and openai-agents-js #3269/#3272/#3230/#3260: the day's fixes are handoff and session-boundary isolation (2026-12-31)

Task: `openai-agents-handoff-isolation-readback`.

## Change

Read-only readback. `tools/run-plan.ps1`, `tools/rounds.ps1` and the loop driver are not
changed. `tools/gate-openai-agents-handoff-isolation-readback.py` (the row's seeded gate) is
red before this file exists and green after it. The measurements are recorded from
`HARNESS-NEWS-2026-12-31.md` section 2.3 (outside the seven-item shortlist).

## Source finding - openai-agents-python (13 commits) + openai-agents-js (14 commits)

Release still **v0.30.0** (2026-12-24). The day's fixes are almost all **handoff and
session-boundary isolation**.

### openai-agents-python

- **#7161** (`2026-12-31T13:46Z`): *prevent sandbox handoffs from overwriting workspace
  snapshots*; preserves shared and resumed snapshot ownership; cleanup exceptions handled.
  JS counterpart **#3269** (`11:16Z`) *prevent remote snapshot collisions during handoffs*.
- **#7154** (`09:17Z`): *prevent declared handoffs from redirecting approvals and workspaces* -
  a handoff declaration could steer what the next agent is allowed to touch and where it
  writes.
- **#7153** (`11:09Z`): *preserve RunState ownership across default model updates*; JS
  **#3272** (`13:04Z`) rejects ambiguous RunState owners after a default-model update.
- **#7151** (`05:13Z`): *prevent stale inline compaction from hiding concurrent Session turns*;
  refreshes the Session recovery predecessor after a concurrent append. JS **#3230**
  (`2026-12-31T02:20Z`) *preserve overlapping session turns during inline compaction*; JS
  **#3267** refresh session history before the first resumed append.
- **#7145** (`2026-12-30T23:52Z`): *prevent resuming paused runs after a failed sandbox save*;
  preserves cancellation and process exits during sandbox cleanup. JS **#3260** same.
- **#7155** (`11:09Z`): *isolate converted messages for each input guardrail*; JS **#3268**
  same.
- **#7150** (`03:44Z`): rebind approval and enablement methods on copied function tools;
  JS **#3264** preserves the function tool receiver in `isEnabled`.
- **#7144**: reapply separately declared inputs under ephemeral sandbox directories.
- **#7149**: example - stop renewal recommendations when required reviews fail.

### openai-agents-js

**14 commits** alongside Python's **13 commits**. Named counterparts: **#3269** (#7161),
**#3272** (#7153), **#3230** and **#3267** (#7151), **#3260** (#7145), **#3268** (#7155),
**#3264** (#7150).

## Consequence - the delegation-failure shape for run-plan.ps1 and a future multi-agent loop

This is the **delegation-failure** shape our `run-plan.ps1` and a future **multi-agent** loop
will hit: a **handoff** deciding *whose workspace and which approvals* apply, and compaction
racing a **concurrent turn**.

- **A handoff must not decide approvals or workspace ownership.** #7154 and #7161 are one
  class: a handoff declaration steering what the next agent may touch and where it writes,
  and a sandbox handoff overwriting workspace snapshots. In our loop the handoff is the task
  row plus its declared `files` list; the claim/merge locks and the declared-file check exist
  so a worker cannot widen its own workspace or grant itself approvals. If a future
  multi-agent loop lets a subagent hand back a workspace path or a permission request, that
  request must be validated by the parent against the row's `files`, never trusted from the
  handoff.
- **State ownership across a model/config change must be explicit.** #7153/#3272: preserve
  RunState ownership across default model updates rather than letting an ambiguous owner
  resume. We have no RunState; the analogue is which session or worker owns a row after a
  role/model change.
- **Compaction must not hide a concurrent turn.** #7151/#3230/#3267: stale inline compaction
  hid turns another session had appended. Our state notes and the manager ledger are the
  things two writers can race on; the row's write discipline (one writer per file, merge
  lock) is the same guard.
- **A failed cleanup must not silently resume.** #7145/#3260: do not resume a paused run
  after a failed sandbox save. In our loop a failed release/cleanup must leave the row
  blocked, not resume.

**Applies here:** nothing in that report runs in our box - we use **no OpenAI SDK** (no
`openai-agents` package is installed or called anywhere in this repository); the row needs
no instrument and no dependency.

## Verification

- `python tools/gate-openai-agents-handoff-isolation-readback.py` exits 0 after this file is
  written (red at base because the file was missing).
- `python tools/check-docs.py --root .` exits 0.
- Claims are recorded from `HARNESS-NEWS-2026-12-31.md` section 2.3; no new measurement was
  run (read-only row, instrument: none).
