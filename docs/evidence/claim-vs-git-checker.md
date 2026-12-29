# Claim-vs-git checker (2026-12-29)

Row: `docs/rows/claim-vs-git-checker.json`
Gate: `python tools/gate-claim-git-check.py` (exits 0 with this file and the tool's selftest).

## Source

arXiv **2612.43023**, "How Far Can Agents' Journals and Retrospectives Be Trusted?"
(2026-12-26), as recorded in `HARNESS-NEWS-2026-12-29.md` §5 item 4:

- two agent-written records (dated journal, session retrospectives) checked against system
  logs, **891 incidents**;
- of **50 sampled incidents**: 21 confirmed, 20 partly confirmed, **8 contradicted**, 1 not
  checkable;
- one handoff claimed all code was pushed when **2 of 3 repositories had unpushed commits**;
- logs contradicted a stated detail in **17** later-form records, **11 of them in the agent's
  own account**.

Our `notes/` files, `TIMEOUT:` claims and manager memos are the same kind of agent-written
record, so a pushed-branch claim is checked against `git ls-remote` rather than believed.

## What was built

`tools/claim-vs-git.py`:

- `--repo PATH [--branch NAME] [--commit SHA] [--remote origin]` resolves the local branch
  head and asks the remote (`git ls-remote --heads origin refs/heads/<branch>`). The claim
  passes only when the branch is on the remote **and** the local head equals the remote head
  (unpushed commits fail); with `--commit`, the commit must also be reachable from the branch.
- A claim naming no `--repo` is refused with exit 2 (`refused: a claim names no repository`)
  rather than guessed.
- `--active` reports every active project in `devloop.json` (the same `noRounds` filter
  `tools/rounds.ps1` uses): branch, local head, origin head, OK / NOT-ON-ORIGIN / UNPUSHED.
  It is read-only and pushes nothing on the user's behalf.

## Selftest

`python tools/claim-vs-git.py --selftest` builds a throwaway bare origin and clone in a temp
directory; no network beyond `ls-remote` of the local bare repo. Output on 2026-12-29:

```
PASS  claim whose branch is not on origin fails  (exit 1: FAIL branch feature is not on origin ...)
PASS  pushed branch passes  (exit 0: OK branch feature is on origin at 5870a8662e03 ...)
PASS  local commit ahead of origin fails  (exit 1: FAIL branch feature has unpushed commits ...)
PASS  claim naming no repo is refused  (exit 2: refused: a claim names no repository)
PASS  claim naming no repo (None) is refused  (exit 2: refused: a claim names no repository)
PASS  commit descendant claim passes with pushed branch  (exit 0: OK branch feature and commit ... are on origin ...)
selftest: OK
```

## What the checker reports on the active repos (2026-12-29)

`python tools/claim-vs-git.py --active` (27 active projects from `devloop.json`, exit 1
because one repo is ahead of its remote):

| project | branch | local | origin | status |
|---|---|---|---|---|
| iimage | master | 210b77e4aa97 | 210b77e4aa97 | OK |
| first-circle | main | d2813ca03423 | d2813ca03423 | OK |
| lumen | main | 4c32232a644f | 4c32232a644f | OK |
| rust_lessons | main | 7c4f410fd745 | 7c4f410fd745 | OK |
| fc | main | 55c0222e877d | 55c0222e877d | OK |
| sim | master | f0118a009060 | f0118a009060 | OK |
| tile-lab | main | a3d1c0ffa13b | a3d1c0ffa13b | OK |
| model-pack-safety | main | 6bf113571e26 | 6bf113571e26 | OK |
| local-video-models | main | a47759d25997 | a47759d25997 | OK |
| local-voice-models | main | 1de799a4a1a7 | 1de799a4a1a7 | OK |
| local-llm-lab | main | c90ea4375e19 | c90ea4375e19 | OK |
| harness-lab | master | 82aaa5626802 | 7dbafa3a0ee7 | UNPUSHED |
| kevin-long-resume-project | main | d5de2c35ab36 | d5de2c35ab36 | OK |
| freecad-keeper | main | cc75718cbc72 | cc75718cbc72 | OK |
| quotes | main | c32f16f5dd8e | c32f16f5dd8e | OK |
| micro | main | a31bfc804d11 | a31bfc804d11 | OK |
| tek-tube | master | afd84514eaa8 | afd84514eaa8 | OK |
| zimage-native | master | afefa11ef384 | afefa11ef384 | OK |
| goproverbs | master | 52b4755b2f83 | 52b4755b2f83 | OK |
| ace-shot-diagrams | main | b6960bf9eb2f | b6960bf9eb2f | OK |
| alien-alley | main | 34e9b0692121 | 34e9b0692121 | OK |
| harness-manager-android | main | 93450d4c25ef | 93450d4c25ef | OK |
| stopmotion250 | main | 99e44402f88a | 99e44402f88a | OK |
| strata | main | 7ba5e3bb73f9 | 7ba5e3bb73f9 | OK |
| 15ball-scoresheet | main | b4bb8993e69e | b4bb8993e69e | OK |
| musictag-lab | main | 6db29eeb5c63 | 6db29eeb5c63 | OK |
| score | main | 184313b90ca0 | 184313b90ca0 | OK |

The single UNPUSHED result is `harness-lab` itself: its local `master` held the plan
bookkeeping commit `82aaa56` (the turn note for this row) that the driver had not yet
pushed to origin at the time of the measurement - the driver owns that push, and the
checker reports it rather than pushing. Every other active repo's local branch head equals
its `origin` head.
