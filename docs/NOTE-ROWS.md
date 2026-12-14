# Note rows: a row for work whose acceptance is a checked document

Kevin, 2026-12-13: *"a registry entry needs two things: a trunk and a gate. Software has both by construction; task-shaped
work (a research pack, a render matrix, a scan, a document set) has neither until someone writes them."* This is the shape
that gives the second one without inventing a second driver.

## What a note-shaped project is

A repository whose work is documents, measurements or sets, not a program: `quotes` (a claims ledger),
`projects/ace-shot-diagrams` (figures and their checks), a research pack. It has a trunk - that is `git`, unchanged - and
its gate is **`tools/gate-note.ps1`**, which asserts a property of a document and names every failure with its line.

```json
{
  "name": "quotes",
  "path": "C:\\Users\\kevin\\quotes",
  "branch": "main",
  "version": "none",
  "budget": 30,
  "test": "python check.py",
  "sweep": "python check.py",
  "note": "Registered 2026-12-13: check.py exits 0 and prints 204 entries (7 disputed, 2 inscription, 11 misattribution, 15 popular-attribution, 92 unattributed, 77 verified)."
}
```

A project with no program to run declares `gate-note` as its `test` instead of a test runner:

```json
"test": "powershell -NoProfile -File tools/gate-note.ps1 -Doc docs/CHECKLIST.md -AllChecked"
```

## The three rules, and why there are only three

| rule | asserts | a reader can check it by eye |
|---|---|---|
| `-AllChecked` | every `- [ ]` is `- [x]`, **and there is at least one box** | yes: the boxes are the list |
| `-Count <regex> -Expect <n>` | the document states exactly `n` things matching the regex (a table of sources, a grid of renders) | yes: count them |
| `-Requires <regex>` | a section or line exists (a `## Sources` heading, a date stamp) | yes: look for it |

A document with no checklist **fails** `-AllChecked` rather than passing vacuously, and `-Count` without `-Expect` fails
too: a gate that can assert anything asserts nothing. Rules combine - all must hold. `gate-note.ps1 -SelfTest` is 16
cases covering each rule, each failure, and both traps.

## A note row

A row whose work is a document set names `gate-note` in its acceptance, and its `files` are the documents - which **need
not exist yet**, because the row is what creates them. `kind` stays `"none"`, the value the driver already accepts for a
row that is not a fix or a feature.

```json
{
  "id": "the-sources-table-states-its-count",
  "title": "The sources table lists every source once, and says how many",
  "acceptance": "powershell -NoProfile -File tools/gate-note.ps1 -Doc docs/SOURCES.md -Count '^\\| [a-z0-9]' -Expect 24 must exit 0; powershell -NoProfile -File tools/gate-note.ps1 -Doc docs/SOURCES.md -Requires '^## How each source was read' must exit 0",
  "files": ["docs/SOURCES.md"],
  "kind": "none",
  "size": "small",
  "note": "Why the count: the 2026-12-13 sweep found three source lists that had drifted from the table beside them."
}
```

The driver's extractor reads the **first** `powershell -NoProfile -File <script>.ps1` and keeps its flags, so the
command above is executed as written at the base commit - that is the preflight that decides released/refused, and the same
command is what a worker is judged by. No engine change is needed for the first rule of such a row; `gate-note.ps1` in
the project's own tree is the second.

## Limits, stated

- A note row judges **the document**, not the work behind it. "The checklist is complete" is checkable; "the checklist is
  honest" is not, and a gate that pretends otherwise is worse than none.
- `gate-note.ps1` lives in `harness-lab/tools`. A project whose gate it is needs either this path to be reachable from its
  worktree (it is, by absolute path in the registry entry) or a copy in its own tree; the registry entry names whichever
  is true.
- Nothing here makes a project drivable that has no gate at all. That list stays in `docs/DISCOVERY-2026-12-13.md`.
