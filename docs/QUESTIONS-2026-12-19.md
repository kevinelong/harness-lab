# Questions for Kevin - 2026-12-19

## Q70 - three newly registered queues cannot be claimed: their `main` trees are dirty (measured 2026-12-19 06:30)

`Assert-CleanMain` refuses any path that is not `docs/PLAN.json`, `notes/`, `logs/` or `Cargo.lock`. Three of the
queues registered today have uncommitted work in the main checkout, so a round stops before starting
(`the working tree is not clean: commit or stash before running the plan`) and the row stays pending forever:

- **harness-manager-android** (measured: the 06:14:13 `fleet-round` run refused):
  `?? app/src/test/java/lab/harness/manager/WireTest.kt` (4,391 bytes, dated Dec 7 09:26, predates registration).
  Row `qr-pairing-payload-parser` preflight released with `-Main main` (gate-qr-pairing.py exits 1: QrPairing.kt is
  missing).
- **15ball-scoresheet**: `?? bin/` (18 MB `fifteenball-server.exe`, dated Oct 14) and `?? server/tmp-fixture/`
  (`main.go`, dated Oct 12); `.gitignore` ignores `server/bin/` but not root `bin/`. Row `current-winner-after-resubmit`
  preflight released with `-Main main` (gate-current-winner.py exits 1: missing Go test).
- **musictag-lab**: ` M apply_genre.py` (3 lines deleted, unstaged) and untracked data files
  (`fingerprint_raw.log`, `library_raw.jsonl` 266 MB, `library_raw.jsonl` siblings Dec 8-12). Row
  `ingest-by-album-artist` preflight released with `-Main main` (gate-by-album-artist.py exits 1: flag missing).

The manager did not commit, stash, delete or gitignore any of it - the files are not the loop's and the modified
`apply_genre.py` may be live work. Left for Kevin: commit or ignore the artifacts (or tell the manager to add
`.gitignore` lines), or say the modified file should be committed/reverted. Until then the three queues bounce and the
rotation skips to the next project. `diagram-bench` is clean (only `docs/PLAN.json`, which is excluded) and claimable.
