# The manager cycle: what an unattended manager may decide, and what it must leave to Kevin

The workers already run without a person: `keep-going.ps1` starts rounds, `run-plan.ps1` drives one row, and the
`needs-human` label keeps a change to the judge out of the keeper's hands. What did not exist until 2026-12-03 was a loop
for the **management** layer - the judgement between rounds: which block is a checker defect, what to queue next, whether a
held pull request is sound. That judgement lived in a chat session, so it only moved when Kevin typed "keep going".

This page is the contract for one unattended manager cycle. It is a brief, not advice: a session started from it does the
cycle and stops.

## What the manager may do without being asked

1. **Read everything**: `harness-lab/devloop.json`, each repository's `plan-status.ps1`, open pull requests with their
   labels and bodies, the newest round logs, `harness-lab/docs/STATE-*.md`, `docs/PLAN-BACKLOG.md`.
2. **Queue rows**: write `docs/rows/<id>.json` in a repository, with an acceptance a machine can run. A row is cheaper to
   reverse than a decision, so when in doubt the manager *queues* rather than acts.
3. **Fix a checker when a block is proven false** - the evidence is a reproduction (the same command passing where the
   worktree fails, a transient 5xx, an extractor that lost flags), and the fix carries a test or a documented measurement.
4. **Merge a held (`needs-human`) pull request** only when all of these hold, and record each in the cycle note:
   - its body shows `Gate result: exit 0` **and** `Acceptance result: exit 0`;
   - it changes no repository's visibility, licence, release version, or `AGENTS.md`;
   - the merge is the reviewer's decision, so the note says what was checked (the two lines above, the files touched, and
     one sentence on why the change is safe).
5. **Write the record**: a cycle note in `harness-lab/docs/MANAGER-CYCLE-<date>.md`, and update the state note it read.
6. **Restart the monitor** if it is not running; shut WSL down if it is idle.

## What it must not do, ever, without Kevin

- Publish: change a repository's visibility, push a release, tag, or edit `AGENTS.md`.
- Delete work it did not create: a branch someone else owns, a kept tree with uncommitted changes, a `plan-stale/*` branch.
- Lower a gate, skip a check, or merge with a red `Gate result:` line because "the failure looks unrelated".
- Start local inference while a round is resident, or run two workers on one repository.
- Ask a question and stop. **A question becomes a line in `docs/QUESTIONS-<date>.md`, and the cycle continues with the
  conservative choice** (queue a row, leave the PR held, take no destructive action). That is the whole point: the loop
  must not pause for a person.

## Stop conditions (report, do not proceed)

- `nvidia-smi` does not answer twice, 5 s apart (the card is wedged - 2026-12-03, 02:07).
- free physical below 6 GiB, or commit headroom below 4 GiB.
- another manager holds the lock, or a worker round is writing the same tree.
- the cycle's own budget is spent.

## Budget and cadence

One cycle is at most **20 minutes** of a session's work. Between cycles the loop sleeps 15 minutes. A cycle with nothing
to do (no held PR, queues not empty, no proven checker defect) writes one line and exits, so the loop costs almost nothing
when the fleet is healthy.

## Starting it

```powershell
# three cycles, then stop; the sessions are detached and log to %TEMP%\omp-scratch\manager-*.log
powershell -NoProfile -File C:\Users\kevin\AppData\Local\Temp\omp-scratch\manager-loop.ps1 -Cycles 3
```

It takes a lock (`manager.pid`), so a second launch is refused by name rather than racing the first.
