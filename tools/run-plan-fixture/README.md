# A round that fails before starting leaves declared files alone

`Test-FailedRoundKeepsFiles.ps1` runs one real round of the fleet's driver (`devloop.json` -> `runner`) against a
throwaway repository whose single row declares `scripts/check-packs.ps1`. The main tree is deliberately dirty, so the
round stops at its pre-start cleanliness gate with `stopped before starting: the working tree is not clean` - the
refusal measured on `model-pack-safety` on 2026-12-04, when two such rounds each left `D scripts/check-packs.ps1`
behind in that repository's main tree.

The fixture then asserts that the declared file exists with the same SHA256, that `git status --porcelain -- <path>` is
empty for it, that the whole main tree's status is exactly what it was before the round, and that no session and no
task tree were created. A negative control deletes the file and edits it, and requires the same checker to report both,
so a green result means the assertion can fail rather than that it never looked.

```
powershell -NoProfile -File tools/run-plan-fixture/Test-FailedRoundKeepsFiles.ps1
powershell -NoProfile -File tools/run-plan-fixture/Test-FailedRoundKeepsFiles.ps1 -KeepFixture
```

- `-Runner` points at another driver; the default is the one `devloop.json` names, so the test measures the loop the
  machine actually runs.
- `-KeepFixture` keeps the throwaway repository, the fake session and the round's own log under `%TEMP%` and prints
  the path.
- The session is a `.cmd` stand-in that only records being started: this path is supposed to stop before a session, so
  a marker is evidence the round went further than it should have. The row's gate script exits 1, so a driver that
  stopped refusing at the cleanliness gate still produces a red gate.
