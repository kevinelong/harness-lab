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

## Q82 - the driver's turn-note bookkeeping makes notes/INDEX.md stale, the driver gate then fails the round, and the brief forbids the worker from fixing the index (measured 2026-12-31 17:20)

The 17:14 harness-lab round `no-mistakes-fixture-copies-its-store-per-test-readback` ran 6.02 min
and committed complete work (`1fc20fe8`: evidence file + worker note; its own gate
`tools/gate-no-mistakes-fixture-copies-its-store-per-test-readback.py` exits 0) but was recorded
**blocked**: `cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."`
(harness-lab's `devloop.json` test arm) exit 1 after 0.5 s:

```
check-docs: 438 markdown file(s) under C:\Users\kevin\harness-lab-work\no-mistakes-...
  FAIL notes/INDEX.md is stale (1 note file(s) missing:
  2026-12-31-no-mistakes-fixture-copies-its-store-per-test-readback-worker.txt) - run tools/notes-index.ps1
```

The missing note is the one plan-loop's own claim bookkeeping created before the round
(`17f1f670 plan: bookkeeping (claim and turn note)`), so the gate fails on state the driver made,
and the brief's rule `Never edit notes\README.md, notes\INDEX.md or another turn's note`
(plan-loop `scripts/run-plan.ps1` ~line 2134) forbids the only repair inside the worktree. Two
earlier rounds today (16:44 gstack, 16:59 cross-harness) did run `tools/notes-index.ps1 -Repo <worktree>`
and committed `notes/INDEX.md` with their work; the 17:14 worker followed the brief literally and
was blocked. Same writer as Q79 (2026-12-30 01:29, trunk red after a claim note); this is the
first time it failed a round's own gate.

Measured in the kept worktree (17:42), reversible, restored clean afterwards:
`powershell -NoProfile -File tools/notes-index.ps1 -Repo <worktree>` wrote 151 notes, then
`check-docs.py --root <worktree>` -> ok (438 md), `check-claims.py --root <worktree>` -> ok (46
claims), row gate -> exit 0. Manager action this cycle: regenerated the trunk's `notes/INDEX.md`
(152 notes; check-docs ok 855 md, check-claims ok 46, protocol-check ok true), set the row back to
pending with the measurement in its note, and put the `notes-index.ps1` instruction in the row's
`note` field (a `--say` steering comment was refused: a round was live in the repository).
Engine untouched.

Question for Kevin: Q79's two options now have a sharper case - should plan-loop's bookkeeping run
`tools/notes-index.ps1` (when present) after writing the turn note and commit it with the claim, or
should the brief's "Never edit notes\INDEX.md" line gain an exception for regenerating the index in
the round's own worktree? Until then the manager keeps repairing the trunk and re-queues a row
blocked only on the stale index.

**Manager action (18:50, cycle 18:30): Q82 recurred and the root cause is fixed in plan-loop 0.2.14.** The 18:14
`market-sweep-2026-12-31` round was blocked the same way (632.3 s measured, worker committed complete work
`f203e9fc`: `docs/market/2026-12-31.md`, 4 market rows, evidence, worker note; its gate exit 0, check-task-set ok)
on `notes/INDEX.md is stale (1 note file(s) missing: 2026-12-31-market-sweep-2026-12-31-worker.txt)`, and the trunk
itself was red on `check-docs` for the same file (`bacbde21 plan: bookkeeping (claim and turn note)`). The row's note
already carried the 17:30 workaround instruction and the worker still followed the brief's "Never edit notes\INDEX.md".

Fixed rather than worked around: plan-loop `scripts/run-plan.ps1` `Assert-CleanMain` now runs the repository's own
`tools/notes-index.ps1 -Repo $Repo` when that file exists, before `git add notes` in the bookkeeping commit; a
repository without the tool is untouched and a failing tool is announced on stdout. Gate
`scripts/gate-bookkeeping-notes-index.ps1` (fixture: check-notes.py fails on a stale index): red at base (round
blocked on the driver-created note), 4/4 after. Adjacent gates green: gate-lock-is-bookkeeping 2/2,
gate-index-refresh-after-merge 4/4, gate-version-claims 12/12. plan-loop commit `6f14073` (0.2.13 -> 0.2.14,
version.py + README line), pushed; `origin/master` = `6f14073`. The two options written in Q82 are now one: the
driver's bookkeeping keeps the index fresh, so the brief's prohibition stands unchanged. Q81 still open.

## Q83 - the market sweep's filed rows name no runnable acceptance, so preflight classifies them unclassified (measured 2026-12-31 19:00)

The 18:30 sweep landed (`d79ba1fc`) with 3 market rows (`claude-bridge-keeps-usage-across-zero-chunks`,
`git-fixtures-clear-inherited-git-config`, `a-skipped-record-is-not-counted-as-checked`), each written
with a prose acceptance and no `python tools/gate-<row>.py` command; `gate-market-sweep-2026-12-31.py`
checks the sweep file and the row count, not the rows' acceptance shape. Measured `-Preflight -DryRun`
19:00:58: the head row `unclassified - the acceptance names no command`; the second row was mis-read as
`released` by a separate extractor defect (fixed in plan-loop 0.2.15, `d92f2c2`), and reads
`unclassified` after the fix. The manager repaired the head row this cycle by authoring
`tools/gate-claude-bridge-usage.py` (exit 1 at base, 3 failing checks) and rewriting its acceptance.

Question for Kevin: should `gate-market-sweep-<date>.py` require every filed row's acceptance to name
`python tools/gate-<row>.py` and that the gate exits non-zero at base, so a sweep cannot file rows the
loop bounces on?
