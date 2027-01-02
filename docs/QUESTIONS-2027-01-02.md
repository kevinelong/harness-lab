# Questions - 2027-01-02

## Q86 - a runner-seat row is pending in harness-lab whose acceptance cannot pass from a harness-lab commit (measured 2027-01-02 08:35)

Row `plan-loop-refuses-a-changed-acceptance-at-delivery` (origin worker, medium, 60 min) was
filed by `a-delivery-gate-for-a-changed-acceptance` (landed 08:10 at `66bf137a`) and is
harness-lab's only pending row at 08:33. Its acceptance is
`powershell -NoProfile -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 -Expect refused must exit 0`,
and the fixture drives the fleet's runner `C:/Users/kevin/plan-loop/scripts/run-plan.ps1`
(devloop.json's runner, and the iimage copy per `tools/check-engine-copies.ps1`) against a
throwaway repository. The behaviour change the acceptance asks for is in that runner - outside
this repository. The row's declared files are only
`tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1` and
`docs/evidence/a-delivery-gate-for-a-changed-acceptance.md`.

Preflight 2027-01-02 08:31:02 reports the row `released` because the fixture fails at base
(`CHECK FAILED: the delivered commit did NOT land on master: expected 'base', got 'work'`, 9.6 s),
not because a harness-lab commit can satisfy it. The evidence note's "Follow-up row" section
itself says the runner change "is outside this repo's declared files and is left to that row
(Q85)".

Risk if left as the head row: a harness-lab round (60 min cap) can either block on the
out-of-scope runner edit, or edit `C:/Users/kevin/plan-loop/scripts/run-plan.ps1` at its absolute
path so the fixture passes while no branch carries the change. The 08:30 manager cycle left the
row pending (a released head row is healthy per MANAGER-CYCLE.md), filed this question, and left
the judgement as a steering comment (`docs/reviews/plan-loop-refuses-a-changed-acceptance-at-delivery-1f24a5cc.md`,
commit `0979a517`). Question for Kevin: does Q85's answer place this row where the runner change
can land (e.g. a plan-loop row loop), or should the row be blocked in harness-lab with this note
as its reason? Conservative holding action taken: leave pending, no edit.
