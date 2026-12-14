# Evidence - a round that landed nothing is not reported as a round that ran (2026-12-14)

## Defect measured

`logs/fleet-round.log` (2026-12-13) lines 38, 112, 427 and 662 each carry
`union refused: m2-aim-missiles - git failed the merge and no path conflicts`, then
`merge refused (not a conflict): m2-aim-missiles - git failed the merge and no path conflicts`,
then a summary of `done=0 ... refused=0`, and `tools/rounds.ps1` still printed
`ran - first-circle: round finished, exit 0`. `logs/fleet-round.log` lines 2369, 2622, 2837 and
2865 carry `stopped before starting: the working tree is not clean` with `done=0` and were also
reported as `ran - local-llm-lab: round finished, exit 0`.

The driver exited 0 in both cases, and `tools/rounds.ps1` read only the exit code.

## Change

In `tools/rounds.ps1`:

- The runner's stdout/stderr is captured while still streamed to the caller.
- `Get-RoundVerdict` parses `summary: ... done=N`, `(merge|landing) refused (not a conflict): <row> - <why>`,
  and `stopped before starting: <why>`.
- When the runner exits 0, its summary says `done=0` (or no summary was printed), and at least one
  refusal marker is present, the project is not added to `ran`; instead the report prints
  `refused - <project>: row <row> refused - <why>` or
  `refused - <project>: stopped before starting - <why>`, the summary gains `, N refused`, and the
  pass exits non-zero.
- A summary with `done>=1` is still reported as `ran - <project>: round finished, exit 0`.

`tools/test-rounds.ps1` drives the real `tools/rounds.ps1` against three throwaway git fixtures
with stub runners that print runner-shaped output and exit 0.

## Verification (run 2026-12-14 09:49)

```
powershell -NoProfile -File tools/test-rounds.ps1
EXIT=0
```

Observed output for the three cases:

- merge refused + `summary: ... done=0`:
  `refused - fixture: row m2-aim-missiles refused - git failed the merge and no path conflicts`,
  `rounds: 0 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project, 1 refused`,
  no `ran - fixture: round finished`; exit 1.
- `summary: ... done=1` (even with the refusal line above): `ran - fixture: round finished, exit 0`;
  exit 0.
- `stopped before starting: the working tree is not clean` + `summary: ... done=0`:
  `refused - fixture: stopped before starting - the working tree is not clean: commit or stash before running the plan`,
  `rounds: 0 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project, 1 refused`,
  no `ran - fixture: round finished`; exit 1.

Regression check of the existing stop report:

```
powershell -NoProfile -File tools/rounds.ps1 -StopSelfTest
EXIT=0
selftest: PASS - a round that exited 1 while holding a claimed row printed one line naming exit 1,
that row, 0 pending rows and the minutes spent; a round that exited 0 printed no stop line;
the summary kept its shape
```
