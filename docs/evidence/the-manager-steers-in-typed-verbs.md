# Steering reaches the manager as two typed verbs (2026-12-14)

Row `the-manager-steers-in-typed-verbs`. Branch `plan/the-manager-steers-in-typed-verbs`.

The manager already carried the two writes (`POST /repos/<repo>/add` and `POST /repos/<repo>/comment`, added
2026-12-07 and 2026-12-13). This pass closes the guardrails the row names and pins each of them in the selftest.

## What changed

`tools/manager.py`:

- `comment()` checks a supplied `row` id against the ledger (`plan_rows`) or a spec under `docs/rows` and refuses an
  unknown id by name (`400`, naming the row). A path-shaped id is still refused before any lookup.
- `add_row()` accepts a JSON object body only (a non-object body is `400`), checks the id against the ledger and
  `docs/rows` (a ledger-only id is refused with `409`), and caps title (1-160), note (8000), acceptance (4000) and the
  `files` list (40 repository-relative paths; an escaping path is refused by name).
- `comment()` keeps the 4000-character cap; both verbs still refuse while `live_claim(root)` names a live pid, and a
  refusal writes no file.
- Selftest additions (now 64 PASS): explicit path assertions for both answers (`docs/rows/<id>.json` and
  `docs/reviews/<row|fleet>-<sha8>.md`, no `..`, absolute path or drive letter); audit-once checks for the queued row
  and the comment under `manager/selftest-phone`; repeat-add and repeat-comment return `changed: false` without a
  second audit line; live-claim refusal for both verbs leaves the rows and reviews directories unchanged; desk
  `--say` with the phone's text lands at the same review path and field (`changed: false`); length caps, traversal
  and non-object-body refusals.

`docs/REMOTE-ACCESS.md`: the surface table and guardrail paragraph now name the queue verb's validation, both verbs'
length caps and ledger checks, the same-function desk/phone path, and the 64-check selftest.

## Measurements (2026-12-14)

`python tools/manager.py --selftest` -> **exit 0, 64 PASS lines, no FAIL** (was 52 PASS before this pass). Relevant
lines:

```
PASS a row is filed from text and committed code=200 {'ok': True, 'changed': True, ... 'path': 'docs/rows/the-preview-answers-the-size-it-was-asked-for.json' ...}
PASS the filed row names only a path under docs/rows path='docs/rows/the-preview-answers-the-size-it-was-asked-for.json'
PASS the queued row is audited once, under the device that made it lines=1
PASS filing the same text again writes nothing
PASS an overlong row title is refused by length
PASS an overlong row note is refused by length
PASS an overlong row acceptance is refused by length
PASS a row files entry that escapes the repository is refused by name
PASS a non-object JSON body is refused
PASS a comment is written and committed under docs/reviews code=200 {'ok': True, 'changed': True, 'path': 'docs/reviews/the-preview-answers-the-size-it-was-asked-for-8b61d371.md', ...}
PASS the comment names only a path under docs/reviews path='docs/reviews/the-preview-answers-the-size-it-was-asked-for-8b61d371.md'
PASS saying the same thing again writes nothing, at the same path code=200 {'ok': True, 'changed': False, ...}
PASS the comment is audited once, under the device that made it lines=1
PASS an overlong comment is refused by length
PASS a comment about a row not in the ledger or docs/rows is refused by name
PASS a comment from the phone and the same text from the desk land at the same path and field code=0 out='{\n "ok": true,\n "changed": false,\n "path": "docs/reviews/the-preview-answers-the-size-it-was-asked-for-8b61d371.md", ...}'
PASS a comment is refused while a round is live, and names the row code=409 {'ok': False, 'live_row': 'a-live-row', ...}
PASS a row is refused while a round is live, and names the row code=409 {'ok': False, 'live_row': 'a-live-row', ...}
PASS a write refused while a round is live leaves no file behind
PASS a claim whose process has exited does not refuse a comment code=200 {'ok': True, 'changed': True, ...}
```

`python tools/check-docs.py --root .` -> **exit 0**, `check-docs: 227 markdown file(s)`, `check-docs: ok`.

## Limit

The running manager service on `100.83.169.1:8765` serves the previous process image; this change is verified through
the selftest and the CLI against fixture repositories, not by restarting the live service.
