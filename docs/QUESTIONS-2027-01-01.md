# Questions - 2027-01-01

## Q84 - two pinned rounds (`rounds.ps1 -Only`) started two seconds apart at 07:59:06, launcher not established (measured 2027-01-01 08:05)

At 08:00 both harness-lab (`teammate-aside-tone-scan`, driver pid 102156) and swarm-lab
(`a5-laptop-8gb-swarm-request`, driver pid 11292) had live drivers. Both were children of:

- `powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\kevin\harness-lab\tools\rounds.ps1 -Only harness-lab -Minutes 120` (pid 121096, started 07:59:06)
- `powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\kevin\harness-lab\tools\rounds.ps1 -Only swarm-lab -Minutes 240` (pid 43048, started 07:59:06)

The parents of those two `rounds.ps1` processes had already exited, so the launcher could not
be read from the process table; `Win32_Process` had no live ancestor. It was not fleet-round
(its log at 07:59:15 skips because `harness-lab(102156)` already held the driver pid), not
overnight.ps1 (its log at 07:59:46 gates swarm-lab for the same reason), and not the scheduled
tasks (fleet-round, loop-claim and manager-cycle all ran at 07:59:10, after both rounds were
cut).

The two rounds were on disjoint repositories and neither ran local inference, so the two-worker
shape held and the 08:00 cycle left them both running (the harness-lab one landed at 08:02,
`d73513f0`). Question for Kevin: who or what may launch a pinned `rounds.ps1 -Only` outside the
scheduled fleet-round/overnight path? If it was a chat session, one line in
`docs/LOOP-MANAGEMENT.md` naming that path would keep the next reader from treating a pinned
launch as an anomaly.

## Q85 - where does a change to the plan engine (plan-loop's run-plan.ps1) get queued? (measured 2027-01-01 09:04)

HARNESS-NEWS-2027-01-01 ranked shortlist items 2 (a retry brief carries the failing gate's
observed discrepancy) and 7 (a coordinator's partial reply must not suppress the final answer)
both target `run-plan.ps1`. The scan measured `C:/Users/kevin/iimage/scripts/run-plan.ps1`
(4,789 lines, Dec 14 14:32), but devloop.json's runner is
`C:/Users/kevin/plan-loop/scripts/run-plan.ps1` (4,806 lines, Dec 31 19:02), and
`tools/check-engine-copies.ps1` names three extra engine copies inside iimage (`run-plan.ps1`,
`plan-status.ps1`, `plan-dispatch.ps1`) whose removal its header calls a person's call
(plan-loop's docs/STATE.md has asked for it since 2026-12-09). `C:/Users/kevin/plan-loop` has
no `docs/rows` and `scripts/plan-status.ps1 -Repo C:/Users/kevin/plan-loop` reports "no
ledger", so an engine change cannot be queued as a row there, and a row naming iimage's copy
would edit a stale file. Question for Kevin: should engine rows be filed in harness-lab (an
evidence row with a gate that drives plan-loop's copy, as tools/gate-* do for harness-compare),
should plan-loop gain the row loop, or should iimage's copies be removed first? Until then,
items 2 and 7 stay unfiled.
