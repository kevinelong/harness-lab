# Evidence: Fleet Control opt-in haptics and sound (2026-12-29)

Row: `the-control-panel-opt-in-haptics-and-sound`

Plan: `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`, section 5 rule 6 ("Sound/haptics off by default, opt-in
per device; a single chime only for URGENT transition, never for normal completions") and Phase 4 ("optional
haptics/sound", the half left unbuilt when `control-panel-phase-4-attention-and-hardening` landed).

## What changed

- `tools/control_ui.html`:
  - Two header checkboxes, `id="soundToggle"` and `id="hapticsToggle"`, each with an `aria-label`, **unchecked in
    the markup and read as default off**: `alertPrefs.sound` is `localStorage.getItem('fleetcontrol.sound') === 'on'`
    and `alertPrefs.haptics` is `localStorage.getItem('fleetcontrol.haptics') === 'on'`, so a missing or `'off'`
    value is false. Ticking a box writes `'on'`/`'off'` under `fleetcontrol.sound` / `fleetcontrol.haptics` per
    device (localStorage), and the boxes are restored from those keys on load.
  - **Haptics**: `hapticTap()` calls `navigator.vibrate(60)` only when the haptics preference is on, the browser
    exposes `navigator.vibrate`, and reduced motion is not active.
  - **Sound**: `soundChime()` plays one short two-note WebAudio tone (880 Hz then 1174.66 Hz, ~0.2 s, sine) through
    a context built with `new (window.AudioContext || window.webkitAudioContext)()`. **User gesture requirement**:
    browsers refuse to start audio without one, so the context is created (and a suspended context resumed) from
    the toggle's own change gesture and from a `pointerdown` listener; a chime that arrives while the context is
    not `running` is skipped rather than forced.
  - **Event-only firing**: `attentionEvent()` compares each project's needs-you state (`needsYou`: urgent, error,
    steer, review - the attention rail's set) against the previous snapshot and reports an event only when a
    project enters or changes within that set; the first snapshot is a baseline, not an event. `render()` calls
    `attentionAlert()` only on such a transition. There is no timer, poll or loop that fires haptics or sound.
  - **Reduced-motion silence**: `reducedMotion()` reads `matchMedia('(prefers-reduced-motion: reduce)')`, and both
    `attentionAlert()`, `hapticTap()` and `soundChime()` return without vibrating or creating a tone while it
    matches.
- `tools/manager.py`: `--selftest` gains three PASS lines over `tools/control_ui.html`:
  - the sound toggle defaults off (`fleetcontrol.sound` read as off, checkbox unchecked) and creates audio from a
    user gesture;
  - the haptics toggle defaults off (`fleetcontrol.haptics` read as off, checkbox unchecked) and calls
    `navigator.vibrate(`;
  - the sound and haptics alerts stay silent under `prefers-reduced-motion` and fire only on an attention
    transition, never a timer.
- `tools/gate-control-haptics-sound.py`: unchanged (the row's declared gate).

No existing verb, API path, auth rule or Phase 1-4 UI id was changed.

## Checks run after the last edit

```
$ python tools/gate-control-haptics-sound.py
gate: haptics/sound toggles present, default off, reduced-motion silent, selftest PASS
(gate exit=0)

$ python tools/manager.py --selftest
selftest exit=0 (126 PASS, 0 FAIL)
PASS the sound toggle defaults off (fleetcontrol.sound read as off, checkbox unchecked) and creates audio from a user gesture tag='<input id="soundToggle" type="checkbox" aria-label="Sound alert for an event needing attention">'
PASS the haptics toggle defaults off (fleetcontrol.haptics read as off, checkbox unchecked) and calls navigator.vibrate( tag='<input id="hapticsToggle" type="checkbox" aria-label="Haptic alert for an event needing attention">'
PASS the sound and haptics alerts stay silent under prefers-reduced-motion and fire only on an attention transition, never a timer

$ python tools/gate-control-phase2.py
gate-control-phase2: PASS - chat and answers become committed comments with acted receipts; composer present

$ python tools/gate-control-phase3.py
gate: OK - Fleet Control Phase 3 serves the phone layout, switcher, sticky summary, bottom composer, manifest and service worker

$ python tools/gate-control-phase4.py
gate: OK - Fleet Control Phase 4 links to a room, rotates the token, rate limits, serves the audit view, and honours reduced motion

$ python tools/check-docs.py --root .
check-docs: ok (exit 0)

$ node --check <extracted <script> block of tools/control_ui.html>
node syntax ok
```

## Measured in a real browser (headless Chromium, throwaway Playwright probe, not committed)

The probe served `tools/control_ui.html` from a fake `http://fleet.test/app` (mocked `/api/v1/projects` and
`/api/v1/stream`), stubbed `navigator.vibrate` and `window.AudioContext` to record calls, and drove the page:

```
defaults: sound checked=False haptics checked=False vib=0 audio_ctx=0 audio_starts=0
initial localStorage: sound=None haptics=None
after opt-in: sound='on' haptics='on' audio_ctx=1
urgent transition (idle -> urgent, click Refresh): vib=[60] audio_starts=2
steady urgent refresh (no state change): vib=[60] audio_starts=2
reduced-motion transition (urgent -> error, emulate reduced_motion='reduce'): vib=[60] audio_starts=2
after reduced-motion off, re-entry (idle -> steer): vib=[60, 60] audio_starts=4
pageerrors: []
```

So: both toggles start off with no stored preference and nothing fires on load; opting in stores `'on'` under the
two keys and the toggle gesture creates the audio context once; a project entering the needs-you state fires one
vibration and one chime; an unchanged refresh fires nothing; a transition under `prefers-reduced-motion: reduce`
fires nothing; normal motion fires again on the next transition.
