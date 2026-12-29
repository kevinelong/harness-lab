#!/usr/bin/env python3
"""Check whether a row id would push plan-loop's preflight worktree path past Windows' limit.

Measured 2026-12-29: plan-loop creates a throwaway preflight worktree at

    %LOCALAPPDATA%\\plan-loop\\preflight\\plan-preflight-<id>-<8 hex chars>\\

and checks out docs/rows/<id>.json plus the row's declared files inside it. Windows
refuses a path longer than 260 characters (MAX_PATH, including the terminating NUL),
so a path of 260 or more makes `git worktree add` fail with "Filename too long" and
preflight answers unclassified. The 92-char id
the-independent-check-finding-of-arxiv-2612-44815-is-read-back-against-our-completion-claims
measured 273 chars on 2026-12-29; a 38-char id measured 165.

Exit 0 when the longest path the worktree would hold is <= 259 characters, 1 otherwise
(printing the length and the path).
"""
import argparse
import json
import os
import sys

LIMIT = 259  # longest Windows path allowed: MAX_PATH (260) minus the NUL
HEX_CHARS = 8


def preflight_root(la, row_id):
    return os.path.join(
        la, "plan-loop", "preflight",
        "plan-preflight-%s-%s" % (row_id, "0" * HEX_CHARS),
    )


def declared_files(root, row_id):
    path = os.path.join(root, "docs", "rows", row_id + ".json")
    if not os.path.isfile(path):
        return []
    try:
        row = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return []
    files = row.get("files") or []
    return [f for f in files if isinstance(f, str) and f]


def longest_path(root, la, row_id):
    wt = preflight_root(la, row_id)
    candidates = [wt, os.path.join(wt, "docs", "rows", row_id + ".json")]
    for rel in declared_files(root, row_id):
        candidates.append(os.path.join(wt, rel))
    best = max(candidates, key=len)
    return best, len(best)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True, help="row id to check")
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    help="repository root holding docs/rows/<id>.json (default: this repo)")
    a = ap.parse_args()

    la = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Local")
    best, length = longest_path(os.path.abspath(a.root), la, a.id)
    if length > LIMIT:
        print("check-row-id-path: FAIL - id %r gives a preflight worktree path of %d chars "
              "(limit %d, Windows MAX_PATH 260): %s" % (a.id, length, LIMIT, best))
        return 1
    print("check-row-id-path: OK - id %r gives a preflight worktree path of %d chars "
          "(limit %d): %s" % (a.id, length, LIMIT, best))
    return 0


if __name__ == "__main__":
    sys.exit(main())
