# Evidence: a-failed-nightly-sweep-reaches-the-manager

Date: 2026-12-18

## What changed

- `tools/manager.py`: added `parse_nightly_log`, `nightly_triage`, `nightly_triage_signature` and the
  `--nightly-triage <log>` CLI option. It parses `tools/nightly.ps1`'s summary lines and indented
  `FAIL <gate>` / `evidence:` / `revision=` details into JSON records carrying `repo`, `gate`,
  `first_failure`, `last_failure`, `revision`, `evidence_path` and `dedupe_key` (SHA-256 over
  `repo`, `gate`, `revision`, `symptom`). Repeated occurrences with the same key fold into one record
  with the earliest/latest timestamps; a failure block with no `FAIL` detail (app-driven crash) is
  recorded under its sweep kind. Selftest checks were added for folding and revision change.
- `tools/gate-nightly-triage.py`: fixed an inverted comparison in the changed-revision check
  (`!=` where the requirement is `==`); the gate previously failed any correct implementation and
  passed a constant key.
- `docs/MANAGER-CYCLE.md`: documented the command, record fields, and the
  `nightly_triage_signature` helper for the manager loop's state signature.

## Checks run

```
python tools/gate-nightly-triage.py
nightly triage gate: passed
exit 0
```

```
python tools/manager.py --selftest
... PASS one failed gate over two dates folds into one triage record with first/last failure ...
... PASS the triage dedupe_key ignores the date and changes with the revision ...
exit 0
```

Edge cases run after the last edit:

- Out-of-order dates on the same (repo, gate, revision) fold to `first_failure=2026-12-17T02:30:01`,
  `last_failure=2026-12-18T02:30:01` (`first_failure <= last_failure`).
- Missing `revision=` and a failure block with no `FAIL` detail (`iimage: app-driven FAIL ... exit
  -1073741205`) yields one record with `gate=app-driven` and `revision=unknown`.
- `nightly_triage_signature` is equal across dates with the same revision and differs when the
  revision changes.

Real log read:

```
python tools/manager.py --nightly-triage C:/Users/kevin/iimage/logs/nightly.log
```

folds iimage's Dec 10-18 failures into records such as `gate-bump-subject` (first 2026-12-04, last
2026-12-18) and `move-confirm-responsive` (first 2026-12-09, last 2026-12-18), with
`revision: unknown` because `tools/nightly.ps1` does not yet write a revision into its log lines.
