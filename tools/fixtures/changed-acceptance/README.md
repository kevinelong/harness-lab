# Changed-acceptance delivery fixture

`Test-ChangedAcceptanceDelivery.ps1` builds a throwaway task repository whose single row declares
`scripts/impl.txt` and an acceptance (`scripts/gate-v1.ps1`), runs ONE real round of the fleet's plan
driver (`devloop.json` -> `runner`, `-Resume` against a synthetic transcript) with a stub session, and
edits the row's acceptance on master **while the session is in flight** (the stub session commits the
edit on the main tree before it exits).

The fixture records the before/after acceptance hashes and reports what the driver did at delivery:
whether it re-checked the delivered commit against the changed acceptance or refused by name, whether
it ran either acceptance command, and what the delivered commit scores under each acceptance.

```
powershell -NoProfile -ExecutionPolicy Bypass -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 -KeepFixture
```

- `-Runner` points at another driver copy; the default is the one `devloop.json` names.
- `-KeepFixture` keeps the throwaway repository, the stub session and the round's log under `%TEMP%`.
- Inherited `GIT_*` identity/config variables are dropped and `commit.gpgsign=false` is set in the
  fixture's own repository, so a hostile harness environment does not change what is measured.
