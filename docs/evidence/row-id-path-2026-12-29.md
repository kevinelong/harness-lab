# A long row id makes the plan-loop preflight worktree path exceed Windows' 260-character limit

Date: 2026-12-29
Row: docs/rows/row-id-path-length-guard.json

## Measurement (2026-12-29 11:16-11:31)

plan-loop's preflight throws away its worktree after answering, and places it at

    %LOCALAPPDATA%\plan-loop\preflight\plan-preflight-<id>-<8 hex chars>\

then checks out `docs/rows/<id>.json` and the row's declared files inside it. On this
host (`LOCALAPPDATA=C:\Users\kevin\AppData\Local`):

| row id | id length | longest preflight path | chars |
|---|---|---|---|
| the-independent-check-finding-of-arxiv-2612-44815-is-read-back-against-our-completion-claims | 92 | `...\plan-preflight-<id>-<8hex>\docs\rows\<id>.json` | 273 |
| arxiv-2612-44815-second-check-readback | 38 | same shape | 165 |

The 92-char id's path of 273 characters made `git worktree add` fail with
"Filename too long"; preflight then answered **unclassified**. Renaming the row to
the 38-char id gave 165 characters and preflight answered **released**.

## Computed limit

Windows MAX_PATH is 260 characters including the terminating NUL, so a path of at
most **259** characters fits. With this host's `%LOCALAPPDATA%`, every other part
of the path is fixed (`plan-loop\preflight\plan-preflight-` plus `-<8 hex>` plus
`\docs\rows\` and `.json`) and the id appears twice, so the length is
`89 + 2 * len(id)`:

- 85-char id -> 259 chars (the limit)
- 86-char id -> 261 chars (refused)

So on this host the limit is **85 characters per row id** for a row that declares no
longer file path than `docs/rows/<id>.json`; a declared file with a deeper relative
path lowers it further. manager.py's `add_row` caps ids at 80 chars, which fits; the
direct row-file route was the door that let the 92-char id in.

## Change

`tools/check-row-id-path.py --id <id>` computes the longest path the preflight
worktree would hold for that id (the worktree root, `docs/rows/<id>.json`, and any
`files` declared in `docs/rows/<id>.json`), exits 1 printing the length and path when
it exceeds 259 characters, and exits 0 when it fits. `tools/gate-row-id-path.py`
drives it with the 92-char id (expects exit 1, path 273) and a 38-char id (expects
exit 0), and checks this note.

Wiring the checker into the row-filing routine is left as a follow-up row.

## Verification

```
$ python tools/check-row-id-path.py --id the-independent-check-finding-of-arxiv-2612-44815-is-read-back-against-our-completion-claims
check-row-id-path: FAIL - id '...' gives a preflight worktree path of 273 chars (limit 259, Windows MAX_PATH 260): C:\Users\kevin\AppData\Local\plan-loop\preflight\plan-preflight-the-independent-check-finding-of-arxiv-2612-44815-is-read-back-against-our-completion-claims-00000000\docs\rows\the-independent-check-finding-of-arxiv-2612-44815-is-read-back-against-our-completion-claims.json
exit 1

$ python tools/check-row-id-path.py --id arxiv-2612-44815-second-check-readback
check-row-id-path: OK - id 'arxiv-2612-44815-second-check-readback' gives a preflight worktree path of 165 chars (limit 259): ...
exit 0

$ python tools/gate-row-id-path.py
gate: 9 check(s), 0 failed
exit 0

$ python tools/check-docs.py --root .
check-docs: ok
exit 0
```
