# Manager cycle, 2026-12-14 16:29 (date file >60 KB; part16)

Brief: `logs/manager-brief-20261214-162948.md`. Contract, LOOP-MANAGEMENT, part15 and STATE tail read.

## Measured
- Held PRs: first-circle **#1** `needs-human` `CONFLICTING` (0.4.0 -> 0.5.0, Q31); lumen **#1/#2** unlabelled
  `CONFLICTING` (0.63.0 -> 0.64.0, Q34). Nothing mergeable; report only.
- Stop conditions clear: free physical 25.52 GiB, commit headroom ~27.1 GiB (28457716 KB); GPU 8655/12227 MiB
  (desktop). `logs/manager.pid` = this cycle (65304). No live round: `logs/fleet-round.lock` (33440) was stale from
  the 16:22 round which ended 16:29:54.
- `plan-status`: harness-lab `pending 16 | running 0 | done 33 | blocked 0`; lumen `pending 11 | blocked 4`
  (0006/0007 PR-await, 0015/0018 prose, Q49); fc `pending 0 | blocked 2` (Q51 + aa-6 prose); local-llm-lab
  `pending 4 | blocked 2` (Q50/Q21, tree dirty with 4 untracked items refuses every round).
- harness-lab 16:22 round landed `the-loop-transformer-costs-latency` (4d103b7, master smoke exit 0 1.3 s,
  tests_ok=True) but `rounds.ps1` then reported `the runner threw - Cannot process the XML from the 'Error' stream
  of powershell.exe: Unexpected end of file while parsing Name has occurred. Line 1, position 12287` and round exit 1.
  The same happened at 16:15 (position 12292). A successful round was counted failed in the fleet log.
- `the-overnight-loop-uses-the-hand-pinned-project` is refused every round by its older kept tree
  `C:\Users\kevin\harness-lab-work\the-overnight-loop-uses-the-hand-pinned-project` holding uncommitted work
  (` M tools/overnight.ps1; ?? tools/test-overnight.ps1`); driver releases it pending and passes over it. Left for a
  person (work not created by this cycle).

## Checker defect fixed: harness-lab `tools/rounds.ps1` (Q53)
- Cause: the nested runner was launched with `& powershell ... -EncodedCommand ... 2>&1 | ...`. PowerShell 5.1's
  native-command pipeline parses a redirected child CLIXML error stream; when it exceeds ~12 KB it fails with
  "Cannot process the XML from the 'Error' stream ... Unexpected end of file", throwing at the end of every round
  even after the row landed and the master smoke passed.
- Fix: launch the child with `System.Diagnostics.Process` (`RedirectStandardOutput/Error`, async `ReadToEndAsync`),
  stream stdout lines as before, discard CLIXML stderr (log non-CLIXML stderr as `[stderr] ...`), use `ExitCode`.
- Test: `tools/test-rounds.ps1` case 5 writes 13 KB of malformed CLIXML to the stub runner's stderr; rounds.ps1 must
  report `ran - fixture: round finished, exit 0`. Run: `powershell -NoProfile -File tools/test-rounds.ps1` ->
  `test-rounds: PASS` (8.4 s), all 5 cases.

## Decisions
- No merge (all held/open PRs CONFLICTING, Q31/Q34); no row queued or blocked beyond nothing: all blocked rows real,
  no head-row bounce beyond the known kept-tree refusal; no checker-defect repairs left.
- Nothing started, restarted, published, deleted or steered; overnight loop not relaunched.

## Outcome
- Commit of `tools/rounds.ps1`, `tools/test-rounds.ps1`, Q53, this note and STATE section; pushed to origin master.
