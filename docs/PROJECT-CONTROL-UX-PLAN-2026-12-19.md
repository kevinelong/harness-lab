# Project control UX plan (2026-12-19)

A chat-like remote control surface for the project fleet: every active project is a
room you can type into, a tile in a desktop grid, and a compact card on mobile.
Attention is encoded the way desktop operating systems have learned to encode it:
redundantly, calmly, and only when it is actually useful.

Status: **Phase 0, Phase 1 and Phase 2 implemented 2026-12-19** (`tools/manager.py`, `tools/control_ui.html`,
`tools/manager-loop.ps1`); **Phase 3 implemented 2026-12-28**; **Phase 4 implemented 2026-12-28**.

## 1. What we already have

- `tools/manager.py` — loopback HTTP service with bearer-token auth and safe verbs:
  `repos`, `rows`, `last`, `report`, `unblock`, `add`, `comment`. It already has a
  static browser page and a device-token flow. Transport is expected to be a tailnet
  or tunnel; it binds loopback by default.
- `tools/manager-mcp.py` — the same verbs as MCP tools for a session at the desk.
- `tools/worker-dashboard.ps1` — generated, read-only `dashboard.html` table. It
  discovers projects, regenerates their `PLAN.json` views, reads `plan-state.ts dump`,
  and shows version, running row, heartbeat age, data age, counts and links.
- Per-project state: `docs/rows/*.json`, `docs/PLAN.json` (view), the plan-state
  SQLite store, `logs/plan-heartbeat.json`, `logs/fleet-round.log`, manager notes,
  open PRs, `docs/reviews/`.
- Existing management loop: `manager-loop.ps1` / `manager.py` cycle, fleet round,
  worker claims, and the two-worker machine cap.

The plan should extend this surface, not create a second management system.

## 2. Research: what desktop operating systems already solved

### Windows taskbar (Microsoft UX guidelines)

- **Overlay icons** are for temporary, useful status on an app that already has
  desktop presence. Do not overlay ordinary status; remove the overlay when the
  problem is resolved. Standard overlays exist for warning, error, blocked/offline.
- **Progress bars** are for a specific, continuous task the user would monitor
  while in other programs — not for permanent background activity.
- **Flashing** is reserved for *immediate* attention needed to keep an ongoing task
  running. Use it sparingly; never flash for "there is something you could read".
  Microsoft explicitly says: do not animate or rapidly change status icons.
- **Snap layouts / Snap groups** let people arrange windows into a known grid and
  restore that group later. Its value is that arrangement is remembered, not that
  the system chooses it every time.

### macOS Dock and Stage Manager

- The Dock is the persistent per-app presence; badge counts and bounce requests are
  attention, with the bounce meant to be a request for attention, not decoration.
- **Stage Manager** keeps the current app centered and parked recent apps on the
  left; you click one to bring it back, and groups restore together. That is the
  direct model for "maximise one tile, keep the others parked and one click away".
- Mission Control / Spaces provide an overview and separate desktops per context,
  but also teach the cost: a hidden window list is a different mode, not something
  people should need to enter to find out what needs them.

### Mobile and conversation patterns

- On phones, a bottom sheet or a hamburger project switcher plus a single-column
  detail view beats shrinking a desktop grid. Keep one project's summary above the
  fold; push history, results and questions below the fold.
- A persistent badge on the switcher is the mobile taskbar: the user can always see
  that another room needs them without scanning every project.
- Chat rooms work because messages are durable and async. The user's message must
  show a delivery state — queued, seen by the manager, acted on, answered — rather
  than pretending the agent is synchronously typing back.

### Accessibility and attention

- Never use colour alone. Every state needs shape/icon, text and position too.
- Do not animate constantly. Use motion only on a state transition, and honour
  `prefers-reduced-motion`.
- Do not indicate "problem solved" with a permanent green badge; remove the
  attention state instead (the Windows guidance says this directly).
- Stable spatial positions matter: moving tiles destroy muscle memory. Put changing
  urgency in a fixed attention rail and on the tile's own badge, not by reshuffling
  the grid.

Sources: [Taskbar - Win32 apps (Microsoft Learn)](https://learn.microsoft.com/en-US/windows/win32/uxguide/winenv-taskbar),
[Organize your desktop with Snap layouts (Microsoft)](https://www.microsoft.com/en-us/windows/learning-center/organize-desktop-snap-layouts),
[Organize your Mac desktop with Stage Manager (Apple Support)](https://support.apple.com/guide/mac-help/use-stage-manager-mchl534ba392/mac).

## 3. Product model

### 3.1 One room per project

A project is a room with four layers, in this order of importance:

1. **Now** — state, current row, heartbeat age, version, queue counts.
2. **Needs you** — urgent blocked questions and non-urgent steering decisions.
3. **Recent results** — links to the last 3 commits/PRs, evidence notes, screenshots
   or reports, each with a timestamp and a one-line outcome.
4. **Conversation** — what you typed, what the manager/worker answered, and what
   became a committed row, comment or note.

The input box is bound to the room currently in focus. It is not a global chat.
Before sending, the composer shows the project name: `Message first-circle…`.
This avoids the most common remote-control failure: an instruction landing in the
wrong repository.

### 3.2 Typed actions, not only free text

Free text is the default and becomes a manager comment/steering message (the
existing `comment` verb). A leading `/` exposes the allowlisted verbs with autocomplete:
`/add`, `/unblock`, `/merge`, `/pause`, `/queue`, `/report`. Unknown slashes stay
plain text. Every action writes through `manager.py`'s audited verbs and shows the
resulting path/commit/PR in the conversation.

### 3.3 Open questions

A question is structured, not just a sentence in a log:

```json
{
  "id": "q-20261219-01",
  "project": "first-circle",
  "created": "2026-12-19T10:02:00Z",
  "urgency": "urgent | steer",
  "title": "Should wave-clear card show best combo?",
  "body": "The row can show earned score, accuracy and best combo. The existing card omits combo.",
  "options": ["yes", "no", "clarify"],
  "links": ["docs/rows/m15-wave-clear-stats-card.json"],
  "answer": null
}
```

The UI renders a question card with the options as buttons plus a free-text field.
An answer is written as an audited manager comment/steering record and marked
answered; the card collapses to "answered at HH:MM by you" with a link to the
resulting comment. Questions come from the manager's notes or a small structured
`docs/questions/*.json` in each project; the manager loop is the place that turns
them into work or dismisses them.

## 4. Layout plan

### 4.1 Desktop: the grid is the home screen

- **All active projects on screen at once** at 1440×900 for up to 12 tiles. Use a
  CSS grid (`repeat(auto-fill, minmax(300px, 1fr))`) with 16px gutters. Scroll only
  if there are more projects than fit; the grid never paginates.
- **Persistent order**: alphabetical or user-dragged order is stored per device and
  never changes because a project became urgent. Urgency lives in the attention rail
  and badge.
- **Fixed attention rail** across the top (like the system tray, but expanded):
  up to three cards, ordered urgent → steer → review. If there are none it collapses
  to a thin "all quiet" line. This is where "what needs me?" is answered without
  scanning the grid.
- **Tile anatomy** (compact):
  - project name + version, stable top-left;
  - attention glyph + state label, top-right;
  - one-line "Now" (current row or `idle`), with heartbeat age only when running;
  - a thin progress bar only for a row with known steps (e.g. 2/5 gates);
  - counts: `3 pending · 0 blocked · 58 done`;
  - last result link and open-question count;
  - one-line composer at the bottom, expanding on focus.
- **Tile interactions**:
  - single click focuses the room; tile ring shows focus;
  - double click or Enter on the focused tile maximizes;
  - maximize is a route/overlay: full room with Timeline, Results, Questions, Composer;
    Escape or a back affordance returns to the grid with scroll/focus/scroll position
    and composer draft preserved;
  - a drag handle reorders tiles (persisted), never automatic;
  - keyboard: arrows move focus, Enter opens, `m` maximizes, `Esc` minimizes, `/`
    focuses the composer, `1..9` jumps to the nth pinned project.
- **Minimized/zoomed state** is local + per-device (last used), not a fleet fact.

### 4.2 Mobile: one room at a time

- **Top bar**: hamburger (project switcher), current project name, attention glyph,
  and a small count badge if any other project needs attention.
- **Project switcher** is a bottom sheet/panel: each project row has name, state
  glyph, one-line action needed and count. A "Needs you" section is pinned at the
  top; the rest keep stable order.
- **Compact summary** is a fixed card at the top: state, current task, heartbeat
  age, queue counts, latest result link. It must fit in the first viewport without
  scrolling; only the conversation/results scroll.
- **Bottom composer** stays pinned above the keyboard. The send button names the
  project. Slash actions open a compact picker; questions use inline option chips
  rather than a second page.
- **PWA**: installable, responsive offline shell; data is fetched live; reconnect
  banner rather than a blank screen. No separate native app needed first.

### 4.3 Wireframe

```
Desktop (grid)                                    Desktop (maximised)
+------------------------------------------------+  +----------------------------------------+
| Attention: [URGENT first-circle · Q1] [steer]  |  | < first-circle   URGENT  v0.19.0      |
+----------------------+-------------------------+  | [Now] [Results] [Questions]            |
| first-circle   URG | fc              idle    |  |   Row m15 · working · heartbeat 12s    |
| m15 working 3/5   | no pending rows          |  |   Q: best combo?  (yes) (no) (clarify) |
| ...                | ...                      |  |   Results: PR #17, commit 6ad6edb ...  |
| [Message first-c..]| [Message fc...]          |  |   Timeline                              |
+----------------------+-------------------------+  |   you: ...  manager: ...                |
| lumen            steer| iimage         review  |  |   [Message first-circle...        Send] |
| P03: queue edits?   | PR #36 ready             |  +----------------------------------------+
+----------------------+-------------------------+

Mobile (room)
+------------------------------+
| ☰  first-circle   ⚠ 1        |  <- badge on hamburger for other projects
| [URGENT] m15 waiting on you  |
| 3 pending · 0 blocked · 58 done|
| Latest: PR #17  (open)       |
+------------------------------+
| Q: best combo?               |
| (yes) (no) (clarify)         |
|                              |
| Timeline ...                 |
|                              |
+------------------------------+
| Message first-circle…   Send |
+------------------------------+
```

## 5. Attention states

The state is derived deterministically from facts; an LLM may *explain* a state,
but must not invent it. `heartbeat_age`, `row_status`, `open_questions`,
`blocked_reasons`, `pr_state` and `manager_question` are inputs.

| state | meaning | colour | shape/icon | position | motion | text | user action |
|---|---|---|---|---|---|---|---|
| **URGENT — needs you** | completely blocked, a decision/auth/merge holds the work; includes failed/blocked row and stale worker needing a human | red `#D64545` | stop octagon with `!` (or count badge) | pinned first in attention rail; tile outline; mobile hamburger badge | one-time 2-cycle 1.06 scale/glow on transition only (never continuous), reduced-motion = static; optional single haptic on mobile | "Needs you: <reason>" + question | Answer question, unblock, or open room |
| **STEER — nudge non-urgent** | work continues or is paused at a choice; a modicum of steering would improve direction | amber `#D99A1A` | half-filled circle / `~` | after urgent in rail; secondary outline; tile glyph | none | "Steer: <choice>" | Pick an option or type guidance |
| **REVIEW — result ready** | a PR/result is ready for a human look or merge, not blocking a running worker | blue `#3B82F6` | PR/eye glyph | after steer in rail, and in the room's Results tab | none | "Review: PR #17" | Open PR/evidence or merge |
| **ACTIVE — working** | a live worker with a fresh heartbeat is on a row | teal/green `#2E9E5B` | filled dot + optional progress ring/bar; heartbeat age | tile stays in its stable grid position | subtle 2s opacity breathing on the dot **only** while fresh; reduced-motion = static | "Working: m15 (12s)" | none needed; watch progress |
| **IDLE — ready** | queue empty/clean, nothing to do | neutral slate `#6B7280` | hollow circle / short dash | stable grid position | none | "Idle — no pending rows" | none; optionally "/add" a row |
| **ERROR/STALLED — trouble** | heartbeat stale, worker dead, gate broken, or auth expired | red-orange `#C2410C` (same urgent family) | warning triangle `!` | urgent rail, labelled "trouble" rather than "question" | one-time pulse only; static after | "Stalled: heartbeat 41m old" | Restart/steer |

Rules:

1. **Redundancy**: every state has colour + shape/glyph + text + position. A
   grayscale or colour-blind screenshot must still be readable.
2. **One attention rail**: urgent > steer > review. Tiles do not sort themselves.
3. **Motion is an event, not a property**: only a state change animates; nothing
   pulses continuously except a very quiet ACTIVE heartbeat dot, and that is
   disabled with reduced-motion. No flashing taskbar-style attention loops unless
   the user explicitly enables alerts.
4. **No solved badges**: when the last question is answered, remove the badge. Do
   not keep a green "done" overlay.
5. **Badge counts**: one number on the switcher (mobile) and the room glyph; count
   open urgent + steer questions, not unread chatter.
6. **Sound/haptics off by default**, opt-in per device; a single chime only for
   URGENT transition, never for normal completions.

Do not use the words "blocked" vs "steerable" as raw database values in the UI.
Translate: "Needs you" (urgent), "Steer" (non-urgent), "Ready for review",
"Working", "Idle", "Stalled".

## 6. How the chat/steering actually works

```mermaid
flowchart LR
  U[User typing in room] -->|POST message| API[manager.py HTTP API\nbearer token + audit]
  API --> Q[(fleet.db\nmessages, questions, receipts)]
  API --> C[manager comment/row verbs]
  C --> R[docs/reviews + docs/rows\ncommitted/pushed]
  M[manager loop cycle] --> Q
  Q --> M
  M -->|brief/steering| W[worker claim + run]
  W -->|result commit / PR| S[result index]
  S --> API --> UI[Desktop grid / mobile PWA]
  Q -. SSE live updates .-> UI
```

- **Send**: UI appends optimistically with a client id, then `POST /api/v1/projects/:repo/messages`.
  Server writes the message once (idempotent on client id), returns a receipt
  (`queued`).
- **Pickup**: the manager loop, at the start of its next cycle, reads unread messages
  and questions. It records `seen` and either answers, converts into a committed
  comment/row (existing verbs), or steers the running worker. The receipt becomes
  `acted` with a link, or `answered`.
- **Human-visible echo**: the room timeline shows the verbatim message and the
  manager's resulting note/commit link. If a message cannot be acted on (round
  live, no matching row), the timeline says why, in the room, not in a log file.
- **Questions**: `/api/v1/projects/:repo/questions/:id/answer` writes an audited
  comment and marks answered. Answers are idempotent and include the chosen option
  plus free text.
- **No direct shell**: free text never runs a command. Slash actions are the existing
  allowlisted verbs plus `merge` (only for a named PR with a mergeable state) and
  `pause` (a manager flag); every write is audited with the device name as the
  existing MCP/HTTP path already does.

### Read model / API

| endpoint | use |
|---|---|
| `GET /api/v1/projects` | one snapshot per project: version, counts, state, current row, heartbeat age, 3 newest results, open question count |
| `GET /api/v1/projects/:repo` | full room: recent results, questions, last N timeline messages |
| `GET /api/v1/stream` (SSE) | events: `project.updated`, `message.receipt`, `question.added/answered`, `attention.changed`; reconnect with `Last-Event-ID` |
| `POST /api/v1/projects/:repo/messages` | chat text/slash action; idempotency key required |
| `POST /api/v1/projects/:repo/questions/:id/answer` | answer a structured question |
| existing manager verbs | kept unchanged; UI calls them or server proxy does |

The collector runs inside `manager.py` (or a child process it owns), reading
`docs/PLAN.json` after the existing `plan-status -Regenerate`, the plan-state store,
`logs/plan-heartbeat.json`, git/PR status and review notes. It should prefer durable
event data over scraping; every derived state carries the source timestamp so stale
data is visible (the current dashboard's "Data" column idea).

## 7. Delivery phases

### Phase 0 — Contract (small, testable, no UI risk)
- Define the snapshot schema + attention state function with unit tests over fixture
  facts: fresh heartbeat, stale heartbeat, blocked row without question, question,
  review PR, empty queue.
- Define `messages`, `questions`, `receipts` tables in the existing manager DB.
- Extend `manager.py --selftest` for idempotent send, auth refusal, and answer
  routing. Gate: existing checks pass.

### Phase 1 — Read-only desktop grid + room
- Serve static PWA from manager.py at `/app` (bearer token via existing device flow).
- Grid, tile anatomy, attention rail, maximize/minimize, results links, question
  cards (read-only), keyboard navigation, persistence of order/focus per device.
- Gate: a headless browser test with fixture snapshots checks all projects visible at
  1440×900, maximize/minimize preserves focus, and colour-blind/grayscale screenshot
  distinguishes states by glyph/text.

### Phase 2 — Write path and chat (implemented 2026-12-19)
- Composer per room (`id="composer"`), queued send with a client id, inline question option buttons plus a
  free-text answer, and timeline links to the resulting committed comment, receipt state and reason.
- Manager loop drain pass (`manager.py --drain-control`, called at the start of each cycle): queued messages and
  unanswered question answers become the existing audited `comment` verb (committed under `docs/reviews`), and
  the receipt becomes `acted` with `result_path`/`result_commit`. A live round keeps the receipt `queued` with
  `receipt_note` naming the live row, and the next cycle retries; repeating the pass writes nothing.
- Gate: `python tools/gate-control-phase2.py` (send → manager comment commit → receipt acted round-trip in the
  selftest fixture root, and the composer check).
- Worker-brief steering lines remain for Phase 3+; they are not needed for the commented audit trail.

### Phase 3 — Mobile + PWA (implemented 2026-12-28)
- Mobile layout, hamburger switcher with badge, sticky compact summary, bottom
  composer, offline shell/reconnect.
- Implemented: a `@media (max-width:480px)` phone layout makes `#compactSummary` a sticky compact summary card
  (state, current row, heartbeat, counts, latest result) and `#composerCard` a fixed bottom composer above the
  keyboard; `#switcher` with `#switcherBadge` opens a bottom-sheet project switcher with a "Needs you" section
  pinned above the stable project list; `<link rel="manifest" href="/app/manifest.webmanifest">` and
  `navigator.serviceWorker.register('/app/sw.js')` install the PWA shell. `manager.py` serves
  `/app/manifest.webmanifest` (standalone display, start_url `/app`), `/app/sw.js` (install handler caching the
  app shell, fetch handler, network-first for `/app*` only) and `/app/icon.svg` without a token; the page's
  `offline` / `online` listeners flip the connection chip and re-fetch the snapshot and stream on reconnect.
- Gate: `python tools/gate-control-phase3.py` (static phone-layout, switcher, summary, composer, manifest and
  service-worker checks plus the `manager.py --selftest` PWA PASS lines and `docs/evidence/control-panel-phase-3-mobile-pwa.md`).

### Phase 4 — Attention polish + operational hardening (implemented 2026-12-28)
- Transition motion, reduced-motion, optional haptics/sound, deep links, tailnet
  serving instructions, token rotation UI, rate limiting, audit view.
- Implemented: the page's transition motion is event motion only (border/box-shadow transitions on tiles and rail
  cards, a short room-open fade) and the `@media (prefers-reduced-motion:reduce)` block sets `transition:none` and
  `animation:none` across the page. Deep links read `location.hash` (`#room/<repo>`) and a `hashchange` listener
  opens the named room, falling back to the grid when the hash clears; opening or closing a room keeps the hash in
  step. `#rotateToken` posts `/api/v1/token/rotate`, stores the fresh token in this tab and reconnects the stream;
  the `Audit` button opens `#auditView`, which fetches `/api/v1/audit` and lists the manager writes newest first
  (Escape closes it). `manager.py` serves `POST /api/v1/token/rotate` (a new token is returned once, the calling
  value is refused on the next request) and `GET /api/v1/audit` (both bearer-gated), and answers a rate-limited
  caller with 429 plus a `Retry-After` header naming the seconds left in the one-minute per-device window. The
  tailnet serving instructions landed as `docs/CONTROL-PANEL-TAILNET.md` (row
  `the-control-panel-documents-tailnet-serving`), which records the loopback default `127.0.0.1:8765`, the
  `MANAGER_ALLOW_NONLOOPBACK=1` bind guard, per-device tokens and `--pair-code`, and `tailscale serve` as the TLS
  front for the plain-HTTP manager. Opt-in haptics/sound landed as two header checkboxes (`#soundToggle`,
  `#hapticsToggle`) that default off per device, fire only on an attention transition and stay silent under
  reduced motion (row `the-control-panel-opt-in-haptics-and-sound`,
  `docs/evidence/the-control-panel-opt-in-haptics-and-sound.md`). The default bind stays loopback (a wide bind
  needs `MANAGER_ALLOW_NONLOOPBACK=1`), every data path stays bearer-required, there is no shell path and the verb
  surface is origin-free, and the selftest proves the token, audit and rate-limit paths.
- Gate: `python tools/gate-control-phase4.py` (deep-link, rotation-control, audit-view and reduced-motion static
  checks on the page; the `/api/v1/token/rotate`, `/api/v1/audit` and `Retry-After` checks on the server; the three
  `manager.py --selftest` Phase 4 PASS lines; `docs/evidence/control-panel-phase-4-attention-and-hardening.md`).

## 8. Recommendation

Build this as **one extension of `manager.py`** (API + static PWA), not a new daemon,
because the manager already owns the verbs, tokens, audit and loop. Start with
Phase 0+1 because that alone replaces the generated table with a live grid and
recent-results links; chat and question answering are Phase 2 and are where remote
steering becomes genuinely interactive. Keep the generated `dashboard.html` as a
fallback until the hosted view has a week of stability.

The single most important UX decision is the attention model: **urgent (red
stop-octagon) and steer (amber half-circle) live in a fixed rail and on stable
tiles; the grid never reshuffles; motion is a transition, never a loop; and colour
is always backed by glyph and words.** That is the Windows taskbar / macOS Dock
lesson applied without the noise: a bounded, glanceable demand for attention rather
than a wall of badges.
