# The overnight pin row names a gate that exists and fails at base

Task: `the-overnight-pin-row-names-a-gate-that-fails-at-base`
Date: 2026-12-14

## Change

One line in `docs/rows/the-overnight-loop-uses-the-hand-pinned-project.json`:
the acceptance command changed from `tools/test-overnight.ps1` (absent from
base) to `tools/gate-overnight-pin.ps1` (authored at base, fails at base).
The rest of the acceptance — the three pin scenarios naming
`logs/fleet-round-next.txt` — is unchanged. No other file was edited apart
from this evidence file and the turn note.

```diff docs/rows/the-overnight-loop-uses-the-hand-pinned-project.json
-    "acceptance": "powershell -NoProfile -File tools/test-overnight.ps1 must exit 0: ...
+    "acceptance": "powershell -NoProfile -File tools/gate-overnight-pin.ps1 must exit 0: ...
```

## Measured

- `powershell -NoProfile -File tools/gate-overnight-pin-row.ps1` -> exit 0,
  all 5 checks passed (row exists, gate exists, acceptance starts with the
  gate command, names no `tools/test-overnight.ps1`, still names
  `fleet-round-next.txt`).
- `powershell -NoProfile -File tools/gate-overnight-pin.ps1` -> exit 1,
  `checks: 6; failed: 4` at base: `overnight.ps1` picks B instead of the
  pinned A, leaves the pin file, does not log the pinned project, and does
  not try the pin on a gated skip. Confirms the gate names real work at base
  rather than a test file that does not exist there.
