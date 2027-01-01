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
