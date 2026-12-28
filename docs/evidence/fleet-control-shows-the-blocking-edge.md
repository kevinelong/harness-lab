# Fleet Control shows the blocking edge (2026-12-28)

Row `fleet-control-shows-the-blocking-edge`. Branch `plan/fleet-control-shows-the-blocking-edge`.

The grid and room showed a row's state (pending/running/blocked/done) but not which unfinished row waited on which.
`tools/manager.py` now computes directed blocking edges from shared declared files and `depends_on`, exposes them on
the project snapshot and room payload, and `tools/control_ui.html` renders them on the tile and in the room.

## What changed

- `tools/manager.py` - `blocking_edges(root, row_records=None)` returns
  `{'rows': {id: {'blocked_by': [...], 'blocks': [...], 'via': {blocker: [reasons]}}}, 'edges': [...]}`.
  Row B is blocked by row A when A is not `done` and either A is named in B's `depends_on`, or A and B declare a
  shared file and A sits earlier in the queue (declared `position`, then id). Done rows carry empty lists and never
  block. Declared file paths are normalised (`\` to `/`, trimmed); helpers `_declared_files` and `_row_queue_key`.
- `project_snapshot()` carries `blocking_edges`; `project_room()` is built from the snapshot so the room payload
  carries it too.
- `tools/control_ui.html` - the tile appends ` · blocked by <row>` to the blocked-row line and lists up to three
  edges (`<row> blocked by <blocker> · <via>`); the room gains a "Blocking edges" card rendered from
  `blocking_edges.edges`.
- `--selftest` gains five fixture rows (`e-done-row`, `e-share-one`, `e-share-two`, `e-base-row`, `e-wait-row`) and
  six PASS lines: depends_on direction, shared-file queue order, done row blocks nothing, snapshot carries the
  edge, room carries the edge.

## Measurements

`python tools/manager.py --selftest` after the last edit: exit **0**, all PASS. New lines:

```
PASS blocking edge: a depends_on row is blocked by the row it waits on and blocks nothing back wait={'blocked_by': ['e-base-row'], 'blocks': [], 'via': {'e-base-row': ['depends_on']}} base={'blocked_by': [], 'blocks': ['e-wait-row'], 'via': {}}
PASS blocking edge: two rows sharing a declared file are ordered by queue position two={'blocked_by': ['e-share-one'], 'blocks': [], 'via': {'e-share-one': ['shared file tools/shared_only.py']}} one={'blocked_by': [], 'blocks': ['e-share-two'], 'via': {}}
PASS blocking edge: a finished row blocks nothing through a shared file done={'blocked_by': [], 'blocks': [], 'via': {}} one={'blocked_by': [], 'blocks': ['e-share-two'], 'via': {}}
PASS blocking edge: the snapshot carries blocking_edges with the depends_on edge
PASS the room payload carries the blocking edges too room_edges={'blocked_by': ['e-share-one'], 'blocks': [], 'via': {'e-share-one': ['shared file tools/shared_only.py']}}
```

Gate and docs:

```
$ python tools/gate-control-blocking-edge.py
gate: OK - blocking edges computed, exposed and rendered
exit 0

$ python tools/check-docs.py --root .
check-docs: 338 markdown file(s) under ...
check-docs: ok
exit 0
```

Scale check on this repository's 75 row specs (read-only, worktree has no ledger): the shared-file pairs across all
specs total 228, and only unfinished rows enter edges, so the snapshot stays small.
