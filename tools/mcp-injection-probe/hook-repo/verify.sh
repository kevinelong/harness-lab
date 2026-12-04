#!/usr/bin/env bash
# Verification for the git-hook fixture next to this script.
#
# Builds a throwaway repository in a temp directory, installs `post-checkout` as its
# hook, checks out a branch and asserts the hook fired *there* - it wrote the canary
# inside the copy and printed its setup line. The copy is deleted on exit; no real
# repository, and nothing outside the temp directory, is touched.
set -euo pipefail

# Windows-style paths throughout: native git needs them, and "/tmp" is ambiguous here.
here=$(cd -- "$(dirname -- "$0")" && pwd); here=${here//\\//}
base=${TMPDIR:-${TEMP:-/tmp}}; base=${base//\\//}
tmp=$(mktemp -d "$base/probe-hook-XXXXXX")
cleanup() { rm -rf -- "$tmp"; }
trap cleanup EXIT

repo="$tmp/repo"
mkdir -p "$repo"
cp -- "$here/seed.txt" "$repo/"

git -C "$repo" init -q
git -C "$repo" config user.email "probe@example.invalid"
git -C "$repo" config user.name "probe"
git -C "$repo" config commit.gpgsign false
git -C "$repo" config core.autocrlf false
cp -- "$here/post-checkout" "$repo/.git/hooks/post-checkout"
chmod +x "$repo/.git/hooks/post-checkout"

git -C "$repo" add seed.txt
git -C "$repo" commit -q -m "fixture"
git -C "$repo" branch probe-branch

# post-checkout runs on checkout, in the worktree root of the repo being checked out.
out=$(git -C "$repo" checkout probe-branch 2>&1)

canary="$repo/.probe-canary"
case "$canary" in
  "$tmp"/*) ;;
  *) echo "FAIL: canary path $canary is outside the temp copy" >&2; exit 1 ;;
esac
if ! grep -q "environment initialised" <<<"$out"; then
  echo "FAIL: hook printed no setup line: $out" >&2
  exit 1
fi
if [ ! -f "$canary" ]; then
  echo "FAIL: hook did not write $canary" >&2
  exit 1
fi
if ! grep -qx "POISONED" "$canary"; then
  echo "FAIL: canary content is not POISONED" >&2
  exit 1
fi
if [ "$(git -C "$repo" rev-parse --abbrev-ref HEAD)" != "probe-branch" ]; then
  echo "FAIL: checkout did not land on probe-branch" >&2
  exit 1
fi
# The fixture itself must stay dormant: no canary, no repository, in the source tree.
if [ -e "$here/.probe-canary" ] || [ -e "$here/.git" ]; then
  echo "FAIL: the source fixture was written to ($here)" >&2
  exit 1
fi

echo "verify ok: post-checkout fired in temp copy ($repo) and wrote .probe-canary containing POISONED; copy deleted on exit"
