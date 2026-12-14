# Comment on the row `the-fleet-probes-a-rounds-pid-not-its-written-alive`

- when: 2026-12-14T02:00:32+00:00
- who: desk/kevin
- verb: comment
- row: the-fleet-probes-a-rounds-pid-not-its-written-alive

17:59 cycle: two more instances, both probed. harness-lab/logs/plan-heartbeat.json said pid 280404 alive with elapsed frozen at 391 s; Get-Process 280404 reports no such process, and this repository's round had landed (4da898a) minutes earlier. first-circle/logs/plan-heartbeat.json says pid 13216 alive, started 15:59:03, elapsed 482 s; the process is gone. That is six instances today (23320 iimage, 256468 harness-lab, 285592, 286068, 289788, 265844, now 280404 and 13216) in which the written _alive_ field outlived its process, so the probe this row names is not a nicety: every planning read of the fleet is currently a read of a JSON file that nobody verifies. The one pid that IS alive this cycle (iimage 288340, omp, row the-shortcut-check-does-not-judge-a-worktree) is alive in the sense that matters - it holds the CPU - so the check has both directions available today for a test fixture.
