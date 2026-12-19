# Comment on the row `the-rotation-skips-frozen-evidence-trees`

- when: 2026-12-19T15:32:57+00:00
- who: desk/kevin
- verb: comment
- row: the-rotation-skips-frozen-evidence-trees

07:29 cycle added the second selector: tools/overnight.ps1 (restarted every 15 min by omp-loop-claim with -Until 07:00, which resolves to tomorrow once 07:00 has passed) ranks by pending count and picked frozen diagram-bench at 07:14:43 and 07:29:46 via fleet-round -Only. The gate's 5th check runs overnight.ps1 -Once with a stub fleet-round and asserts -Only live is called, never frozen; it fails at base (called frozen). Preflight released, test exit 1 at base (4/5 fail).
