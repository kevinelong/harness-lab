# Evidence - arxiv-2612-44815-second-check-readback (2026-12-29)

Receipt for task `arxiv-2612-44815-second-check-readback`. The readback itself, its numbers and
the named independent check live in `docs/evidence/arxiv-2612-44815-readback.md`; this file records
the commands and exit codes that ran after the last edit.

- Branch `plan/arxiv-2612-44815-second-check-readback`, base `4d30b56`.
- Changed: `docs/evidence/arxiv-2612-44815-readback.md` (new, declared file); this receipt;
  `notes/2026-12-29-arxiv-2612-44815-second-check-readback-worker.txt`. `tools/gate-2612-44815-readback.py`
  was left as seeded on the base (no edit).

| command | result |
|---|---|
| `python tools/gate-2612-44815-readback.py` before the evidence file | exit 1, `gate: FAIL - docs/evidence/arxiv-2612-44815-readback.md is missing` |
| `python tools/gate-2612-44815-readback.py` after the evidence file | exit 0, `gate: OK - arXiv 2612.44815 readback recorded` |
| `python tools/check-docs.py --root .` | exit 0, `check-docs: ok` (375 markdown files) |
| `python tools/check-claims.py --root .` | exit 0, `check-claims: ok` (32 marked claims, selftest ok) |
| `python tools/claim-vs-git.py --selftest` | exit 0, 6 PASS, `selftest: OK` |

Ledger measurement quoted in the readback (trunk `C:\Users\kevin\harness-lab\docs\PLAN.json`,
2026-12-29): 90 tasks, 89 done, 89 with `verified_commit`, 0 done without.
