# Evidence - the-protocol-check-takes-a-python-path (2026-12-17)

## Change

`tools/protocol-check.ps1` no longer hardcodes the interpreter at
`C:\Users\kevin\ai_bench\image-models-20261020\.venv\Scripts\python.exe`. It accepts
`-Python <path>`, and without it resolves `HARNESS_LAB_PYTHON`, then `python` on PATH, then
the old local venv path. The resolved interpreter runs both the spec check and the known-bad
fixture check. A path that does not exist now fails with a sentence naming the interpreter
and its source instead of a missing-file exception.

`tools/gate-protocol-python.ps1` was extended to also assert the failure message for a
missing explicit `-Python` path and resolution through `HARNESS_LAB_PYTHON`.

`README.md` documents the `-Python` parameter and resolution order.

## Measured 2026-12-17

```
> powershell -NoProfile -File tools/gate-protocol-python.ps1
gate: OK - protocol-check used the supplied python path and passed the fixture
exit=0
```

The gate covers:
- a fixture repository with a stub `tools/check-skills-spec.py` (prints `spec check: 1 checked`
  JSON and rejects `--root`), run with `-Python <wrapper.cmd>`; the wrapper writes a marker
  file and calls the real python, proving the supplied interpreter was used and the command
  ends with `protocol: all checks passed`;
- a missing explicit `-Python` path exits non-zero and the output names that path;
- without `-Python`, `HARNESS_LAB_PYTHON=<wrapper.cmd>` is used and the run passes.
