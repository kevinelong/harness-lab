# A cut session memorises the state it reasoned about (2026-12-14)

Row `a-cut-session-records-the-state-it-reasoned-about`. Branch `plan/a-cut-session-records-the-state-it-reasoned-about`.

Measured 2026-12-13 (row note): `tools/manager-loop.ps1` wrote `logs/manager-last.json` only when the session exited 0,
with a comment claiming a cut session "changed nothing, so the same state must be retried". In practice 15 consecutive
launches ended `cut at the 10-minute budget` (11:09-14:39) and the memo never existed, while the cut sessions of 13:29
and 14:14 each committed a cycle note and a steering comment. The skip path was dead code and the same state bought a
fresh 10-minute session every 15 minutes.

## What changed

`tools/manager.py`:

- `memo_skip(signature, memo, cut_recorded)` decides whether a cycle is skipped: a matching signature is covered when
  the memo came from an exit-0 session, or from a cut session whose cycle note was updated inside its own window
  (`cut_recorded` True); the answer names the memo's timestamp. A differing signature, or a cut memo with
  `cut_recorded` False, is not covered.
- `memo_record(exit_code, cut_recorded)` and `memo_write(...)` implement the recording policy: exit 0 is memorised; a
  cut session (`exit == 'cut'`) is memorised only when its cycle note was updated in its own window; a later memo
  overwrites an earlier one atomically (`os.replace`).
- `memo_cli(request_path)` and `--memo <request.json>` expose `op: skip` and `op: record` to the PowerShell loop so the
  policy is not re-decided inline.
- Four new selftest cases cover (1) equal signature skipped, answer names timestamp; (2) differing signature not
  skipped; (3) cut session with a note updated in its window memorised and one that wrote nothing not; (4) a later cut
  overwriting an earlier exit-0 memo.

`tools/manager-loop.ps1`:

- `Invoke-Memo` writes one JSON request to `logs/` and calls `python tools/manager.py --memo`; an unanswered helper is
  logged rather than treated as a skip.
- The pre-session skip check calls `memo_skip` through the helper instead of comparing the signature inline.
- After a session it records the outcome via `memo_record`/`memo_write`. For a session cut at the wall budget, it
  measures whether `docs/MANAGER-CYCLE-<date>.md` in the repository has a LastWriteTime inside the session window
  (start minus 2 s to end plus 2 s, across both start and end dates); only then is the cut state memorised. The
  exit-0-only write is removed.

## Measurements (2026-12-14)

### `python tools/manager.py --selftest`

Exits 0 with 49 PASS lines and 0 FAIL (45 before this change). The four new cases:

```
PASS a signature equal to the memo's is skipped and the answer names the memo's timestamp answer='same state as 2026-12-14 09:00:00 - the last session already reasoned about it, so none is spent (use -Force to override)'
PASS a signature that differs is not skipped
PASS a session cut at its wall budget whose cycle note the session updated inside its own window is memorised, and one that wrote nothing is not cut={'signature': 'held=[1] review=[] blocked=[iimage:1] empty=[fc]', 'at': '2026-12-14 09:00:00', 'exit': 'cut', 'cut_recorded': True, 'brief': 'cut-recorded'} empty=None
PASS a later cut overwrites an earlier exit-0 memo rewritten={'signature': 'held=[2] review=[] blocked=[iimage:1] empty=[fc]', 'at': '2026-12-14 09:15:00', 'exit': 'cut', 'cut_recorded': True, 'brief': 'later-cut'} skip='same state as 2026-12-14 09:15:00 - the last session already reasoned about it, so none is spent (use -Force to override)'
```

### `python tools/check-docs.py --root .`

Exits 0: `check-docs: 186 markdown file(s) under C:\Users\kevin\harness-lab-work\a-cut-session-records-the-state-it-reasoned-about`, `check-docs: ok`.

### Existing loop test

`powershell -NoProfile -File tools/test-manager-loop.ps1` exits 0 with all 9 assertions PASS (it exercises the new
`--memo` helper on every `-DryRun` cycle, with no memo present).

### PowerShell-to-helper probe

A `PSCustomObject` memo serialized with `ConvertTo-Json -Compress -Depth 6` and passed to `python tools/manager.py --memo`
returned:

```
{"skip": true, "answer": "same state as 2026-12-14 09:00:00 - the last session already reasoned about it, so none is spent (use -Force to override)"}
```

## Limitation

The cycle-note window is measured by file mtime with 2 s clock/coarse-timestamp slack around the session's start and
end; a session that updates the note before starting or after being cut (impossible in this loop, which stops the
process before measuring) is outside the window. The loop now requires `python` on PATH (already used by the manager's
other tooling).
