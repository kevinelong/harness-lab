# Brief: `iimage` — let the loop hand a worker an existing transcript

**Target repo:** `C:/Users/kevin/iimage`
**Branch / worktree:** `agent/resume-worker` in `C:/Users/kevin/iimage-worktrees/resume-worker`, from `origin/master`
**Prepared:** 2026-11-27 by the manager, with its acceptance gate already committed

## Goal (one sentence)

`scripts/run-plan.ps1 -Resume <id-or-path>` spawns the task's session with `--session-dir <stable dir> --resume <value>`
and the brief as the prompt, so a retry can continue where the last attempt stopped.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-resume-worker.ps1
```

**Exit 0 is done.** It fails today with **2 of 8 checks**:

```
FAIL  the session was invoked with --resume
      --cwd "...\trees\one-task" --thinking high @"...\brief-one-task-....md"
FAIL  the session was pointed at a session directory
```

The other six pass — including the half that uses the real `omp`, which proves
`omp -p --session-dir <dir> --resume <path> "<prompt>"` carries context.

## Change

1. **`-Resume <value>`** (id prefix, path, or `newest`): the spawn line becomes
   `--cwd <tree> --thinking high --session-dir <dir> --resume <value> @<brief>`. Without the switch, nothing changes.
2. **A stable session directory** per task, `<Repo>\.git\plan-sessions\<task-id>\` — the task tree is deleted after a
   merge, and sessions are keyed by working directory, so a retry must not depend on the tree still existing.
3. **Refuse a resume that cannot resolve**: an id/path that names no session is an environment problem. Stop, name it,
   start nothing — the same shape as a missing claim guard.
4. **Never resume across tasks**: the value is used for the task being started, and the loop says out loud which session
   it resumed and how big it is.

## Non-goals

- Do not edit any gate, or the guard scripts in `agent-plan-loop`.
- Do not change the default: a fresh session stays the default for every dispatch.
- Do not add a size cap or a pruning policy this round — print the size and let a person decide. (Recorded in the note as
  the follow-up, with the numbers that make it matter: an 848k-token session whose spend was 55 % re-reading itself.)
- Do not resume a session whose transcript belongs to another repository.

## Files you may touch

`scripts/run-plan.ps1`, and a note: `docs/RESUME-WORKER-2026-11-27.md`.

## Rules

- Work only in this worktree on branch `agent/resume-worker`; commit locally and stop.
- Report: the gate before and after (8 checks), that `gate-serialised-suite`, `gate-port-claims-scope`, `doc-counts`,
  `gate-mode-help` and `gate-usage-flags` stay green, and how a person is supposed to know which session to resume.
