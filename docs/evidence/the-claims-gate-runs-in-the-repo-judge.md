# Evidence - the-claims-gate-runs-in-the-repo-judge (2026-12-14)

## Change

`devloop.json`'s `harness-lab` entry now runs both repository gates as its `test` and its
`sweep`:

```
cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."
```

`cmd /c "..."` with `&&` is used because the same registry string is executed three ways:
`tools/devloop.ps1` and `tools/nightly.ps1` run it through `cmd /c`, while the plan loop's
`run-plan.ps1` gate wrapper writes it into a PowerShell 5.1 script block, where `&&` is a
parse error. Wrapping in `cmd /c` keeps one string valid in all three runners, and `&&` stops
the chain on the first failure so a red check-docs is not masked by a green check-claims.

## Acceptance, run 2026-12-14

Clean tree, each command separately:

```
check-docs: 202 markdown file(s) ... check-docs: ok
docs-exit=0
check-claims: selftest ok (...) / 25 marked claim(s) ... check-claims: ok
claims-exit=0
```

Clean tree, the registry command itself:

```
cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."
combined-exit=0
```

Seeded undated claim (`python tasks/claims-gate-undated-claim/seed.py .`):

```
seed: added docs/SEEDED-UNDATED-CLAIM.md with an undated CLAIM line
seeded-docs-exit=0 (203 markdown file(s), check-docs: ok)
seeded-claims-exit=1
  FAIL docs\SEEDED-UNDATED-CLAIM.md:6: claim has no date (needs gate: ..., date: ..., evidence: ...)
seeded-combined-exit=1
```

Seeded tree restored (`rm docs/SEEDED-UNDATED-CLAIM.md`):

```
restored-combined-exit=0
```

Exit codes quoted: clean check-docs `0`, clean check-claims `0`, seeded registry test `1`
(naming `docs\SEEDED-UNDATED-CLAIM.md:6: claim has no date`), restored registry test `0`.
