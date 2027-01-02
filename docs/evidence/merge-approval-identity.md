# A merge approval is keyed to the pull request head it reviewed (2027-01-02)

Row `merge-approval-identity`. Branch `plan/merge-approval-identity`.

Source: HARNESS-NEWS-2027-01-01 ranked shortlist 3, arXiv 2612.50241 "XTwin": duplicate irreversible side effects and
TOCTOU target drift across timeouts, crashes and human approvals, fixed by keying a side effect to an approval identity
so a drifted target cannot execute. At base the manager's merge of a held pull request was authorised by row
state alone (`tools/manager-loop.ps1` brief, held-PR paragraph); nothing tied it to the head SHA that was reviewed.
`memo_signature` already named held PRs as `repo#number@head`, so the form existed without a recorded approval or a
check.

## What changed

`tools/manager.py`:

- `approval_identity(repo, number, head)` returns `<repo>#<number>@<head>`.
- `record_merge_approval(root, repo, number, head, who, note='')` writes `docs/reviews/merge-approvals.json`, commits
  exactly that path and pushes when a remote exists; a repeat of the same repo+number+head returns `changed: false`
  and writes nothing.
- `approval_check(root, repo, number, current_head)` returns `{allowed, identity, reason}`: allowed only on an exact
  repo+number+head match; a drifted head is refused naming both the approved and the current identity; an unapproved
  target is refused naming its identity; another repository's same number or another number never matches.
- CLI `--approve-merge REPO --pr N --head SHA --text WHO` and `--check-merge-approval REPO --pr N --head SHA`
  (exit 1 on refusal, reason naming both identities).
- `--selftest-approval`: narrow offline fixture against one throwaway git repo, printing the fixture lines
  `fixture approval-identity:`, `fixture approval-drift-refusal:` and `fixture approval-same-target-allowed:`.

`tools/manager-loop.ps1` brief, held-PR paragraph: the merge step now records the approval at the PR head's approval
identity and checks it with `--check-merge-approval` before merging.

`docs/LOOP-MANAGEMENT.md`: new section "A merge approval is keyed to the pull request head it reviewed (2027-01-02)"
naming the rule.

`tools/gate-merge-approval-identity.py`: the row's own gate (shipped with the row), checking the API, the JSON record
and its commit, idempotency, drift refusal naming both identities, cross-repo/cross-number non-match, CLI exit codes,
the offline selftest's fixture lines, the doc/brief/evidence wording and `tools/check-docs.py`.

## Evidence

Commands run on this branch after the last edit (measured 2027-01-02):

- `python tools/gate-merge-approval-identity.py` -> exit 0, all checks PASS.
- `python tools/manager.py --selftest-approval` -> exit 0, prints `fixture approval-identity:
  kevinelong/harness-lab#12@aaa111`, `fixture approval-same-target-allowed: ...` and `fixture approval-drift-refusal:
  refused: merge approval is for kevinelong/harness-lab#12@aaa111, but the current target is
  kevinelong/harness-lab#12@bbb222 (the head drifted)`.
- `python tools/check-docs.py --root .` -> exit 0.
- `python tools/manager.py --selftest` -> exit 0.
- CLI in a throwaway git repo: `--approve-merge kevinelong/harness-lab --pr 7 --head abc999 --text kevin` exited 0 and
  committed; the repeat returned `changed: false`; `--check-merge-approval ... --head abc999` returned `allowed: true`
  exit 0.
