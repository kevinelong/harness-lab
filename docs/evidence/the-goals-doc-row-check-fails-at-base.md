# Evidence - the-goals-doc-row-check-fails-at-base (2026-12-17)

## Change

Added `tools/check-goals-doc.py`, the acceptance command the head row
`the-goals-doc-names-every-active-project` names. It reads `devloop.json` and
`docs/GOALS-AND-LOOP-STRATEGY-2026-12-17.md` and fails when:

1. an active project in `devloop.json` (a project whose path does not start with a
   `noRounds` prefix, the same rule `tools/rounds.ps1` applies) is not named by path in
   the strategy doc; or
2. a backticked absolute path in the strategy doc does not exist on disk (placeholders
   containing `<`, `>`, `*`, `{` or `}` are skipped).

`--selftest` builds a temporary fixture and proves the missing-project direction, the
nonexistent-path direction, and the clean passing case, including that a `noRounds`
project need not be named.

## Acceptance, run 2026-12-17

Command: `python tools/gate-goals-doc-row.py`

```
gate-goals-doc-row: OK - tools/check-goals-doc.py exists, exits 1 at base, and --selftest exits 0
```

Exit code: 0.

Command: `python tools/check-goals-doc.py --selftest`

```
check-goals-doc: selftest ok (missing-project, nonexistent-path, and clean fixtures)
```

Exit code: 0.

Command: `python tools/check-goals-doc.py --root .`

Exit code: 1. It names 14 active projects missing from the strategy doc at this base
(rust_lessons, sim, tile-lab, model-pack-safety, local-video-models, local-voice-models,
kevin-long-resume-project, freecad-keeper, quotes, micro, tek-tube, zimage-native,
goproverbs, ace-shot-diagrams); `zimage-scenes` is skipped because its path starts with
the `C:\Users\kevin\ai_bench` `noRounds` prefix. Naming every active project and keeping
all doc paths existent is the head row's work.
