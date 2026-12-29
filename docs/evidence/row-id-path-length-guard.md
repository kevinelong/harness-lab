# row-id-path-length-guard: proof

Date: 2026-12-29
Row: docs/rows/row-id-path-length-guard.json

## What was verified

- `python tools/gate-row-id-path.py` -> exit 0, `gate: 9 check(s), 0 failed`
  (92-char id refused with 273 chars printed; 38-char id accepted; evidence note present
  with the recorded numbers; `check-docs.py --root .` exits 0).
- `python tools/check-row-id-path.py --id <92-char id>` -> exit 1, prints 273 chars and the path.
- `python tools/check-row-id-path.py --id arxiv-2612-44815-second-check-readback` -> exit 0, 165 chars.
- Boundary on this host: an 85-char id exits 0 (path 259), an 86-char id exits 1 (path 261);
  the computed id-length limit is 85 for a row with no longer declared file path.
- `python tools/check-docs.py --root .` -> exit 0, `check-docs: ok` (377 markdown files).
