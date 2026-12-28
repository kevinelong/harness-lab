# Evidence: Fleet Control Phase 4 attention polish and operational hardening (2026-12-28)

Row: `control-panel-phase-4-attention-and-hardening`

Plan: `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`, section 7 "Phase 4 — Attention polish + operational
hardening" (and section 5 rules 1-3: redundant state encoding, a fixed grid, motion as a transition). Shipped the
deep link, token rotation, request rate limit, audit view and reduced-motion halves of that phase.

## What changed

- `tools/control_ui.html`:
  - **Deep link**: `roomFromHash()` reads `location.hash` (`#room/<repo>`, `room=` also accepted) and
    `window.addEventListener('hashchange', applyHash)` opens the named room; opening a room from a tile writes
    the hash with `history.replaceState`, closing it clears the hash, and a link to a project the fleet does not
    know is refused with a toast rather than a blank room. `loadProjects` re-applies the hash after a refresh, so
    a link pasted before the token is entered still lands on its room.
  - **Token rotation control**: `<button id="rotateToken">` asks for confirmation, posts `/api/v1/token/rotate`,
    stores the new value in `sessionStorage` for this tab, aborts the old stream and reconnects with the new
    token, and says so in the toast.
  - **Audit view**: `<button id="auditBtn">` opens `#auditView` (`role="dialog"`, `aria-modal`, labelled, the
    list is `aria-live="polite"`), which fetches `/api/v1/audit` and lists every manager write newest first with
    its verb, device, time, repository/row and note (all escaped). Escape closes the audit view before the
    switcher and the room, and focus moves to its Close button.
  - **Transition motion + reduced motion**: tiles and rail cards get `border-color`/`box-shadow` transitions and
    the room overlay a short `room-in` fade (a transition, never a loop; the existing ACTIVE glyph breathing is
    unchanged). The `@media (prefers-reduced-motion:reduce)` block now sets `transition:none` and `animation:none`
    across the page, on top of turning the breathing glyph animation off.
- `tools/manager.py`:
  - `POST /api/v1/token/rotate` (bearer-gated): `rotate_device_token` replaces the calling device's registry
    record with a fresh random value (hash stored, label and expiry kept), returns the token once, and writes an
    audited `rotate` line; the previous value is refused on the next request because its hash is gone. The shared
    legacy `MANAGER_TOKEN` has no record to rotate and is refused by name.
  - `GET /api/v1/audit` (bearer-gated): `audit_entries()` reads the manager's own audit log (the same file every
    write verb appends to) newest first, mapping known repository paths back to fleet names; a bad or missing
    token is refused 401 before any data.
  - **Request rate limit**: the per-device 429 (and the per-source pairing 429) now carry a `Retry-After` header
    from `Tokens.retry_after()`, the seconds left in the one-minute window, and `_send` accepts extra headers.
  - `--selftest` adds three PASS lines: the audit view lists the committed manager writes and refuses a bad token;
    the token rotation endpoint issues a new token and refuses the old one; an excessive request rate is answered
    429 with Retry-After.
- `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`: status line and the Phase 4 section updated to implemented, naming
  what stays unbuilt (tailnet serving instructions, opt-in haptics/sound).

No existing manager verb, auth rule, API path or Phase 1-3 UI id was changed.

## Accessibility checklist (plan gate line)

- **Contrast**: unchanged palette (`--text` on `--panel`, `--muted` on `--panel`, `--urgent`/`--steer` chips as
  before); the audit view reuses the same variables.
- **Focus order**: the new header buttons sit in the existing header order; opening the audit view focuses its
  Close button and Escape closes the topmost overlay (audit → switcher → room); opening a room still focuses Back.
- **No colour-only encoding**: unchanged - every state keeps glyph + word badge; audit verbs are text chips.
- **Screen-reader labels**: `#auditBtn`, `#rotateToken` carry `aria-label`s, the audit dialog carries
  `role="dialog" aria-modal="true" aria-label`, and the list is `aria-live="polite"`.

## Checks run after the last edit

```
$ python tools/gate-control-phase4.py
gate: OK - Fleet Control Phase 4 links to a room, rotates the token, rate limits, serves the audit view, and honours reduced motion
(gate exit=0)

$ python tools/manager.py --selftest
selftest exit=0
PASS the per-device rate limit refuses past its window first=200 last=429
PASS an excessive request rate is answered 429 with Retry-After code=429 retry_after='59'
PASS the audit view lists the committed manager writes and refuses a bad token code=200 comments=6 bad=401
PASS the token rotation endpoint issues a new token and refuses the old one code=200 new=200 old=401 anon=401
(123 PASS lines, 0 FAIL lines)

$ python tools/gate-control-phase2.py
gate-control-phase2: PASS - chat and answers become committed comments with acted receipts; composer present
(gate exit=0)

$ python tools/gate-control-phase3.py
gate: OK - Fleet Control Phase 3 serves the phone layout, switcher, sticky summary, bottom composer, manifest and service worker
(gate exit=0)

$ python tools/check-docs.py --root .
check-docs: ok (exit 0)

$ node --check <extracted <script> block of tools/control_ui.html>
node syntax ok
```

## Measured in a real browser (headless Chromium, 1200x800)

A throwaway Playwright probe (not committed) started `manager.py`'s handler on an ephemeral loopback port with two
fixture projects (`alpha` idle, `beta` with a blocked row) and one audit entry, set the tab's token in
`sessionStorage`, and drove the real `/app` page:

```
navigate /app#room/beta   -> #room visible, #rTitle 'beta', location.hash '#room/beta'
location.hash='#room/alpha' -> #rTitle 'alpha'            (hashchange opens the linked room)
click #back               -> #room hidden, location.hash ''   (closing clears the link)
tiles=2
getComputedStyle(.tile).transitionProperty           = 'border-color, box-shadow, outline-color'
emulate reduced motion -> transitionProperty 'none', transitionDuration '0s', #room animationName 'none'
click #auditBtn -> #auditView visible, 1 .audit-row: 'COMMENT manager/probe · 2026-12-28T22:32:10+00:00 / beta · b-1 / Probe commit note.'
click #auditClose -> #auditView hidden
click #rotateToken (confirm accepted) -> sessionStorage fleet-token changed (43 chars),
  toast 'Token rotated — the previous value is refused', old token 401, new token 200
page errors: []
```

The probe also printed `auth refused: presented chars=43 sha256=7fdecdb9` when it replayed the retired token,
which is the log line for the expected 401.

## What is not built

The plan's Phase 4 line also names tailnet serving instructions and optional haptics/sound. Neither is in this
row's scope or declared files: `docs/REMOTE-ACCESS.md` already carries the serving notes and the page has no
sound/haptic opt-in, so the phase section records them as unbuilt rather than claiming them.
