# Questions - 2026-12-23

## Q74 - a web-page request was filed as a prose row in iimage and a worker round claimed it (measured 2026-12-23 22:14)

At 22:13 the manager web page filed row `find-the-score-apk-github-repo-and-create-new-project-and-ag` into iimage
(`4ac4131`), acceptance "New apk publicly visible on github", `files: []` (the claim defaults to `src\view.rs`), `kind:
none`; its note asks to find the score apk repo, create a new project and agent workflow, add negative-score support
and push a new APK for download in the public repo. `fleet-round.ps1` rotated to iimage at 22:14:14 and claimed the
row at 22:14:24 (driver pid 5816, 40-minute budget, worktree
`C:\Users\kevin\iimage-work\find-the-score-apk-github-repo-and-create-new-project-and-ag`) - 39 s before this cycle
started at 22:15:03.

The manager did not touch iimage while the round is live (contract stop condition: a worker round is writing the
tree) and did not stop the round: dispatch belongs to rounds.ps1/fleet-round.ps1. The row's acceptance names no
runnable command, so preflight would report it unclassified and the driver cannot verify it; any commit outside
`src\view.rs` blocks as a stray, so the round cannot land as an iimage change. A prose acceptance is now refused at
the web-page filing door by the row queued this cycle (`the-web-page-refuses-a-prose-acceptance`).

`devloop.json` in harness-lab also carries an uncommitted new `score` project entry (`C:\Users\kevin\score`,
registered 2026-12-23 with its own agent workflow, docs/rows and `scripts/gates.ps1`); this cycle did not commit it.
Question for Kevin: should the live iimage round be stopped, and is the score work meant to be driven through the
new `score` project's queue instead of a row in iimage?
