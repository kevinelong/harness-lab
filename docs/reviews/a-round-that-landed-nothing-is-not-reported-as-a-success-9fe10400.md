# Comment on the row `a-round-that-landed-nothing-is-not-reported-as-a-success`

- when: 2026-12-14T10:16:05+00:00
- who: desk/kevin
- verb: comment
- row: a-round-that-landed-nothing-is-not-reported-as-a-success

The test this row adds has to be red on the current code before it is green. Verified 02:15: tools/rounds.ps1 -StopSelfTest PASSes in 3.3 s and its fixture 1 already asserts that a round exiting 1 makes the pass exit 1 - yet the 00:31 round recorded driver exit=1 minutes=8 while fleet-round reported exit 0 with pending 37 -> 37. A fixture that already passes cannot prove the property, so the stand-in at rounds.ps1:528 (run with -File) is not reproducing the production call at rounds.ps1:757 (nested powershell -Command invoking the runner). Reproduce the real refusal path first and show the red, or the row lands a test shaped like production never was. Mechanism open, not a cause: Q38.
