# Evidence: control UX plan Phase 4 records tailnet serving and haptics/sound as built (2026-12-29)

Row: `the-control-ux-plan-records-phase-4-as-built`

Task: `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md` lines 355-358 still said
"The tailnet serving instructions and opt-in haptics/sound stay unbuilt", though
both halves landed on 2026-12-29 (`the-control-panel-documents-tailnet-serving`
at 7e6daa6 and `the-control-panel-opt-in-haptics-and-sound` at 19b2d20).

## What changed

- `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`, Phase 4 "Implemented" paragraph
  only: the "stay unbuilt" clause is replaced by the two landed rows and the docs
  they wrote - `docs/CONTROL-PANEL-TAILNET.md` (row
  `the-control-panel-documents-tailnet-serving`) and
  `docs/evidence/the-control-panel-opt-in-haptics-and-sound.md` (row
  `the-control-panel-opt-in-haptics-and-sound`).
- The rest of the paragraph is kept; one wording fix forced by the landed tailnet
  work: "the window keeps its loopback bind" became "the default bind stays
  loopback (a wide bind needs `MANAGER_ALLOW_NONLOOPBACK=1`)", which is what
  `tools/manager.py:3658` does today.
- Added this evidence file.
- `tools/gate-control-phase4-plan-doc.py` unchanged; it is the acceptance gate and
  now passes.

Claims in the new paragraph checked against the code they name, in this worktree:

```
$ grep -o 'id="\(soundToggle\|hapticsToggle\)"' tools/control_ui.html
id="soundToggle"
id="hapticsToggle"
$ grep -n MANAGER_ALLOW_NONLOOPBACK tools/manager.py
3658:    if a.host not in ('127.0.0.1', '::1') and not os.environ.get('MANAGER_ALLOW_NONLOOPBACK'):
3659:        sys.exit('refusing to bind %s without MANAGER_ALLOW_NONLOOPBACK=1 (tailnet address recommended)' % a.host)
$ grep -n pair-code tools/manager.py
109:# Letting a phone pair without pasting a long-lived token: `--pair-code` mints a short random code
```

## Checks run after the last edit

```
$ python tools/gate-control-phase4-plan-doc.py
gate: OK - the Phase 4 plan section records the tailnet doc and haptics/sound rows as built
(exit 0)

$ python tools/gate-control-tailnet-doc.py
gate: OK - Fleet Control tailnet serving instructions name the real bind guard, token flow and TLS boundary
(exit 0)

$ python tools/gate-control-haptics-sound.py
gate: haptics/sound toggles present, default off, reduced-motion silent, selftest PASS
(exit 0)

$ python tools/check-docs.py --root .
check-docs: 354 markdown file(s) under C:\Users\kevin\harness-lab-work\the-control-ux-plan-records-phase-4-as-built
check-docs: ok
(exit 0)
```

The plan gate was red at base before the edit, naming the same five problems the
acceptance lists (the "stay unbuilt" sentence and the four missing names), and is
green after.

## Not done, and why

Only the Phase 4 paragraph changed; the other in-tree occurrences of the phrase
(row specs, manager-cycle notes, `docs/STATE-2026-12-29.md`) are dated records and
are intentionally left as written.
