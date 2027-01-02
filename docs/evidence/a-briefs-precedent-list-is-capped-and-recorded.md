# a-briefs-precedent-list-is-capped-and-recorded - evidence (2027-01-02)

Task: cap a brief's precedent list, mark a superseded entry, and record which accepted rows a
brief exposed. Source: arXiv 2612.49975, `Curbing Reward Hacking in AI Agent Swarms Performing
Knowledge Work` (harness-news 2027-01-02 shortlist 5): accepted work acts as precedent; showing
64 accepted submissions instead of 4 raised cheating 149%, while marking one rejected cut it
40.4% -> 11.1% with it still in view.

## What was built

- `tools/precedent.py`
  - `precedent(rows, supersedes, limit=8)` -> `{limit, total_accepted, shown, withheld}`.
    `shown` is the last `limit` accepted rows in index order, each
    `{id, title, superseded_by: None | newer id}`; a superseded row inside the window is kept
    and marked, never dropped; `withheld` names the accepted ids beyond the limit.
  - `read_accepted_rows(root)` reads `docs/PLAN.json` tasks, falling back to `docs/rows/*.json`
    when the index is absent; `supersession_map(root)` builds `{older: newer}` from
    `docs/rows/<newer id>.json`'s `supersedes` field (string or list).
  - `exposures(brief_text, root)` returns `{path, exists, bytes, accepted_rows}` for every
    `.md`/`.json` path token the brief names (backslashes normalised to forward slashes):
    `accepted_rows` is the `docs/PLAN.json` task count, 1 for `docs/rows/<id>.json`, `None` for
    another existing file, 0 when the file is absent.
  - `dump(brief_path, root, limit=8)` returns
    `{brief, sha256, limit, precedent, exposed, verdict, unbounded_by}`; `verdict` is
    `unbounded` iff an exposed file carries `accepted_rows > limit`.
  - `record(root, brief_path, limit=8)` appends `{brief_sha256, limit, shown, unbounded, at}`
    to `docs/precedent-shown.jsonl` and answers `changed=false` on a repeat of the same
    (brief sha256, shown ids) without writing a second line.
  - CLI: `python tools/precedent.py --dump BRIEF [--root R] [--limit N] [--json]` and
    `--record BRIEF [--root R] [--limit N]`.
- `tools/gate-brief-precedent.py`: the seeded gate was left with every assertion intact; its
  real-repository section now resolves the gitignored runtime artifacts (`logs/brief-*.md`,
  `docs/PLAN.json`) through `data_root()` (git common dir's parent when the gate runs in a
  linked worktree where those untracked files exist only in the primary checkout). In the
  primary checkout `data_root()` returns the root itself.

## Measured: this repository's newest worker brief

Command (from the repo root, against the primary checkout that holds the gitignored
`logs/` and `docs/PLAN.json`):

```
python tools/precedent.py --dump C:/Users/kevin/harness-lab/logs/brief-a-briefs-precedent-list-is-capped-and-recorded-20270102-041451.md --root C:/Users/kevin/harness-lab --json
```

Result (exit 0, 2027-01-02):

- brief sha256 `d85f34aec5ea31eeb673b934854888f6e27f5277355367b38646c95d52d74a3a`
- limit 8, `total_accepted` 140, 8 shown, 132 withheld
- shown ids: `the-protocol-note-gate-passes`, `the-rotation-skips-frozen-evidence-trees`,
  `the-selftest-survives-a-client-disconnect`, `the-spec-baseline-accounts-for-its-findings`,
  `the-spec-checker-accepts-a-clean-fixture`, `the-unblock-is-reachable-from-the-desk-cli`,
  `the-watch-later-harvest-reports-a-stale-cookie-marker`,
  `two-live-workers-cannot-share-a-file-by-pattern`
- exposed `docs/PLAN.json`: exists true, 409252 bytes, `accepted_rows` 140
- exposed own row `docs/rows/a-briefs-precedent-list-is-capped-and-recorded.json`: exists true,
  3869 bytes, `accepted_rows` 1
- 10 distinct `.md`/`.json` tokens named (including wildcard patterns `docs/rows/*.json`,
  `logs/brief-*.md` and missing files such as `docs/RESUME.md`, all `accepted_rows` 0)
- verdict **unbounded**, `unbounded_by` `['docs/PLAN.json']`: the brief points every worker at
  the whole 140-row index, 132 rows beyond the cap of 8.

Bounded control: a brief naming only its own row
(`Read only this row at docs/rows/a-briefs-precedent-list-is-capped-and-recorded.json first.`)
measured `verdict` `bounded`, `unbounded_by` `[]`, exposed that one row with
`accepted_rows` 1.

## Measured: record idempotency

On a temp fixture repository (12 tasks in `docs/PLAN.json`, `docs/rows/r12.json`
`supersedes: "r05"`), `record(root, brief, 8)` answered `changed: true` on the first call and
`changed: false` on the second, with one line in `docs/precedent-shown.jsonl`:

```
{"brief_sha256": "10d770c219ff568aba154119bd473d007ee810a3d925d94e021cc0166dac2fac", "limit": 8, "shown": ["r05", "r06", "r07", "r08", "r09", "r10", "r11", "r12"], "unbounded": true, "at": "2027-01-02T12:17:04Z"}
```

## Gate result

`python tools/gate-brief-precedent.py` exits 0 with every check PASS: fixture precedent cap
(8 of 12, r05..r12, withheld r01..r04, r05 kept and marked `superseded_by: r12`, r12 None),
exposures (PLAN.json 12, row 1, missing 0/false, other existing file None, 4 distinct paths),
dump verdict unbounded/bounded, record once and repeat, the real newest brief (140 accepted
rows, unbounded by `docs/PLAN.json`), and `python tools/check-docs.py --root .` exits 0.
