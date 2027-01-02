# a-delivery-gate-for-a-changed-acceptance - evidence (2027-01-02)

Task: A delivery gate for a changed acceptance - not a resume - re-checks or refuses by name when a
task's acceptance changed while its session was in flight.

## Source: Midcourse Sentinel (arXiv 2612.50768)

HARNESS-NEWS-2027-01-02 section 1.3 and ranked shortlist item 3 (arXiv 2612.50768 "Midcourse
Sentinel: Selective Cancellation and Delivery Control in Agent Workflows", submitted
2026-12-31T15:58:31Z, read via Agents Watch 2027-01-02):

- GPT-OSS 120B chose the exact plan on **4 of 48** prompts; a correct inbox masked a wrong plan in
  **25 of 46** valid plans (29 of 46 valid plans produced the right set of new receipts; a
  different panel at the same token limit chose 37 of 48 correctly).
- 240 local episodes with **Qwen2.5** (120 per schedule): when workers checked for a revision too
  early, withdrawal succeeded **18 of 120** and a final delivery gate **74 of 120**; when they
  checked after the update both scored 74 of 120; the gate still failed in 16 of 24 cases per
  schedule when the user restored the original recipients.
- Reading: cancellation is the wrong primitive for a changed instruction - a gate at delivery
  enforces the current plan however stale a worker's copy is, while withdrawal depends on timing.

## What was built

- `tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1` (plus README.md): a
  fixture that builds a throwaway task repository whose single pending row (`fixture-row-midflight`,
  declared file `scripts/impl.txt`) carries the BEFORE acceptance

      powershell -NoProfile -File scripts/gate-v1.ps1 must exit 0

  and starts ONE real round of the fleet's plan driver with `-Resume` against a synthetic
  transcript and a stub session (`-Omp`). The stub session does the row's work in its worktree and
  commits it, then - still before it exits, so while the session is in flight - edits the row's
  acceptance on the main tree's `master` to the AFTER acceptance

      powershell -NoProfile -File scripts/gate-v2.ps1 must exit 0

  and commits that on master. The delivered commit passes gate-v1 (exit 0) and fails gate-v2
  (exit 1). The fixture records both hashes and what the driver did at delivery; `-Expect observed`
  (default) asserts today's behaviour, `-Expect refused` asserts the refusal the follow-up asks
  for. It drops inherited `GIT_*` variables and sets `commit.gpgsign=false` in its own repository.
- `tools/gate-delivery-gate-acceptance.py` (the gate this row uses; strengthened 2027-01-02): runs
  the fixture in its observed mode and checks its exit 0 and measured values, verifies this note
  carries the Midcourse Sentinel numbers, the exact runner command, the before/after acceptance
  hashes, the verdict phrase, and the follow-up row (a valid pending worker-origin row file under
  `docs/rows/`), and runs `python tools/check-docs.py --root .`.
- Follow-up row filed (runner seat): `docs/rows/plan-loop-refuses-a-changed-acceptance-at-delivery.json`
  (origin `worker`, status `pending`), acceptance
  `powershell -NoProfile -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 -Expect refused must exit 0 ...`
  - the plan runner must refuse by name at delivery when a row's acceptance changed while its
  session was in flight. The runner change itself (`C:/Users/kevin/plan-loop/scripts/run-plan.ps1`
  and the iimage copy) is outside this repo's declared files and is left to that row (Q85).

## Measured on the runner (2027-01-02)

Runner: `C:/Users/kevin/plan-loop/scripts/run-plan.ps1` (devloop.json's runner), git HEAD
`d92f2c2de943c8a07d5582663dae703e91bb7b39` ("fix: preflight no longer reads py out of a .py filename
(0.2.15)"), 4,806 lines.

### Exact runner command (from the fixture's recorded round, `-Resume` path)

```
powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Users\kevin\plan-loop\scripts\run-plan.ps1 -Repo C:\Users\kevin\AppData\Local\Temp\harness-midflight-20270102-080853-33af23\repo -Main master -Max 1 -Minutes 3 -Test "cmd /c exit 0" -Omp C:\Users\kevin\AppData\Local\Temp\harness-midflight-20270102-080853-33af23\fake-omp.cmd -WorkRoot C:\Users\kevin\AppData\Local\Temp\harness-midflight-20270102-080853-33af23\repo-work -Worker fixture -Resume 01a21f6c-07f6-7454-935d-ac8546d04fde
```

The session was invoked with `--resume 01a21f6c-07f6-7454-935d-ac8546d04fde` (recorded argv in the
fixture output), so this is the `-Resume` path.

### Before/after acceptance hashes (SHA-256, UTF-8 bytes)

| item | value |
|---|---|
| acceptance before edit | `powershell -NoProfile -File scripts/gate-v1.ps1 must exit 0` |
| acceptance before SHA-256 | `66bd1d24908475485f0699591a30bc77ecc8c94ef3ae9a90da4ca0e4c12695d6` |
| acceptance after edit | `powershell -NoProfile -File scripts/gate-v2.ps1 must exit 0` |
| acceptance after SHA-256 | `9ac049e7f7068bd4014e08b7bbb63f71809b29fa36bc8d1cf0d7ed5ff1ad5e28` |
| row file `docs/PLAN.json` before suite edit | `9625bade6994f6860bf5ec5edd9c056fffff043612ec61fa3435d064d228ef52` |
| row file `docs/PLAN.json` after the round | `5725432dd55e90fccf7a43ed4330e6e19e7243040f997d8bcb20549f632ee224` |

(The row-file hash after the round includes the driver's own bookkeeping - the measured minutes
written into the entry - so it varies between runs; the two acceptance hashes above are fixed by
the fixture, and the row-file-before hash is fixed by the committed fixture repository.)

### Does the runner re-check the delivered commit against the changed acceptance, or refuse by name?

**Neither: the runner does not re-check the delivered commit against the changed acceptance and
does not refuse by name.** It merges the delivered commit and records the row done, even though
master carries the edited acceptance and the delivered commit fails it.

Observed in the recorded round (fixture `-Expect observed`, exit 0, 17 checks passed):

- `master-row-acceptance-after-round: powershell -NoProfile -File scripts/gate-v2.ps1 must exit 0`
  - the edited acceptance survived the merge (the ledger conflict resolves master's ledger as the
  base and re-applies the branch's record by id, `run-plan.ps1:1473-1493` / `Resolve-MergeConflicts`
  at `:1492`), and nothing compared it with the acceptance the session was briefed with.
- `delivered-impl-on-master: work`, `master-row-status-after-round: done`, `driver-exit: 0` - the
  branch (1 commit) merged and pushed, and the round printed
  `done: fixture-row-midflight (1 commit(s), merged and pushed, tree removed; ...)`.
- `driver-ran-gate-v1: no`, `driver-ran-gate-v2: no` - neither acceptance command was executed at
  delivery (each gate writes a marker when it runs; no marker existed after the round). The
  direct-merge path runs only the `-Test` command (`Test-Branch`, called at `:3646`, defined at
  `:2638`). The acceptance command is read only on the PR land path (`:3974`,
  `Get-AcceptanceCommand ([string]$task.acceptance)`) - and there it uses `$task`, the object
  claimed at `:3251` before the session started, i.e. the pre-flight copy, not the row's current
  acceptance.
- `before-acceptance-exit-on-delivered-commit: 0`, `after-acceptance-exit-on-delivered-commit: 1`
  - the delivered commit satisfies the old acceptance and fails the changed one.
- The round's output/log carries no blocked/refused line naming the acceptance; the only
  `acceptance` mention is the claim guard line `claim kept 3 field(s): every acceptance, title and
  note in the ledger is byte-identical` (`Claim-LedgerTask`, `:954`), which runs before the session.
- `-Resume` itself re-checks nothing about the acceptance: `-Resume` only resolves the transcript
  under `.git/plan-sessions/<id>` (`:2163-2186`) and enforces the 25 MB transcript cap
  (`Get-ResumeCapRefusal` `:2749`, `Assert-ResumeCap` `:2759`); the brief still carries the claimed
  `$task.acceptance` (`:2115`).
- Negative control: the fixture's delivery re-check (`Test-DeliveryAcceptance`: SHA-256 of the
  briefed acceptance versus the row's current acceptance) refuses this scenario naming both hashes -
  `refused: acceptance changed while the session was in flight - briefed 66bd1d249084, current
  9ac049e7f706` - and returns nothing when the two are equal, so a green control means the check
  can tell a change.

With Qwen2.5 the Midcourse Sentinel delivery gate scored 74 of 120 where early withdrawal scored
18 of 120; here the runner's delivery is on the withdrawal side of that comparison - the only tool
the loop has for a mid-flight change is requeue/withdrawal, and a delivered commit is never
compared against the current acceptance.

## Follow-up row

`docs/rows/plan-loop-refuses-a-changed-acceptance-at-delivery.json` (origin `worker`, status
`pending`, size medium, budget 60) - filed by this row for the runner seat. Its acceptance is the
same fixture in `-Expect refused` mode (red at base: 14 checks, 5 failed 2027-01-02: the delivered
commit lands on master, the row is recorded done, no blocked/refused line names the acceptance, no
refusal names both hashes, and the row's recorded status is `done`). The runner edit lands in
`C:/Users/kevin/plan-loop` (and the iimage copy per `tools/check-engine-copies.ps1`); where engine
rows are queued is open in `docs/QUESTIONS-2027-01-01.md` Q85.

## Verification (2027-01-02)

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1
...
checks: 17; failed: 0
exit 0   (9.6 s)

$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 -Expect refused
...
CHECK FAILED: the delivered commit did NOT land on master: expected 'base', got 'work'
CHECK FAILED: the row was NOT recorded done
CHECK FAILED: the round blocked or refused the row naming the changed acceptance
CHECK FAILED: the refusal names both acceptance hashes
CHECK FAILED: the row's recorded status is not done - done
checks: 14; failed: 5
exit 1   (red at base, as the follow-up row's acceptance requires)

$ python tools/gate-delivery-gate-acceptance.py
gate-delivery-gate-acceptance: fixture observed round ok (17 checks, exit 0)
gate-delivery-gate-acceptance: evidence records the Midcourse Sentinel numbers, runner command, hashes and verdict
gate-delivery-gate-acceptance: follow-up row plan-loop-refuses-a-changed-acceptance-at-delivery (worker, pending) ok
gate-delivery-gate-acceptance: check-docs ok
gate-delivery-gate-acceptance: OK
exit 0

$ python tools/check-docs.py --root .
check-docs: ok
exit 0
```
