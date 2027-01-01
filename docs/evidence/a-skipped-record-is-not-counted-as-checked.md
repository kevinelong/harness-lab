# Evidence - a-skipped-record-is-not-counted-as-checked (2026-12-31)

## Change

`tools/check-comments.py` counted every discovered `*.jsonl` file in its `record(s) checked` total, even
a record it had just skipped for fewer than `MIN_ROWS = 3` rows, and then ended `check-comments: ok` with
exit 0. A two-row file therefore printed `1 record(s) checked` and `ok` while nothing had been judged -
the same shape NVIDIA/SkillEvaluator #1230 fixed for lint-skipped scripts and microsoft/agensh #73
reported for a tester whose case was invalid (see `docs/evidence/market-sweep-2026-12-31.md` section 3.2).

- `judge_record` now returns `(ok, judged, lines)`. `judged` is `False` only for the fewer-than-`MIN_ROWS`
  skip; every other path (ok, top-only, empty, malformed, no numeric likes) is judged.
- `run` counts `checked` from `judged`, `skipped` from the rest, and prints
  `check-comments: N record(s) checked, M skipped under ...`.
- When `bad` is 0 and `checked` is 0, it prints
  `check-comments: nothing judged - every record was skipped (fewer than 3 rows)` and exits 0 instead of
  printing `check-comments: ok`. Exit 1 is still returned only when a judged record fails.

## How it was proved

Run 2026-12-31, after the last edit:

```
$ python tools/check-comments.py --selftest
ok   healthy record                       exit=0
ok   top-20 head only                     exit=1
ok   min exactly at the band              exit=0
ok   min one above the band               exit=1
ok   null likes do not count as low       exit=1
ok   no numeric likes                     exit=1
ok   numeric strings are like counts      exit=0
ok   two rows are skipped, not checked    exit=0
ok   empty record                         exit=1
ok   malformed line                       exit=1
ok   a directory fails on its bad record  exit=1
ok   a healthy record beside a skipped one exit=0
ok   missing path                         exit=2
ok   default mode with no cache           exit=0
check-comments: selftest ok (14 cases)
selftest_rc=0
```

The acceptance's edge cases run directly through the CLI:

```
--- two-row ---
skip ...\two.jsonl: 2 row(s) < 3 - too few to judge a distribution
check-comments: 0 record(s) checked, 1 skipped under ...\two.jsonl
check-comments: nothing judged - every record was skipped (fewer than 3 rows)
rc=0
--- mixed (healthy 3-row + two-row) ---
ok   ...\mix\healthy.jsonl: rows=3 unknown_likes=0 min=0 median=4 at_or_below_2=1
skip ...\mix\two.jsonl: 2 row(s) < 3 - too few to judge a distribution
check-comments: 1 record(s) checked, 1 skipped under ...\mix
check-comments: ok
rc=0
--- top-only (likes 38, 28, 27) ---
FAIL ...\top.jsonl: rows=3 unknown_likes=0 min=27 median=28 at_or_below_2=0 - every like count is above 2, so the record holds only the popular head
check-comments: 1 record(s) checked, 0 skipped under ...\top.jsonl
check-comments: 1 record(s) do not hold a low-liked tail
rc=1
```

## Acceptance

CLAIM | gate: python tools/check-comments.py --selftest exits 0 | date: 2026-12-31 | evidence: docs/evidence/a-skipped-record-is-not-counted-as-checked.md
CLAIM | gate: a two-row record prints checked 0 and skipped 1 with exit 0 and no check-comments: ok | date: 2026-12-31 | evidence: docs/evidence/a-skipped-record-is-not-counted-as-checked.md
CLAIM | gate: a mixed healthy+two-row directory prints checked 1 and skipped 1 | date: 2026-12-31 | evidence: docs/evidence/a-skipped-record-is-not-counted-as-checked.md
CLAIM | gate: a top-only record still fails exit 1 | date: 2026-12-31 | evidence: docs/evidence/a-skipped-record-is-not-counted-as-checked.md
