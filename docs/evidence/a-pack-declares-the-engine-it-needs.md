# Evidence - a-pack-declares-the-engine-it-needs (2026-12-05)

## The defect

Measured 2026-12-04 (`local-llm-lab/BONSAI-2026-12-04.md`): `Ternary-Bonsai-2.5-27B-Q2_0.gguf`
needs stock llama.cpp **b11556 or newer**. On the installed **b10883** it loads **without a warning**
and produces garbage. The requirement exists only on the publisher's page
(`huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, read 2026-12-04); the GGUF metadata cannot
carry it. So the check has to read a signal beside the weights and refuse **by name** before any
load, rather than discovering the requirement after the model answers nonsense.

## What changed

`tools/check-min-build.py` reads two requirement sources for every pack and applies all of them:

1. **Sidecar** - `<pack>.min-build.json` beside the weights, the file a download writes:

   ```json
   {"pack": "Ternary-Bonsai-2.5-27B-Q2_0.gguf",
    "min_build": "b11556",
    "source": "https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF"}
   ```

   `pack` is optional; when present it must name this file. A sidecar that names another pack, is not
   readable JSON, or omits `min_build` is a **refusal**, not a requirement silently skipped - a pack
   we cannot clear is not a pack we load.

2. **Declared table** - the record in the tool:

   | pack name pattern | min build | source |
   |---|---|---|
   | `ternary-bonsai-*-q2_0*.gguf` | `b11556` | publisher README, read 2026-12-04; recorded in `local-llm-lab/BONSAI-2026-12-04.md` |

   The table covers the pack whose sidecar was never written (the two files staged on this disk) and
   cannot be weakened by a stale sidecar, because the strictest matching requirement decides.

The tool opens no tensor and runs no engine. `--build` must name one unambiguous build
(`b12994`, `12994`, `build 12994`, or a version line containing `build 12994`); a missing or
ambiguous build is a usage error (exit 2), never a guess.

## Acceptance 1 - selftest

```
$ python tools/check-min-build.py --selftest
check-min-build: selftest case, installed b12000:
REFUSED new-engine.gguf: requires llama.cpp b20000 or newer (selftest), installed b12000; refusing rather than loading it and answering from it
PASS old-engine.gguf requires=b11556 installed=b12000 source=selftest
SUMMARY packs=2 passed=1 refused=1 installed=b12000
check-min-build: selftest ok (one pack refused by name and one accepted on b12000; b11556 boundary accepted; declared Ternary Bonsai Q2_0 refused on b10883 and accepted on b12994; misplaced and malformed sidecars refused)
exit=0
```

The selftest's cases:

| case | expectation | result |
|---|---|---|
| two fixtures, installed b12000 | `new-engine.gguf` (needs b20000) refused by name, `old-engine.gguf` (needs b11556) accepted | shown above, exit 1 |
| boundary: installed == min (`b11556`) | accepted, because only a **newer** requirement is refused | exit 0 |
| declared `Ternary-Bonsai-2.5-27B-Q2_0.gguf`, installed b10883 | refused by name, quoting b11556 | exit 1 |
| same pack, installed b12994 | accepted | exit 0 |
| sidecar names `other-pack.gguf` | refused (`names pack` in the line) | exit 1 |
| sidecar `{not json` | refused (`not readable JSON` in the line) | exit 1 |

## Acceptance 2 - the real pack on this disk, below and above b11556

```
$ python tools/check-min-build.py --build b10883 D:/models/bonsai/Ternary-Bonsai-2.5-27B-Q2_0.gguf
REFUSED Ternary-Bonsai-2.5-27B-Q2_0.gguf: requires llama.cpp b11556 or newer (declared: huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF publisher README, read 2026-12-04; recorded local-llm-lab/BONSAI-2026-12-04.md), installed b10883; refusing rather than loading it and answering from it
SUMMARY packs=1 passed=0 refused=1 installed=b10883
exit=1

$ python tools/check-min-build.py --build b12994 D:/models/bonsai/Ternary-Bonsai-2.5-27B-Q2_0.gguf
PASS Ternary-Bonsai-2.5-27B-Q2_0.gguf requires=b11556 installed=b12994 source=declared: huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF publisher README, read 2026-12-04; recorded local-llm-lab/BONSAI-2026-12-04.md
SUMMARY packs=1 passed=1 refused=0 installed=b12994
exit=0
```

The directory form catches both staged files (the `-mtp` variant is the same `Q2_0` format):

```
$ python tools/check-min-build.py --build b10883 D:/models/bonsai
REFUSED Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf: ... installed b10883; refusing ...
REFUSED Ternary-Bonsai-2.5-27B-Q2_0.gguf: ... installed b10883; refusing ...
SUMMARY packs=2 passed=0 refused=2 installed=b10883
exit=1

$ python tools/check-min-build.py --build b12994 D:/models/bonsai
PASS Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf requires=b11556 installed=b12994 ...
PASS Ternary-Bonsai-2.5-27B-Q2_0.gguf requires=b11556 installed=b12994 ...
SUMMARY packs=2 passed=2 refused=0 installed=b12994
exit=0
```

Usage errors are separated from refusals: no `--build` exits **2**, a missing pack exits **2**, so a
typo cannot read as a PASS.

## Acceptance 3 - repository gate

```
$ python tools/check-docs.py --root .
check-docs: 135 markdown file(s) under C:\Users\kevin\harness-lab-work\a-pack-declares-the-engine-it-needs
check-docs: ok
exit=0
```

## Limits, stated

- **The signal is the name and the sidecar, not the bytes.** A pack outside the declared pattern with
  no sidecar is accepted (`requires=none`). That is the honest scope: there is nothing in the GGUF
  metadata to read for a minimum build.
- **The sidecar must be written by the download step.** No downloader in this repository writes it
  yet; today the declared table is what catches the two staged Bonsai files. The schema is fixed here
  so a downloader can write it without a second convention.
- **Integrity is a different checker.** This tool answers one question (is the installed build new
  enough?); tensor arithmetic, architecture and chat templates belong to `check-packs.ps1` in
  `model-pack-safety`.
- **No version was invented.** The repository states none; this change adds no version line.

## Re-verified 2026-12-14, and one false accept fixed

The row was claimed again today although its work is on the trunk (`6e664eb`, the merge of this
branch), so this section re-runs the whole acceptance on today's tree and records what changed.

### The acceptance, re-run

```
$ python tools/check-min-build.py --selftest
check-min-build: selftest case, installed b12000:
REFUSED new-engine.gguf: requires llama.cpp b20000 or newer (selftest), installed b12000; refusing rather than loading it and answering from it
PASS old-engine.gguf requires=b11556 installed=b12000 source=selftest
SUMMARY packs=2 passed=1 refused=1 installed=b12000
check-min-build: selftest ok (one pack refused by name and one accepted on b12000; b11556 boundary accepted; declared Ternary Bonsai Q2_0 refused on b10883 and accepted on b12994; misplaced and malformed sidecars refused; a sidecar path passed as a pack is a usage error)
exit=0

$ python tools/check-min-build.py --build b10883 D:/models/bonsai/Ternary-Bonsai-2.5-27B-Q2_0.gguf
REFUSED Ternary-Bonsai-2.5-27B-Q2_0.gguf: requires llama.cpp b11556 or newer (declared: huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF publisher README, read 2026-12-04; recorded local-llm-lab/BONSAI-2026-12-04.md), installed b10883; refusing rather than loading it and answering from it
SUMMARY packs=1 passed=0 refused=1 installed=b10883
exit=1

$ python tools/check-min-build.py --build b12994 D:/models/bonsai/Ternary-Bonsai-2.5-27B-Q2_0.gguf
PASS Ternary-Bonsai-2.5-27B-Q2_0.gguf requires=b11556 installed=b12994 source=declared: huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF publisher README, read 2026-12-04; recorded local-llm-lab/BONSAI-2026-12-04.md
SUMMARY packs=1 passed=1 refused=0 installed=b12994
exit=0
```

Both Bonsai files are still on disk under `D:/models/bonsai` (7,673,194,848 and 7,912,178,944 bytes),
and the directory form refuses both on `b10883` (exit 1) and accepts both on `b12994` (exit 0), so the
`-mtp` variant is covered too.

### A correction to the limit stated above

The earlier section said "a typo cannot read as a PASS". That was false for one path, measured today:
a file named explicitly was never checked for the `.gguf` extension, so the file most easily passed by
mistake - the sidecar sitting beside the weights - read as an acceptance:

```
$ python tools/check-min-build.py --build b12994 \
    "%TEMP%/mb/Ternary-Bonsai-2.5-27B-Q2_0.gguf.min-build.json"
PASS Ternary-Bonsai-2.5-27B-Q2_0.gguf.min-build.json requires=none installed=b12994
SUMMARY packs=1 passed=1 refused=0 installed=b12994
exit=0
```

`collect()` now refuses an explicitly named file that does not end in `.gguf`, as a usage error beside
the two that already existed (no `--build`, no pack named):

```
$ python tools/check-min-build.py --build b12994 \
    "%TEMP%/mb/Ternary-Bonsai-2.5-27B-Q2_0.gguf.min-build.json"
check-min-build: pack .../Ternary-Bonsai-2.5-27B-Q2_0.gguf.min-build.json is not a .gguf file (a directory scans its top-level *.gguf packs)
exit=2

$ python tools/check-min-build.py D:/models/bonsai
check-min-build: --build is required (the installed engine build, e.g. b12994)
exit=2

$ python tools/check-min-build.py --build "b12000 and b12001" D:/models/bonsai
check-min-build: --build 'b12000 and b12001' names more than one build number (12000, 12001)
exit=2

$ python tools/check-min-build.py --build b12994
check-min-build: name at least one pack file or directory
exit=2
```

The selftest carries the case (fixture sidecar passed as the pack: exit 2, no `PASS` on stdout), so a
later edit that drops the extension check turns the selftest red.

### The gate, re-run

```
$ python tools/check-docs.py --root .
check-docs: 176 markdown file(s) under C:\Users\kevin\harness-lab-work\a-pack-declares-the-engine-it-needs
check-docs: ok
exit=0
```

The count is 176, not the 135 quoted above: the repository gained documents between the two runs. The
earlier number is left as the record of that run.
