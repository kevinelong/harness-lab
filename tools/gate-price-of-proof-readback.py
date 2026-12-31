#!/usr/bin/env python3
"""Gate for s5-price-of-proof-readback.

Fails at base because docs/evidence/s5-price-of-proof-readback.md does not exist.
After the evidence lands it checks the claims the row's acceptance names, not just
the bare numbers: the formal spec is the cheapest intervention, natural-language-only
Lean successes dropped the required theorem, the first verifier-feedback repair round
beats all deeper rounds, the model listed at 1.7x per-token delivered accepted
functions 2.8x cheaper (6 vs 2), and hidden reasoning tokens dominate the bill.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence", "s5-price-of-proof-readback.md")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(EV):
    fail("docs/evidence/s5-price-of-proof-readback.md is missing")
text = open(EV, encoding="utf-8").read()
low = text.lower()

need = ["2612.49132", "2026-12-30", "2.8", "verifier-accepted", "1.7",
        "6 vs 2", "hidden reasoning"]
missing = [n for n in need if n.lower() not in low]
if missing:
    fail("evidence missing: %s" % ", ".join(missing))

groups = [
    ("submitted date 2026-12-30", ["2026-12-30"]),
    ("the formal spec named the cheapest intervention",
     ["formal spec", "formal specification"]),
    ("cheapest", ["cheapest"]),
    ("natural-language-only Lean successes dropped the required theorem",
     ["natural-language-only", "natural language only", "natural-language only"]),
    ("theorem dropped", ["dropped the required theorem", "dropped the theorem",
                         "silently dropped the required theorem"]),
    ("first verifier-feedback repair round beats all deeper rounds",
     ["first verifier-feedback repair round", "first repair round"]),
    ("deeper rounds beaten", ["all deeper rounds", "deeper rounds", "deeper"]),
    ("1.7x per-token vs 2.8x cheaper accepted function", ["1.7", "2.8"]),
    ("6 vs 2 accepted functions", ["6 vs 2"]),
    ("hidden reasoning tokens dominate the bill", ["hidden reasoning"]),
    ("cost per verifier-accepted function", ["cost per verifier-accepted function",
                                             "per verifier-accepted function"]),
]
for label, options in groups:
    if not any(o in low for o in options):
        fail("evidence missing %s (one of: %s)" % (label, " / ".join(options)))

print("gate: OK - 2612.49132 The Price of Proof recorded")
sys.exit(0)
