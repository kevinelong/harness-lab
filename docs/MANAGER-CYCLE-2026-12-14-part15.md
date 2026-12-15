# Manager cycle, 2026-12-14 16:00 (date file >60 KB; part15)

Brief: `logs/manager-brief-20261214-155941.md`. Contract, LOOP-MANAGEMENT, part14 and STATE tail read.

## Measured
- Held PRs: first-circle **#1** `needs-human` `CONFLICTING` (0.4.0 -> 0.5.0, Q31); lumen **#1/#2** unlabelled (gh
  reported `UNKNOWN` this pass; prior passes `CONFLICTING`, Q34). Nothing mergeable; report only.
- Stop conditions clear: free physical 39.47 GiB, commit headroom 34.48 GiB; GPU 2429/12227 MiB. `logs/manager.pid`
  = this cycle (67328). `logs/fleet-round.lock` = 52612, live `fleet-round.ps1 -Only harness-lab` started 15:55:35,
  harness-lab round live on `token-saving-fine-tunes-report-two-numbers` (driver 46552, claimed 15:55:44).
- `plan-status`: harness-lab `pending 15 | running 1 | done 30 | blocked 3`; all three blocked rows carried the same
  false verdict: `the gate did not finish - the command never started - no marker was written` (rounds of 15:26, 15:39,
  15:46). Master smoke same: `tests_ok=False`, 0.2-0.3 s, 0 lines, output file absent. local-llm-lab `pending 4 |
  blocked 2` (Q50/Q21); lumen `pending 11 | blocked 4` (Q49); fc `pending 0 | blocked 2` (Q51, aa-6 prose).

## Checker defect proven and fixed: harness-lab tools/rounds.ps1 (Q52)
- Root cause: `tools/rounds.ps1:845` passed `-Test '$test'` through a `powershell -Command "..."` string. PowerShell
  5.1 native-argument quoting stripped the double quotes from `cmd /c "python tools/check-docs.py --root . &&
  python tools/check-claims.py --root ."` (devloop.json, changed 13:15 in `65a3b22`), so the child received
  `cmd /c python ... && python ...`. The driver's gate wrapper runs the command inside a PowerShell 5.1 script block,
  where `&&` outside quotes is a parse error: the wrapper exits in ~0.2 s before writing its start marker.
- Proof: the exact gate command run via PowerShell (`cmd /c "python tools/check-docs.py --root . && python
  tools/check-claims.py --root ."`) exits 0 in 3.4 s (check-docs ok, check-claims ok); a wrapper generated in the
  driver's shape with the quoted command completes and writes code 0, while the unquoted form fails to parse.
- Fix (`tools/rounds.ps1`): build the child command string, single-quote-escape `$test`, and pass it as
  `-EncodedCommand` (base64 UTF-16LE); no shell/native quoting of the test remains.
- Test (`tools/test-rounds.ps1` case 4): fixture registry with a double-quoted test string, stub runner writes its
  `-Test` to `seen-test.txt`; asserts verbatim match. `powershell -NoProfile -File tools/test-rounds.ps1` ->
  `test-rounds: PASS` (4.4 s), case 4 seen-test exact.
- Reset pending (reversible, notes name the verdict and fix): `the-comparison-reports-time-and-tokens-per-solved-task`,
  `the-unblock-is-reachable-from-the-desk-cli`, `the-loop-transformer-costs-latency`. Store back to blocked 0 plus the
  live round.
- The round live on `token-saving-fine-tunes-report-two-numbers` was started with the old rounds.ps1, so its gate will
  also fail falsely; its row is left for the next cycle to reset once the round ends (not touched while running).

## Decisions
- No merge: first-circle #1 and lumen #1/#2 are unmergeable/held (Q31/Q34); no row queued beyond the checker fix.
- Nothing started, restarted, published, deleted or steered; overnight loop not relaunched.

## Outcome
- Commit of `tools/rounds.ps1`, `tools/test-rounds.ps1`, Q52, this note and STATE section; harness-lab store
  `pending 18 | running 1 | blocked 0` at 16:02 (three rows reset; running row excluded).

## Follow-up 16:02
- The round live on `token-saving-fine-tunes-report-two-numbers` ended at 16:01:55 and blocked with the same false
  verdict (old rounds.ps1). Reset pending with the same note; harness-lab now `pending 19 | running 0 | blocked 0`.
  Next round's gate gets the quoted command intact (9e7df28).
