# a-note-header-parses-the-same-under-field-rewrites - evidence (2027-01-02)

Task: a handoff note's header fields parse to the same row id, title and started time under
field reordering and alias names, and a disagreeing row refuses by name.

Source: HARNESS-NEWS-2027-01-01 ranked shortlist 5, arXiv 2612.51150 "Can We Catch Silent
Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing Approach"
(submitted 2026-12-31T18:51Z): rewriting a handoff into an equivalent form (renamed fields,
reordered columns, changed ports) and checking provenance is unchanged predicts 51 of 152
later SQL failures against 8 for repeated runs (precision 54.1%).

## What was built

- `tools/note-fields.py` (stdlib only):
  - `parse_note_text(text)` / `parse_note_file(path)` return `{'row', 'title', 'started'}`
    from the note preamble (everything before the first `## ` heading).
  - `row` comes from a `Task:`, `Row:` or `Task id:` field line, OR from the H1 suffix
    `# <title> - <row-id>` (hyphen, en dash or em dash accepted). When the field line and the
    H1 suffix both name a row and disagree, the parser refuses (`NoteFieldsError`, exit 1)
    naming both ids; two field lines that disagree refuse the same way.
  - `started` comes from `Started:`, `Started at:` or `Start:`.
  - `title` is the H1 text with the row-id suffix stripped.
  - Fields may appear in any order; field names match case-insensitively; a note with no
    `Task:` line still resolves its row from the H1 suffix.
  - Missing row, title or started, and a missing note file, are named refusals (exit 1).
  - CLI: `python tools/note-fields.py --note FILE [--json]` and `--selftest`.
- The gate `tools/gate-note-field-invariance.py` already existed (seeded with the row); it was
  not modified.

## Measured (2027-01-02)

- At base: `tools/note-fields.py` did not exist (`ls` failed), so the gate failed at its first
  check.
- `python tools/note-fields.py --selftest` -> exit 0: `note-fields: selftest ok (8 variants,
  refusal and missing-field checks)` (canonical, reordered, `Row:`/`Started at:`,
  `Task id:`/`Start:`, em-dash, no-task-line, uppercase, body-mention).
- `python tools/gate-note-field-invariance.py` -> exit 0, in 0.7 s: rewrites the fixture note
  into 5 equivalent forms (canonical, reordered header lines, `Row:`/`Started at:`,
  `Task id:`/`Start:`, title-only row) and asserts `{row, title, started}` is identical from
  every rewrite, that the title carries no row-id suffix, that a disagreeing
  `Task:` vs H1-suffix note exits non-zero naming both ids, that `--selftest` exits 0,
  and that `python tools/check-docs.py --root .` still exits 0 (471 markdown files, ok).
- Real worker note check: `python tools/note-fields.py --note
  notes/2027-01-02-a-note-header-parses-the-same-under-field-rewrites-worker.txt --json` ->
  `{"row": "a-note-header-parses-the-same-under-field-rewrites", "title": "A handoff note's
  header fields parse to the same row id, title and started time under field reordering and
  alias names, and a disagreeing row refuses by name", "started": "2027-01-02 05:14"}` (exit 0).
- Fixture `tools/fixtures/notes/handoff-note.txt` parses to row
  `a-note-header-parses-the-same-under-field-rewrites`, started `2027-01-02 05:00`, title
  `A note header names its row the same under field rewrites` (exit 0).
