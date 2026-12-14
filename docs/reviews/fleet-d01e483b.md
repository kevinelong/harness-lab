# Comment on the fleet

- when: 2026-12-14T03:48:46+00:00
- who: desk/kevin
- verb: comment
- row: (none)

Cycle 19:44: the fleet's liveness line was false for every live round. plan-status.ps1's repo match ended at [\\/"\s], but the fleet launches -Command "& 'run-plan.ps1' -Repo '<path>' -Main 'main'" - the path ends at a quote and never matched (measured 19:46, lumen's round live as pid 287556, runplanProcs=1 pathDrivers=0). Fixed in plan-loop a99176e; test-plan-status.ps1 case 5 now launches the fleet's way with run-plan.ps1 outside the repository under test, and fails 2 of 27 on the old pattern. A read that says 'not busy' is the dangerous direction: the next reader may judge a tree a round is writing. plan-loop is not in devloop.json, so this comment sits here rather than on the engine.
