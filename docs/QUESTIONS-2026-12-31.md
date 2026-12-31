# Questions - 2026-12-31

## Q80 - iimage's nightly sweep also fails `gate-press-queue` (12-30 and 12-31 sweeps), beside Q78's `gate-installed-binary` (measured 2026-12-31 03:50)

`C:/Users/kevin/iimage/logs/nightly.log`:

- `2026-12-30T02:30:02 iimage: sweep FAIL in 2916.5s exit 1` - `FAIL gate-installed-binary 1s
  exit 1` (Q78: release binary missing at `target/release/iimage.exe`, Start Menu points at
  `target/debug/iimage.exe`) **and** `FAIL gate-press-queue 245s exit 1`; harness-lab nightly
  `pass 1.1s`.
- `2026-12-31T02:30:02 iimage: sweep FAIL in 2894.1s exit 1` - the same two gates
  (`gate-installed-binary` 1s, `gate-press-queue` 243s); app-driven pass 107.9 s.

Earlier state notes recorded only `gate-installed-binary` as the iimage nightly failure; the
trunk was pulled before both sweeps (the 2026-12-24 nightly fast-forward fix), so
`gate-press-queue` is failing on current `origin/master`, not on a stale tree. The manager did
not queue a row or touch iimage (no reproduction read beyond the log; the gate is app-driven and
needs a private desktop for its own sweep).

Question for Kevin: is `gate-press-queue`'s nightly failure the same installed-build defect as
Q78 (the gate driving the debug build) or a separate one that wants its own row?
