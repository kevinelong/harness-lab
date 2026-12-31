#!/usr/bin/env python3
"""Whether two declared path patterns can name the same file.

Two live workers may run side by side when no file name can fit both of their
declared path patterns. This module answers exactly that:

    patterns_overlap(left, right) -> bool

a* and *b do overlap ("ab" fits both); add*.py and list*.py do not. The rule is
case-insensitive on every system, so a case-insensitive filesystem cannot make
two "distinct" patterns collide. Semantics:

  *            any run of characters except '/'
  ?            one character except '/'
  **           any run of characters including '/'
  **/          zero or more whole path segments (src/**/*.py matches src/x.py
               and src/a/b/c.py)
  [abc] [a-z]  one character from the class; [!abc] or [^abc] negates it
  {a,b}        alternatives (nested braces allowed)
  docs/        a folder: covers everything below it (docs/** )
  \\           normalised to '/'
  ./           leading './' is dropped

A pattern without a '/' is matched at the repository root only (full-path
match), not at any depth.

Anything the parser cannot read with certainty - an unclosed '[', an unmatched
'{', a reversed range, an empty pattern, braces that expand past the cap, a
pattern too long to read safely - is reported as an overlap: a second worker is
refused rather than pointed at the same file.

CLI:
  python tools/pattern-overlap.py --selftest
      prints one line per pair asked both ways round, in the form
      '<left> | <right> -> overlap' or '<left> | <right> -> no overlap',
      exits 0 when every pair behaves as stated and 1 otherwise.
  python tools/pattern-overlap.py --random-check N [--seed S] [--paths P]
      samples N random pattern pairs over a small alphabet; every overlap
      reported must carry a witness path that matches both patterns, and no
      sampled path may match both patterns of a pair reported as no overlap.
      Exits 0 when both hold, 1 otherwise.
"""
import argparse
import random
import sys
from collections import deque

__all__ = ["PatternError", "matches", "patterns_overlap"]

MAX_PATTERN_CHARS = 4096
MAX_BRACE_ALTERNATIVES = 256
_PROBE_CHARS = [chr(c) for c in range(ord("a"), ord("z") + 1)] + \
               [chr(c) for c in range(ord("0"), ord("9") + 1)] + list("_-.~")


class PatternError(ValueError):
    """A pattern that cannot be read with certainty; callers fail closed."""


class _Pred(object):
    """One transition label: chars allowed by allow_slash, pos and neg."""
    __slots__ = ("allow_slash", "pos", "neg")

    def __init__(self, allow_slash, pos=None, neg=()):
        self.allow_slash = allow_slash
        self.pos = None if pos is None else frozenset(pos)
        self.neg = frozenset(neg)


_ANY = _Pred(True)
_ANY_NON_SLASH = _Pred(False)
_SLASH = _Pred(True, pos="/")


def _literal(ch):
    return _SLASH if ch == "/" else _Pred(False, pos=ch)


def _accepts(pred, ch):
    if ch == "/" and not pred.allow_slash:
        return False
    if pred.pos is not None and ch not in pred.pos:
        return False
    return ch not in pred.neg


def _intersect_preds(p, q):
    """One character accepted by both predicates, or None when there is none."""
    allow_slash = p.allow_slash and q.allow_slash
    if p.pos is None:
        pos = q.pos
    elif q.pos is None:
        pos = p.pos
    else:
        pos = p.pos & q.pos
    neg = p.neg | q.neg
    if pos is not None:
        for ch in sorted(pos):
            if ch == "/":
                if allow_slash and ch not in neg:
                    return ch
            elif ch not in neg:
                return ch
        return None
    for ch in _PROBE_CHARS:
        if ch not in neg:
            return ch
    if allow_slash and "/" not in neg:
        return "/"
    k = 0x100
    while chr(k) in neg:
        k += 1
    return chr(k)


# --- pattern -> NFA -------------------------------------------------------

def _expand_braces(pattern, cap=MAX_BRACE_ALTERNATIVES):
    """Expand {a,b} alternatives; raise PatternError on unmatched '{' or overflow."""
    budget = [cap]

    def walk(text):
        i = 0
        while i < len(text):
            if text[i] == "{":
                level = 0
                start = i + 1
                parts = []
                j = i
                while j < len(text):
                    c = text[j]
                    if c == "{":
                        level += 1
                    elif c == "}":
                        level -= 1
                        if level == 0:
                            parts.append(text[start:j])
                            break
                    elif c == "," and level == 1:
                        parts.append(text[start:j])
                        start = j + 1
                    j += 1
                if level != 0 or j >= len(text):
                    raise PatternError("unmatched '{' in %r" % pattern)
                for part in parts:
                    for alt in walk(text[:i] + part + text[j + 1:]):
                        yield alt
                return
            i += 1
        if budget[0] <= 0:
            raise PatternError("brace expansion exceeds %d alternatives" % cap)
        budget[0] -= 1
        yield text

    return list(walk(pattern))


def _parse_class(text, i):
    """Parse [...] at text[i]; return (pred, next_index). Unclosed '[' raises."""
    n = len(text)
    j = i + 1
    neg = False
    if j < n and text[j] in ("!", "^"):
        neg = True
        j += 1
    chars = set()
    if j < n and text[j] == "]":
        chars.add("]")
        j += 1
    while j < n and text[j] != "]":
        if j + 2 < n and text[j + 1] == "-" and text[j + 2] != "]":
            lo, hi = text[j], text[j + 2]
            if ord(lo) > ord(hi):
                raise PatternError("reversed range in character class %r" % text)
            for code in range(ord(lo), ord(hi) + 1):
                chars.add(chr(code))
            j += 3
        else:
            chars.add(text[j])
            j += 1
    if j >= n:
        raise PatternError("unclosed '[' in %r" % text)
    if neg:
        return _Pred(False, neg=chars), j + 1
    return _Pred(False, pos=chars), j + 1


def _tokens(pattern):
    if len(pattern) > MAX_PATTERN_CHARS:
        raise PatternError("pattern is longer than %d characters" % MAX_PATTERN_CHARS)
    p = _strip_dot_slash(pattern).lower()
    if not p:
        raise PatternError("empty pattern")
    if p.endswith("/"):
        p += "**"
    out = []
    i = 0
    n = len(p)
    while i < n:
        c = p[i]
        if c == "*":
            j = i
            while j < n and p[j] == "*":
                j += 1
            if j - i >= 2:
                if j < n and p[j] == "/":
                    out.append(("globstar_dir", None))
                    i = j + 1
                else:
                    out.append(("globstar", None))
                    i = j
            else:
                out.append(("star", None))
                i += 1
        elif c == "?":
            out.append(("any", None))
            i += 1
        elif c == "[":
            pred, i = _parse_class(p, i)
            out.append(("class", pred))
        else:
            out.append(("char", c))
            i += 1
    return out


class _NFA(object):
    def __init__(self):
        self.eps = []
        self.trans = []

    def state(self):
        self.eps.append([])
        self.trans.append([])
        return len(self.eps) - 1


def _link(nfa, pred):
    s = nfa.state()
    a = nfa.state()
    nfa.trans[s].append((pred, a))
    return s, a


def _star_link(nfa, pred):
    """Zero or more pred: loop at start, epsilon from start to accept."""
    s = nfa.state()
    a = nfa.state()
    nfa.eps[s].append(a)
    nfa.trans[s].append((pred, s))
    return s, a


def _globstar_dir_link(nfa):
    """(?:.*/)? - zero or more whole path segments."""
    s = nfa.state()
    a = nfa.state()
    nfa.eps[s].append(a)
    nfa.trans[s].append((_ANY, s))
    nfa.trans[s].append((_SLASH, a))
    return s, a


def _strip_dot_slash(text):
    p = text.replace("\\", "/")
    while p.startswith("./"):
        p = p[2:]
    return p


def _compile(pattern):
    if not isinstance(pattern, str):
        raise PatternError("pattern is not a string")
    alts = [a for a in _expand_braces(pattern) if _strip_dot_slash(a) != ""]
    if not alts:
        raise PatternError("empty pattern")
    nfa = _NFA()
    start = nfa.state()
    accept = nfa.state()
    for alt in alts:
        toks = _tokens(alt)
        cur = nfa.state()
        nfa.eps[start].append(cur)
        for kind, val in toks:
            if kind == "char":
                s, a = _link(nfa, _literal(val))
            elif kind == "any":
                s, a = _link(nfa, _ANY_NON_SLASH)
            elif kind == "class":
                s, a = _link(nfa, val)
            elif kind == "star":
                s, a = _star_link(nfa, _ANY_NON_SLASH)
            elif kind == "globstar":
                s, a = _star_link(nfa, _ANY)
            else:
                s, a = _globstar_dir_link(nfa)
            nfa.eps[cur].append(s)
            cur = a
        nfa.eps[cur].append(accept)
    return nfa, start, accept


# --- matching and overlap -------------------------------------------------

def _closure(nfa, states):
    out = set(states)
    stack = list(states)
    while stack:
        u = stack.pop()
        for v in nfa.eps[u]:
            if v not in out:
                out.add(v)
                stack.append(v)
    return out


def matches(pattern, path):
    """True when path fits pattern under the documented semantics."""
    nfa, start, accept = _compile(pattern)
    p = str(path).replace("\\", "/").lower()
    cur = _closure(nfa, [start])
    for ch in p:
        nxt = set()
        for u in cur:
            for pred, v in nfa.trans[u]:
                if _accepts(pred, ch):
                    nxt.add(v)
        if not nxt:
            return False
        cur = _closure(nfa, nxt)
    return accept in cur


def _witness(left, right):
    """A path fitting both patterns, or None when none exists; raises PatternError."""
    n1, s1, a1 = _compile(left)
    n2, s2, a2 = _compile(right)
    start = (s1, s2)
    prev = {start: None}
    queue = deque([start])
    while queue:
        u, v = queue.popleft()
        if u == a1 and v == a2:
            chars = []
            cur = (u, v)
            while prev[cur] is not None:
                pu, pv, ch = prev[cur]
                if ch is not None:
                    chars.append(ch)
                cur = (pu, pv)
            return "".join(reversed(chars))
        for nu in n1.eps[u]:
            nxt = (nu, v)
            if nxt not in prev:
                prev[nxt] = (u, v, None)
                queue.append(nxt)
        for nv in n2.eps[v]:
            nxt = (u, nv)
            if nxt not in prev:
                prev[nxt] = (u, v, None)
                queue.append(nxt)
        for p1, tu in n1.trans[u]:
            for p2, tv in n2.trans[v]:
                ch = _intersect_preds(p1, p2)
                if ch is not None:
                    nxt = (tu, tv)
                    if nxt not in prev:
                        prev[nxt] = (u, v, ch)
                        queue.append(nxt)
    return None


def patterns_overlap(left, right):
    """True when some file path can fit both patterns (case-insensitive).

    Unreadable patterns fail closed: True, so a second worker is refused.
    """
    if not isinstance(left, str) or not isinstance(right, str):
        return True
    try:
        return _witness(left, right) is not None
    except PatternError:
        return True


# --- selftest and random check -------------------------------------------

SELFTEST_PAIRS = (
    ("add*.py", "list*.py", False),
    ("a*", "*b", True),
    ("src/Foo*.rs", "src/foo1.rs", True),
    ("src/**/*.py", "src/a/b/c.py", True),
    ("{a,b}.txt", "b.txt", True),
    ("docs/", "docs/plan.json", True),
    ("src/[", "src/x.py", True),
)


def selftest():
    bad = []
    for left, right, expect in SELFTEST_PAIRS:
        for a, b in ((left, right), (right, left)):
            got = patterns_overlap(a, b)
            print("%s | %s -> %s" % (a, b, "overlap" if got else "no overlap"))
            if got != expect:
                bad.append("%s | %s expected %s, got %s"
                           % (a, b, "overlap" if expect else "no overlap",
                              "overlap" if got else "no overlap"))
    for msg in bad:
        sys.stderr.write("selftest: FAIL - %s\n" % msg)
    return 1 if bad else 0


_PATTERN_PARTS = ("a", "b", "c", "*", "**", "?", "[ab]", "[!a]", "{a,b}", ".", "/")
_PATH_CHARS = "abc./"


def random_check(count, seed=1, paths=1000):
    rng = random.Random(seed)
    pool = set()
    while len(pool) < paths:
        n = rng.randint(1, 8)
        p = "".join(rng.choice(_PATH_CHARS) for _ in range(n))
        if p.strip("/"):
            pool.add(p)
    pool = sorted(pool)
    vocab = []
    for _ in range(120):
        k = rng.randint(1, 4)
        vocab.append("".join(rng.choice(_PATTERN_PARTS) for _ in range(k)))
    vocab = sorted(set(vocab))
    match_cache = {}

    def matched_paths(pat):
        if pat not in match_cache:
            try:
                match_cache[pat] = frozenset(p for p in pool if matches(pat, p))
            except PatternError:
                match_cache[pat] = None
        return match_cache[pat]

    pairs = 0
    overlaps = 0
    unchecked = 0
    sound_fail = []
    misses = []
    for _ in range(count):
        left = rng.choice(vocab)
        right = rng.choice(vocab)
        pairs += 1
        got = patterns_overlap(left, right)
        if got:
            try:
                w = _witness(left, right)
            except PatternError:
                unchecked += 1
                continue
            if w is None or not (matches(left, w) and matches(right, w)):
                sound_fail.append((left, right, w))
                continue
            overlaps += 1
        else:
            ml = matched_paths(left)
            mr = matched_paths(right)
            if ml and mr and (ml & mr):
                miss = sorted(ml & mr)[:3]
                misses.append((left, right, miss))
    print("random-check: %d pair(s), %d overlapping (witness matched both), "
          "%d unreadable (failed closed), %d soundness failure(s), "
          "%d missed shared path(s), %d path(s), %d pattern(s)"
          % (pairs, overlaps, unchecked, len(sound_fail), len(misses),
             len(pool), len(vocab)))
    for left, right, w in sound_fail[:10]:
        print("  SOUNDNESS %r | %r witness %r" % (left, right, w))
    for left, right, miss in misses[:10]:
        print("  MISS %r | %r shared %r" % (left, right, miss))
    return 1 if (sound_fail or misses) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--selftest", action="store_true",
                    help="print each selftest pair both ways round and exit 0 when all hold")
    ap.add_argument("--random-check", type=int, default=0,
                    help="sample N random pattern pairs and check witnesses and sampled paths")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--paths", type=int, default=1000,
                    help="size of the sampled path pool for --random-check")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.random_check:
        return random_check(args.random_check, args.seed, args.paths)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
