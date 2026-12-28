# The supervisor envelope is measured: max concurrent agents supervised per session (2026-12-28)

Row `ledger-records-max-concurrent-agents-supervised`. Branch `plan/ledger-records-max-concurrent-agents-supervised`.
Source: `photos-posts/043.md` - a person burnt out supervising 5-6 agents at once.

`AGENTS.md` caps unattended workers at two, and that cap is policy: nothing read the ledger and reported how many
rows were actually live at once. `logs/plan-state.db` holds one `plan_rows` row per task with `status`, `claimed`,
`finished` and `updated` stamps and no event history, so the envelope is reconstructed from the stamps.

## What changed

`tools/supervisor-envelope.py` (new, read-only over the ledger):

- `intervals()`: a row with a `claimed` stamp is an interval ending at `finished` (done/blocked) or at `updated` /
  now while it is open (`status='running'`). Rows without a `claimed` stamp are skipped and counted.
- `sweep()`: endpoint sweep over the intervals; ends sort before starts at the same instant, so rows whose intervals
  touch are not concurrent (half-open intervals).
- `claimed` is written at minute precision in the live ledger (`2026-12-13 14:59`) while `finished` and `updated`
  carry seconds, so the plain sweep is an upper bound; the report also prints the sweep with minute-truncated
  claims taken at the end of their minute.
- `--repo [ROOT]` prints the running count, the declared cap 2 and the measured max concurrency for
  `ROOT/logs/plan-state.db`; a worktree with no `logs/` reports the ledger absent and still names the cap.
- `--selftest` builds a synthetic sqlite ledger fixture in a temp dir (9 rows: done with touching endpoints, two
  running rows, a pending row with no claimed stamp, and one pair that overlaps only by minute truncation) and runs
  12 checks over the parse, interval, sweep and report paths.

No policy change: the tool prints the cap (`DECLARED_CAP = 2`) beside the measurement and writes nothing.

`tools/gate-supervisor-envelope.py` was already in the tree; it is unchanged and now passes.

## Measured (2026-12-28)

### `python tools/supervisor-envelope.py --repo C:/Users/kevin/harness-lab`

```
ledger: C:\Users\kevin\harness-lab\logs\plan-state.db
rows: 75 (69 with a claimed interval, 6 without a claimed stamp)
running now: 1
declared cap: 2
max concurrent seen: 2 at 2026-12-14 16:40:00 (upper bound: 69 claimed stamps are minute-truncated)
max concurrent with minute-truncated claims taken at the end of their minute: 1
envelope: max 2 <= declared cap 2 (within)
```

The measured envelope of `logs/plan-state.db` is **2** concurrent rows, reached at 2026-12-14 16:40:00; it does not
exceed the declared cap 2. One row is running at measurement time (this row, claimed 08:24).

All three overlapping pairs in the ledger, each shorter than one minute and explained by the minute-truncated
`claimed` stamp of the later row:

| overlap | later row claimed | earlier row finished | rows |
|---|---|---|---|
| 9 s | 16:40 | 16:40:09 | `token-saving-fine-tunes-report-two-numbers` + `a-failed-round-does-not-delete-declared-files` |
| 17 s | 17:13 | 17:13:17 | `a-task-is-a-seeded-defect-not-a-validator` + `check-task-set-reads-rows-without-status` |
| 12 s | 18:26 | 18:26:12 | `market-sweep-2026-12-06` + `a-harvest-that-cannot-fetch-keeps-the-video-for-retry` |

Caveat: the later row's `claimed` is truncated to its minute, so the true start lies anywhere in that minute. Taking
it at the minute end (the other extreme) leaves 1 concurrent row everywhere; the answer is therefore 1 or 2 under
either reading of the record, and in no reading above 2.

### `python tools/supervisor-envelope.py --selftest`

Exit 0, 12 checks, 0 failed, last line:

```
selftest: OK - max_concurrent=3 at 2026-01-01 10:55:00 from a synthetic ledger fixture, declared cap 2
```

The fixture's max concurrency 3 is deliberately different from the cap 2, so the printed number comes from the sweep
and not from the constant. The checks prove: a pending row without a claimed stamp is skipped (8 intervals, 1
skipped); a running row ends at its `updated` stamp; a 16-char `claimed` stamp is minute-truncated and a
second-precision one is not; the max is 3 at 10:55:00 where `d`, `e` and `f` are live together; rows touching at
10:20 are not concurrent; the truncation pair overlaps under the plain sweep (2 at 09:10:00) and not when the
truncated claim is taken at its minute end (1); and the report prints the running count, the declared cap 2 and a
missing ledger as absent with the cap still named.

### `python tools/supervisor-envelope.py --repo .` (this worktree, no `logs/`)

```
ledger: C:\Users\kevin\harness-lab-work\ledger-records-max-concurrent-agents-supervised\logs\plan-state.db (absent)
running now: 0 (no ledger to count)
declared cap: 2
max concurrent seen: 0 (no ledger to measure)
```

Exit 0: `logs/` is git-ignored, so a fresh worktree has no ledger and the tool says so instead of inventing a number.

### Gates

- `python tools/gate-supervisor-envelope.py` exits 0: `gate: OK - supervisor envelope measured and recorded`.
- `python tools/check-docs.py --root .` exits 0: `check-docs: 334 markdown file(s)`, `check-docs: ok`.

## Limit

The ledger keeps only the last status of each row, so the intervals are a reconstruction, not an observed timeline: a
row reclaimed and run a second time has one `claimed`/`finished` pair, and tasks finished without stamps (6 rows,
pending or pre-stamp history) carry no interval. The number is a lower bound on starts and an upper bound on overlaps
because of minute-precision claims; both readings sit at or below the cap 2.
