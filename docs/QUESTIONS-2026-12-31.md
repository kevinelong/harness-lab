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

Measured by the 11:45 manager cycle (2026-12-31):

- `C:\Users\kevin\iimage\logs\gate-gate-press-queue-20261231-031314.log` and
  `...-20261230-031333.log` both name the failure: `FAIL  cargo test -- --test-threads=1 exits 0
  exit 101: failures: view::decode_thread_tests::a_wheel_storm_on_999_slots_keeps_the_loop_and_keeps_what_it_decoded
  ... 1011 passed; 1 failed; 3 ignored ... finished in 241.18s` (12-31) and `243.01s` (12-30).
- Same wheel-storm test as the 12-25..12-28 failures (Q78 note, 12-29). So `gate-press-queue` is
  the wheel-storm flake, **separate from Q78's installed-binary defect**.
- Note: `logs/nightly.log` kept only the `FAIL gate-press-queue` header on both nights (no
  reason line, unlike 12-25..28) while the gate's own named log keeps it; cause not
  established, no repair attempted, no change made to iimage.

## Q81 - plan-loop's claim clash does not understand glob patterns: a row declaring `src/*.rs` and a row declaring `src/view.rs` run side by side (measured 2026-12-31 12:16)

`C:\Users\kevin\plan-loop\scripts\plan-dispatch.ps1` `Test-TaskPathDeclared` matches only an exact
path or a folder prefix (`$p -eq $d`, `$p.StartsWith($d + '\')`). Callers pass declared entries
through `Get-TaskFiles` (normalized lowercase, `/` folded to `\`), and `Select-TaskToClaim` asks
both directions, so a folder (`docs/`) and a file under it (`docs/plan.json`) clash correctly.
Measured with the script's own functions:

```
Get-TaskFiles @('src/*.rs')    -> src\*.rs
Test-TaskPathDeclared 'src\view.rs' @('src\*.rs')  -> False
Test-TaskPathDeclared 'src\*.rs'    @('src\view.rs') -> False
```

So a row declaring a wildcard pattern and a row declaring a file it matches are both claimable
side by side - the same bug shape gstack #6013 fixed (HARNESS-NEWS-2026-12-30 section 1.2, and
the 2026-12-31 03:30 harness-lab row `two-live-workers-cannot-share-a-file-by-pattern`, whose
note names "wiring it into the dispatcher" as a later row). Latent today, not live: no row's
`files` in harness-lab, swarm-lab, local-llm-lab or `ai_bench/image-models-20261020` contains
`*`, `?`, `{` or `[` (scanned 2026-12-31 12:17). plan-loop has no rows store (`plan-status`
reports "no ledger"), so the manager did not edit the engine.

Question for Kevin: should plan-loop's claim clash use written-pattern overlap semantics
(`tools/pattern-overlap.py` in harness-lab: two patterns clash only when some file name fits
both, case-insensitive, `**`/`?`/`[...]`/braces understood, a plain folder covering everything
below it, an unreadable pattern failing closed), and until then refuse a row that declares a
glob by name instead of treating it as a literal path that clashes with nothing?
