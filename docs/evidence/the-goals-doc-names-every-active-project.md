# Evidence - the-goals-doc-names-every-active-project (2026-12-18)

## Change

- `docs/GOALS-AND-LOOP-STRATEGY-2026-12-17.md`: the active projects table now names every active
  project in `devloop.json` by path (added rust_lessons, sim, tile-lab, model-pack-safety,
  local-video-models, local-voice-models, kevin-long-resume-project, freecad-keeper, quotes, micro,
  tek-tube, zimage-native, goproverbs, ace-shot-diagrams, and the `noRounds`-prefixed zimage-scenes),
  and the harness-lab checkers row lists `check-goals-doc.py`.
- `tools/check-docs.py`: on the harness-lab tree (when `devloop.json` and the goals doc are both
  present) it runs `tools/check-goals-doc.py --root <root>` and propagates any failure; on a tree
  without them it prints `check-docs: check-goals-doc skipped ...` and continues. This wires the new
  check into the repository's existing docs gate (`devloop.json` harness-lab test/sweep).
- `tools/check-goals-doc.py`: already on trunk from `the-goals-doc-row-check-fails-at-base`; unchanged
  here (it failed at base with 14 missing active projects and now passes).

## Acceptance, run 2026-12-18

Command: `python tools/check-goals-doc.py --root .`

```
check-goals-doc: ok
```

Exit code: 0.

Command: `python tools/check-goals-doc.py --selftest`

```
check-goals-doc: selftest ok (missing-project, nonexistent-path, and clean fixtures)
```

Exit code: 0.

Command: `python tools/check-docs.py --root .`

```
check-docs: 257 markdown file(s) under C:\Users\kevin\harness-lab-work\the-goals-doc-names-every-active-project
check-docs: ok
```

Exit code: 0.

Command: `python tools/check-claims.py --root .`

```
check-claims: 27 marked claim(s) under C:\Users\kevin\harness-lab-work\the-goals-doc-names-every-active-project
check-claims: ok
```

Exit code: 0.

## Wiring proven in both directions (temporary fixture, 2026-12-18)

A temporary root with `devloop.json` (projects alpha, beta), a goals doc naming only alpha, and
copies of `tools/check-docs.py` + `tools/check-goals-doc.py`:

- goals doc missing beta: `check-docs.py --root <tmp>` exit 1, printing
  `FAIL check-goals-doc: FAIL - active project beta (...) is not named in docs/GOALS-AND-LOOP-STRATEGY-2026-12-17.md`.
- goals doc naming both: `check-docs.py --root <tmp>` exit 0, `check-docs: ok`.

At base before this change, `python tools/check-goals-doc.py --root .` exited 1 with 14 missing
active projects (recorded in `docs/evidence/the-goals-doc-row-check-fails-at-base.md`).
