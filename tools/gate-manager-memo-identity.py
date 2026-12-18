#!/usr/bin/env python3
"""Base-failing gate: the manager memo signature must change for real state changes.

Checks tools/manager.py's memo_signature(held, review, blocked, nightly) against synthetic inputs:
  - identical inputs -> equal
  - PR number change -> differs
  - same PR, new head SHA -> differs
  - another repo reuses PR number -> differs
  - different row blocked with same count -> differs
  - new nightly failure -> differs
"""
import importlib.util
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent.parent
mod_path = root / "tools" / "manager.py"
spec = importlib.util.spec_from_file_location("manager", mod_path)
manager = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)

if not hasattr(manager, "memo_signature"):
    print("gate: manager.py has no memo_signature(held, review, blocked, nightly)")
    sys.exit(1)

base_held = [{"repo": "lumen", "number": 14, "head": "aaa111"}]
base_review = [{"repo": "fc", "number": 9, "head": "bbb222"}]
base_blocked = [{"repo": "iimage", "row": "row-a"}]
base_nightly = [{"repo": "iimage", "gate": "gate-bump-subject", "rev": "abc123"}]

s0 = manager.memo_signature(base_held, base_review, base_blocked, base_nightly)
if manager.memo_signature(base_held, base_review, base_blocked, base_nightly) != s0:
    print("gate: identical inputs gave different signatures")
    sys.exit(1)

cases = {
    "new PR number": ([{"repo": "lumen", "number": 15, "head": "aaa111"}], base_review, base_blocked, base_nightly),
    "changed PR head": ([{"repo": "lumen", "number": 14, "head": "ccc333"}], base_review, base_blocked, base_nightly),
    "same PR number in another repo": ([{"repo": "fc", "number": 14, "head": "aaa111"}], base_review, base_blocked, base_nightly),
    "different blocked row, same count": (base_held, base_review, [{"repo": "iimage", "row": "row-b"}], base_nightly),
    "new nightly failure": (base_held, base_review, base_blocked, [{"repo": "iimage", "gate": "gate-installed-binary", "rev": "abc123"}]),
}
for name, args in cases.items():
    if manager.memo_signature(*args) == s0:
        print(f"gate: memo_signature did not change for {name}")
        sys.exit(1)
print("manager memo identity gate: passed")
