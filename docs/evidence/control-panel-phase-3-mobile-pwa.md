# Evidence: Fleet Control Phase 3 mobile layout and PWA (2026-12-28)

Row: `control-panel-phase-3-mobile-pwa`

Plan: `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`, section 7 "Phase 3 - Mobile + PWA" and section 4.2
"Mobile: one room at a time". Shipped the static and server halves of that phase.

## What changed

- `tools/control_ui.html`:
  - **Mobile layout**: a `@media (max-width:480px)` block gives the phone layout. It makes `#compactSummary`
    (`position:sticky; top:0`) a compact summary card spanning the room's viewport: state badge, project name,
    current row and heartbeat age (or the state reason), pending/blocked/done counts, and the latest result link.
    It also makes `#composerCard` the bottom composer: `position:fixed; left:0; right:0; bottom:0`, pinned to
    the bottom of the phone viewport with safe-area padding, while the room body reserves bottom padding so the
    conversation and results scroll beneath it and the composer stays above the keyboard.
  - **Project switcher**: button `id="switcher"` (hamburger, shown in the phone layout, in the room bar) with
    attention count badge `id="switcherBadge"`. The badge counts projects in an attention state (urgent / error /
    steer / review) other than the open room and hides at zero. The bottom-sheet panel `#switcherPanel` pins a
    "Needs you" section above the stable "All projects" list; each row shows glyph, name, reason/action and
    counts and opens that room. The first draft put the hamburger in the page header, which the room overlay
    covers on a phone; a 390x844 headless pass caught the click being intercepted, so the button lives in the
    room bar where the plan's wireframe puts it.
  - **PWA shell**: `<link rel="manifest" href="/app/manifest.webmanifest">`, theme-color meta,
    `navigator.serviceWorker.register('/app/sw.js', {scope: '/app'})`.
  - **Offline / reconnect**: `offline` listener sets the `#conn` chip to `offline` (and the SSE retry branch
    reports `offline` rather than `polling` while `navigator.onLine` is false); the `online` listener refreshes
    the snapshot and room, reconnects the SSE stream, and announces "Reconnected".
- `tools/manager.py`:
  - `GET /app/manifest.webmanifest` returns 200 `application/manifest+json` with `start_url: /app`,
    `display: standalone`, `scope: /app` and an SVG icon (`/app/icon.svg`), served without a token.
  - `GET /app/sw.js` returns 200 `text/javascript` with an `install` handler caching the app shell
    (`/app`, `/app/`, `/app/manifest.webmanifest`, `/app/icon.svg`), an `activate` handler that drops old caches,
    and a network-first `fetch` handler for `/app*` that falls back to the cache (API calls are left live).
    It carries `Service-Worker-Allowed: /app` so the worker's scope reaches the page served at `/app` (the
    manifest `start_url`, not a `/app/` subpath); without that header `/app` navigations would never be
    controlled by the offline shell.
  - `GET /app/icon.svg` returns the manifest icon, served without a token.
  - `--selftest` adds four checks: the manifest, the service worker, the service-worker scope header, and the
    icon, all fetched with no Authorization header.
- `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`: status line and Phase 3 section updated to implemented.

No existing manager verb, auth rule, API path or Phase 1/2 UI id was changed.

## Checks run after the last edit

```
$ python tools/gate-control-phase3.py
gate: OK - Fleet Control Phase 3 serves the phone layout, switcher, sticky summary, bottom composer, manifest and service worker
(gate exit=0)

$ python tools/manager.py --selftest
selftest exit=0
PASS the PWA manifest is served without a token and names standalone display code=200 type='application/manifest+json; charset=utf-8'
PASS the service worker is served without a token and caches the app shell code=200 type='text/javascript; charset=utf-8'
PASS the service worker allows the /app scope the page is served under allowed='/app'
PASS the manifest icon is served without a token code=200 type='image/svg+xml'
(120 PASS lines, 0 FAIL lines)

$ python tools/gate-control-phase2.py
gate-control-phase2: PASS - chat and answers become committed comments with acted receipts; composer present
(gate exit=0)

$ python tools/check-docs.py --root .
check-docs: 345 markdown file(s) under C:\Users\kevin\harness-lab-work\control-panel-phase-3-mobile-pwa
check-docs: ok (exit 0)

$ node --check /tmp/control_ui.js        # extracted <script> block
node syntax ok
```

## Measured in a real browser (headless Chromium, 390x844, is_mobile)

A throwaway Playwright probe (not committed) started `manager.py`'s handler on an ephemeral loopback port
with two fixture projects (alpha active with a current row, beta urgent) and drove the real `/app` page:

```
tiles=2  switcher_visible=true  badge='1'
summary_box={x:10,y:97.6,width:370,height:101.9}   summary_in_viewport=true
composer_box={x:0,y:629.9,width:390,height:214.1}  composer_pinned=true (629.9 + 214.1 = 844)
summary_text='Working | alpha | m15 · worker · heartbeat 12s ago | 3 pending | 0 blocked | 58 done | Latest result for alpha'
after scrolling #room to 900: composer y unchanged (stays pinned), summary y=0 (stays sticky)
switcher panel: 'NEEDS YOU | beta | blocked on a question · Unblock it | 3 pending · 1 blocked'
clicking beta opens room 'beta · v0.19.0'; badge becomes 0 and hidden
context offline -> #conn 'offline'; online -> #conn 'live'
navigator.serviceWorker.ready scope = http://127.0.0.1:<port>/app ; controller=true after reload
reload while offline -> shell served from cache, title 'Fleet Control', #conn 'offline'
```

This covers the plan's Phase 3 gate items that are checkable without a physical keyboard: at 390x844 the compact
summary is fully inside the first viewport, the switcher is reachable from the room and switches projects, the
bottom composer is pinned at the bottom edge and remains fixed when the room scrolls, and the service worker
answers an offline reload with the cached shell. The virtual-keyboard resize itself was not simulated (no device
emulation keyboard); the composer is `position:fixed; bottom:0`, which is the CSS contract the plan's
"keyboard-open layout keeps composer visible" relies on.
