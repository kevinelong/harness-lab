# Brief - a session that has committed and gone quiet ends the round

**Goal:** the loop stops waiting for a session process that has clearly finished its work, and says so in one line.

## What is measured

`scripts/gate-quiet-session.ps1` fails today: its stub does the work, commits it, marks its row done - and then sleeps
300 s. **The driver waited 305 s.** One of two real checks fails (`it ends on quiescence, not on the clock`), and the
third (`it says the session was ended for being quiet`) is the line your change must print.

Two real rounds paid for this:

- `reference-conditioning-per-character` (zimage-scenes): committed its finding at **11:59**, the loop held the round until
  the **240-minute budget expired at 15:29** - 3 h 03 m of an idle session.
- the board carrier: work committed at ~**15:40**, loop still holding at **17:41** when I stopped it by hand.

The driver waits for the child process to exit (`Invoke-Task`/the session call) and has no notion of "this session is
finished but has not exited".

## What to build, in `scripts/run-plan.ps1`

1. A **`-QuietMinutes`** parameter (default **5**), announced once per round when it is not the default.
2. While the session is running, poll the evidence that work is happening - the task tree's content hashes or the newest
   mtime - no more than once every 20-30 s. If the tree has a clean status (nothing uncommitted) **and** no file under it
   has changed for `-QuietMinutes`, end the session and continue the round normally.
3. **Say it**, in the log and on stdout, with a line that mentions the session and the quiet window, e.g.
   `session: ended after 5 quiet minute(s) - the tree is clean and nothing has been written` (the gate only requires a
   line that mentions `quiet`/`quiescen` and is not the task id).
4. A session that **exits on its own** keeps today's behaviour exactly: nothing is skipped, and its exit code still
   decides what the round does next.

## Constraints

- Files: `scripts/run-plan.ps1` only. Another worker is editing a different region of this file in another worktree; keep
  your change local to the session call and its helpers so a rebase is trivial.
- Do not edit any `scripts/gate-*.ps1`.
- `powershell -NoProfile -File scripts/gates.ps1` must stay green (gate-quiet-session is awaiting its task, so it is
  skipped by the sweep).
- Windows PowerShell 5.1; parse-check before you call it done.

## Acceptance

```
powershell -NoProfile -File scripts/gate-quiet-session.ps1   # exit 0, and it returns well under 150 s
powershell -NoProfile -File scripts/gates.ps1                # unchanged greens
```

Report the elapsed seconds the gate measured.

**Branch:** `agent/quiet` **Tree:** `C:/Users/kevin/iimage-worktrees/wt-quiet`
