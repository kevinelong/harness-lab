# Evidence: Fleet Control Phase 2 write path (2026-12-19)

Row: `control-panel-phase-2-chat-and-questions`

## What changed

- `tools/manager.py`:
  - `drain_control(name, root)` consumes queued `project_messages` and queued `question_answers` through the
    existing `comment()` verb (same `docs/reviews/<row|fleet>-<hash>.md` path, commit and audit line), then sets
    the receipt to `acted` with `result_path`, `result_commit` and `acted_at`.
  - While a round is live (`live_claim(root)`), nothing is written from the queue: receipts stay `queued` and
    `receipt_note` names the live row; the next pass retries. Permanent 400 refusals become `refused` with the
    reason. Repeating a pass selects no acted rows and writes nothing.
  - A Phase 1 state database is migrated in place (new `receipt_note` on `project_messages`; new
    `receipt`, `receipt_note`, `result_path`, `result_commit`, `acted_at` on `question_answers`).
  - `--drain-control <repo-name-or-path>` CLI used by `manager-loop.ps1`; `project_questions` now carries
    `answer_receipt`, `answer_path` and `answer_commit`; `project_room` carries `receipt_note`.
  - `--selftest` adds six checks (three required by the gate, plus repeat, live-round delay and delayed retry).
- `tools/manager-loop.ps1`: calls `manager.py --drain-control <repo-path>` at the start of each non-dry-run cycle
  and logs `acted/refused/queued` when anything was in the queue.
- `tools/control_ui.html`: per-room `form id="composer"` posting `{client_id, text, row}` to
  `/api/v1/projects/<repo>/messages`, inline question option buttons plus free-text answer posting to
  `/api/v1/projects/<repo>/questions/<id>/answer`, and timeline receipts with `result_path`/`result_commit` links
  and `receipt_note` reasons.
- `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`: status and Phase 2 section updated.

## Checks run after the last edit

```
$ python tools/gate-control-phase2.py
gate-control-phase2: PASS - chat and answers become committed comments with acted receipts; composer present
(gate exit=0)

$ python tools/manager.py --selftest
selftest exit=0
PASS a chat message becomes a committed manager comment path='docs/reviews/fleet-621851ee.md' commit='9c48cfb' drain={'ok': True, 'acted': 2, 'refused': 0, 'queued': 0, ...}
PASS an answer becomes a committed manager comment path='docs/reviews/fleet-84a21357.md' commit='281591a' answer='yes'
PASS a message receipt becomes acted with a result link receipt='acted' path='docs/reviews/fleet-621851ee.md' commit='9c48cfb'
PASS a repeated drain writes nothing again={'ok': True, 'acted': 0, 'refused': 0, 'queued': 0, 'items': []}
PASS a message sent during a live round stays queued with the reason receipt='queued' note='a round is live on a-live-row; the message waits until it ends' ...
PASS the delayed message is acted on once the round ends receipt='acted' path='docs/reviews/fleet-fe8aaaac.md'
(97 PASS lines, 0 FAIL lines)

$ python tools/check-docs.py --root .
check-docs: 267 markdown file(s) under C:\Users\kevin\harness-lab-work\control-panel-phase-2-chat-and-questions
check-docs: ok (exit 0)

$ node --check /tmp/control_ui.js        # extracted <script> block
node syntax ok

$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-manager-loop.ps1
manager-loop-test: all passed

$ powershell -NoProfile -Command '$errs=$null; [System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path "tools/manager-loop.ps1"), [ref]$null, [ref]$errs) | Out-Null; ...'
manager-loop.ps1 parse ok
```

CLI round trip on a throwaway git fixture (message inserted, then `manager.py --drain-control <path>`):

```
exit 0
{"ok": true, "acted": 1, "refused": 0, "queued": 0,
 "items": [{"kind": "message", "id": 1, "receipt": "acted",
            "path": "docs/reviews/fleet-d53c1f5d.md", "commit": "200ab3b"}]}
CLI --drain-control: PASS docs/reviews/fleet-d53c1f5d.md 200ab3b | repeat acted=0
```
