# Comment on the row `plan-loop-refuses-a-changed-acceptance-at-delivery`

- when: 2027-01-02T16:32:07+00:00
- who: desk/kevin
- verb: comment
- row: plan-loop-refuses-a-changed-acceptance-at-delivery

Runner seat, not this repo: pending head row plan-loop-refuses-a-changed-acceptance-at-delivery needs a change to C:/Users/kevin/plan-loop/scripts/run-plan.ps1 (and the iimage copy per tools/check-engine-copies.ps1); the row declares only tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 and docs/evidence/a-delivery-gate-for-a-changed-acceptance.md, so no harness-lab commit can make its acceptance (-Expect refused, real round of devloop.json runner) pass at trunk. Preflight 2027-01-02 08:31 was released only because the fixture fails at base. A harness-lab round claiming it cannot land the runner fix; do not edit the runner outside this repo's worktree. Blocked on Q85 (where engine changes are queued) and Q86 (this seat).
