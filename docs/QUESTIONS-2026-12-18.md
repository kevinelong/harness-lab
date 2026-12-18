# Questions for Kevin - 2026-12-18

## Q69 - harness-lab's origin carries a stale `main` branch beside `master` (measured 2026-12-18 00:16)

`git ls-remote --heads origin` on harness-lab lists `refs/heads/main` at `1605f18` (`manager cycle 10:59 note: both
lumen gates runs passed`, pushed 2026-12-17 11:14, the second of two `update by push` entries in the local reflog at
11:11 and 11:14) beside `refs/heads/master` at `4287947`. `origin/HEAD` points at `origin/master` and devloop.json names
harness-lab's branch `master`; `main` is 28 commits behind.

Effect measured: the 2026-12-17 23:59 round `the-goals-doc-row-check-fails-at-base` merged onto `master` at `4287947`
and pushed it, but `plan-state.ts set --status done` refused the commit as "not an ancestor of origin/main", leaving the
row `pending` and the round exit 1. Fixed in plan-loop 0.2.10: `resolveTrunk` now prefers the ref `origin/HEAD` names
before the fixed order, so a stale secondary branch cannot shadow the trunk. The row was then recorded done at
`4287947` by the manager cycle.

Left for Kevin: decide whether to delete the remote `main` branch (`git push origin --delete main`). The manager did
not delete it - it did not create it and does not know what pushed it.
