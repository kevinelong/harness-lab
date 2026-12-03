# Starting a new project: the checklist, and the failure each item prevents

Read this before the first file. `AGENTS.md` carries the rules that always apply (private repository first,
the dependency block in `.gitignore`, the licence, `major.minor.patch`, the state note, commit and push every
turn); this page carries what a new project cannot know yet - the things that were paid for on other projects
and are cheap to do on day one.

Every item names the failure it prevents and the date it was measured. If an item stops being true, delete it
here and say what replaced it; a checklist nobody can falsify becomes a ritual.

## Before the first commit

1. **Private repository, from the first commit.** `git init -b main`, `gh repo create <name> --private`,
   remote, push, then verify `git ls-remote --heads origin` rather than the tree. *Prevents:* a project whose
   history starts mid-work, and work reported delivered while it sat on a local branch (2026-11-17).
2. **`.gitignore` with the standard dependency block in the first commit**, before anything installs.
   *Prevents:* `venv/`, `node_modules/`, `dist/` in history, which cost 18 repositories a `filter-repo` sweep
   on 2026-11-05.
3. **`LICENSE.md` = FSL-1.1-MIT** copied from `https://fsl.software/FSL-1.1-MIT.template.md`, year and licensor
   filled, if the project will ever be visible. Visibility is a disclosure decision, not a step.
4. **`Version 0.1.1` stated in the README as a line that begins with `Version `.** Not bolded, not indented,
   not after a bullet - the plan loop's landing rule is anchored at column 0 and reads `**Version 0.1.1**`
   as no line at all. *Prevents:* two rounds of green work refused at landing (2026-11-30).
5. **One place a version is written** (`version.py` with `VERSION = "0.1.1"`, or `Cargo.toml`), and a test that
   asserts every surface agrees with it. The README line is display; this is the source.
6. **A gate on day one, before the feature.** One command that exits non-zero on a real defect - a test, a
   checker, a linter that actually fails. A repository with no gate cannot be driven by the loop, and a gate
   that has never been red is not evidence. Write down what makes it red.

15a. **The gate that judges the artifact names the artifact's own state.** If the build produces a binary, the
    gate reads the binary's version and age, not the source's - a stale installed binary is indistinguishable
    from a correct one otherwise (iimage's `gate-installed-binary`, and the APK badging check in
    `textcrush-android`, exist for this).

## Before the first task

7. **A state note, tracked, updated every turn**: what is true now, what was measured, what is next, what is
   waiting on a decision. Untracked working notes (`RESUME.md` in a `.gitignore`) do not satisfy this - a note
   that cannot be committed cannot be the record.
8. **The queue is one file per row** (`docs/PLAN.json` as an index is generated, never edited by hand): a row
   is `{ id, title, acceptance, note, files, kind, size, budget }` where `acceptance` is the *command* that
   judges the row. `kind` is `fix | feature | none` - not `bug`, which reads as a feature and earns a minor
   bump (2026-11-30).
9. **Status is not in git.** Claims, timings and outcomes are runtime state; keeping them in a tracked file
   makes every merge a conflict (two of two on 2026-11-30). Store them beside the workspace, not in the
   repository.
10. **A row must be red first.** Its acceptance has to fail before the work and pass after; a check that has
    never failed proves nothing, and one that "passes on an absent instrument" proves less than nothing
    (measured three ways on 2026-11-18).

## Before the first unattended run

11. **Decide what "done" means to an outside observer**: a process exit, a state record, a pull request -
    something pollable. Never a string in a log: a round was held for six hours by a watcher grepping for
    `done:` in a file whose last line was an older `claim refused` (2026-12-01).
12. **Bound the watcher by progress, not by elapsed time.** Sample the newest write in the worktree, the
    session store and the log; stop only after N hours with nothing written. A long task that reads for
    twenty minutes is working; one whose trees stopped changing is not.
13. **Fixtures wait for their child's readiness signal, not for a guessed delay.** PowerShell 5.1 took
    >700 ms to start on this machine, so a 400 ms sleep opened a window on a tree the child had not touched -
    four checks failed on a machine that was merely slow to fork (2026-12-01).
14. **Nothing merges into the trunk that a gate did not judge**, and a row that changes the gate itself lands
    as a pull request with a person merging it - the gate cannot be its own only witness. Watch for the case
    where the verdict *omits* one of its own checks: on 2026-12-01 a round landed as done while its log carried
    `rebuild FAILED: cargo build --release exited 101` and the installed-binary gate was red (2026-12-01).
15. **A harness closes every process it starts, and the sweep names a leaked one.** An app-driven check left
    `target\release\iimage.exe` running; the next rebuild failed with *Access is denied (os error 5)* and the
    gate reported the installed binary behind the tree, while the round still landed (2026-12-01). A leaked
    process is not a flaky test - it is a lock on the artifact everything else is judged against.

16. **Every file your tooling generates must be tested ABSENT, not only present.** A generated index, a view, a
    build artifact: write the test that runs with the file deleted, because that is the state a fresh clone is
    in. Measured 2026-12-01 on iimage: the split that made `docs/PLAN.json` derived and git-ignored passed
    every test, then three code paths refused, staged, or required the file on the first real run - a preflight
    refusing "there is no queue to drive", `git add` failing on an ignored path, and a guard reading a variable
    as the app. Each was found by running, none by the suites, because every fixture had the file present.

## The files a new project should start with

    README.md            what it is, how to run it, and "Version 0.1.1" starting a line
    LICENSE.md           FSL-1.1-MIT (when it will be visible)
    .gitignore           the dependency block, first commit
    AGENTS.md            this project's own rules; point at the machine-wide ones
    docs/STATE.md        the state note: now, measured, next, waiting on
    docs/rows/           one JSON file per row (empty is fine until row one)
    scripts/gates.ps1    one command that runs every gate, exit non-zero on any failure
    .github/workflows/   the gates on push and pull request, or say in the README why there are none

A scaffold that copies this list lives at `kevinelong/project-template` (private, marked as a template):
`gh repo create <name> --private --template kevinelong/project-template`. It carries `.gitignore` (dependency
block first), `LICENSE.md` (FSL-1.1-MIT, year and licensor filled), a README whose `Version 0.1.1` line starts
the line, `version.py`, a state note, the `docs/rows/` shape explained, and a gate that is red until the README
and `version.py` agree — which is the red-first rule as a working example rather than a paragraph.

The reasoning stays here, because a comment in a scaffold is read by nobody and ages badly.

**The scaffold cannot be trusted to stay true, so it is checked:** `harness-lab/tools/check-template.ps1`
asserts nineteen things the checklist names — the files exist, the dependency block starts `.gitignore`, the
README's line begins with `Version ` and matches `version.py`, the template's own gate passes inside the
template, and `docs/rows/README.md` still explains the row shape and says status is not in git. It is a gate,
not a reminder: run it when the checklist or the template changes, and it fails naming the item.

## A research repository: the shape that let the loop run one (2026-12-03)

A topic nobody's product owns still gets a repository, and it needs the same four things as a code project or the loop
cannot touch it. Measured on the first three (`model-pack-safety`, `local-video-models`, `local-voice-models`):

1. **Rows in git** (`docs/rows/<id>.json`) — the row spec is content. **Never commit `docs/PLAN.json`**: it is a generated
   view, and a generated view that travels is a merge conflict waiting. The row's status is runtime state in
   `logs/plan-state.db`, which `.gitignore` excludes.
2. **A gate that judges structure, not truth** — `scripts/check-findings.ps1`: a dated findings file whose every claim
   carries an `https://` source and a read date, plus a hardware sentence and a limitation sentence. A machine can check
   that shape; it cannot check that a claim is true, and pretending otherwise is the failure this gate exists to avoid.
   A well-formed but wrong file is a reader's job — an unstructured one is always useless.
3. **A registry entry** — `harness-lab/devloop.json`: `test` = the gate command, `version: none`, `branch: main`,
   `budget` in minutes. `version: none` is what tells the driver this row ships nothing and must not touch the number.
4. **One repository per unrelated topic.** Kevin's classification (2026-12-02): agent-process items change our process,
   items related to an existing project feed it, and unrelated topics get their own repository and a worker.

Two things this shape broke on its first night, both now fixed and worth knowing because they fail silently:
the round driver demanded `docs/PLAN.json` and skipped a repository that had rows and a store (`rounds.ps1` now asks the
store when the index is absent), and the keeper had two hard-coded projects so a newly registered repository was never
reached (it now rotates over every registry entry with pending rows and persists its turn).
