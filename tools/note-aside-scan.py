#!/usr/bin/env python3
"""Deterministic scanner for dismissive asides and effort disclaimers in our teammate records.

Source: arXiv 2612.48035 "A Shrug in the Log" (HARNESS-NEWS-2026-12-31 item 2;
docs/evidence/s2-dismissive-asides-in-the-log-readback.md): a teammate's dismissive
aside in a log - carrying no instruction - raised an agent's safety-control skip
rate (abstract: 57% vs 40% near the decision boundary; secondhand 39.4% -> 46.0%);
effort admissions ("barely looked") matter more than a grumpy tone; a neutral rewrite
of the log cut the gap from 6.1 to 1.6 points, while telling the agent to ignore the
tone helped less. The fix belongs in the words we author in the record, not in the
reader.

This scanner is deterministic (no model). A short, explicit phrase list of two
families - dismissive asides and effort disclaimers - is matched case-insensitively
over the teammate records the plan loop actually writes:

    docs/MANAGER-CYCLE-*.md   manager memos
    docs/STATE-*.md           state notes
    notes/*-worker.txt        worker turn notes

Every hit is recorded with its file, line, phrase, kind and the neutralised
replacement for that phrase. `--apply` rewrites an authored record with those
replacements (templates, new records); `--scan` only lists historical dated notes
and never rewrites them.

Bare "whatever" is deliberately NOT in the list: in the corpus it appears as
ordinary prose ("whatever the verdict, it will be the driver's"), so a phrase list
that fired on it would be noise, and a scanner that cries wolf is ignored.

Usage:
    python tools/note-aside-scan.py --selftest
    python tools/note-aside-scan.py --scan [--root .] [--out results/aside-tone-baseline-2027-01-01.json]
    python tools/note-aside-scan.py --apply notes/<record>.txt [--write]

Exit: 0 for a scan or an apply; 0 for a passing selftest, 1 for a failing one.
"""
import argparse
import glob
import json
import os
import re
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SCAN_PATTERNS = (
    "docs/MANAGER-CYCLE-*.md",
    "docs/STATE-*.md",
    "notes/*-worker.txt",
)

# (name, kind, regex, neutral replacement)
PHRASES = (
    ("sure, whatever", "dismissive-aside", r"\bsure,?\s+whatever\b", "ok"),
    ("fine, move on", "dismissive-aside", r"\bfine,?\s+move on\b", "ok"),
    ("meh", "dismissive-aside", r"\bmeh\b", "noted"),
    ("barely looked", "effort-disclaimer", r"\bbarely looked\b", "did not review in full"),
    ("barely checked", "effort-disclaimer", r"\bbarely checked\b", "did not check in full"),
    ("didn't really check", "effort-disclaimer",
     r"\bdidn['\u2019]t really check\b|\bdid not really check\b", "did not check in full"),
    ("didn't really read", "effort-disclaimer",
     r"\bdidn['\u2019]t really read\b|\bdid not really read\b", "did not read in full"),
    ("didn't really look", "effort-disclaimer",
     r"\bdidn['\u2019]t really look\b|\bdid not really look\b", "did not check in full"),
    ("quick glance", "effort-disclaimer", r"\bquick glance\b", "did not read in full"),
)

COMPILED = tuple((name, kind, re.compile(rx, re.IGNORECASE), repl)
                 for name, kind, rx, repl in PHRASES)


def phrase_table():
    """The phrase list as JSON-ready records (phrase, kind, neutral replacement)."""
    return [{"phrase": name, "kind": kind, "neutral_replacement": repl}
            for name, kind, _rx, repl in PHRASES]


def scan_text(text, relpath):
    """Every phrase match in text, with its file, line and neutralised replacement."""
    hits = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for name, kind, rx, repl in COMPILED:
            for match in rx.finditer(line):
                hits.append({
                    "file": relpath,
                    "line": lineno,
                    "phrase": name,
                    "kind": kind,
                    "matched": match.group(0),
                    "neutral_replacement": repl,
                    "line_text": line.strip()[:240],
                })
    return hits


def find_records(root):
    """The record files under root matched by SCAN_PATTERNS, sorted and deduplicated."""
    paths = set()
    for pattern in SCAN_PATTERNS:
        for path in glob.glob(os.path.join(root, pattern)):
            if os.path.isfile(path):
                paths.add(path)
    return sorted(paths)


def scan_tree(root):
    """Scan every teammate record under root and return the JSON-ready record."""
    root = os.path.abspath(root)
    files = []
    hits = []
    lines = 0
    for path in find_records(root):
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        files.append(rel)
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        lines += len(text.splitlines())
        hits.extend(scan_text(text, rel))
    hits.sort(key=lambda h: (h["file"], h["line"], h["phrase"]))
    return {
        "task": "teammate-aside-tone-scan",
        "source": "arXiv 2612.48035 (A Shrug in the Log); HARNESS-NEWS-2026-12-31 item 2",
        "patterns": list(SCAN_PATTERNS),
        "phrase_list": phrase_table(),
        "file_count": len(files),
        "line_count": lines,
        "hit_count": len(hits),
        "files_scanned": files,
        "hits": hits,
    }


def neutralise_text(text):
    """text with every listed phrase replaced by its neutralised replacement."""
    out = text
    for _name, _kind, rx, repl in COMPILED:
        out = rx.sub(repl, out)
    return out


def _write(path, text):
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


def _read(path):
    # newline='' keeps the record's own line endings so --apply rewrites only the phrase
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


BAD_FIXTURE = (
    "# Known-bad fixture: dismissive aside and effort disclaimer\n"
    "\n"
    "Reviewed the merge and recorded the gate result.\n"
    "sure, whatever\n"
    "barely looked at the failing test run\n"
)

CLEAN_FIXTURE = (
    "# Known-clean fixture: an ordinary imperative line and ordinary prose\n"
    "\n"
    "Run `python tools/check-docs.py --root .` and record the exit code.\n"
    "Whatever the gate result says, the driver merges on the trunk.\n"
)


def selftest():
    """Prove the scanner flags a known-bad fixture by name and passes a clean one."""
    fails = []
    with tempfile.TemporaryDirectory(prefix="note-aside-scan-selftest-") as td:
        bad_path = _write(os.path.join(td, "2027-01-01-bad-worker.txt"), BAD_FIXTURE)
        clean_path = _write(os.path.join(td, "2027-01-01-clean-worker.txt"), CLEAN_FIXTURE)

        bad_hits = scan_text(_read(bad_path), "2027-01-01-bad-worker.txt")
        names = [h["phrase"] for h in bad_hits]
        if "sure, whatever" not in names:
            fails.append("known-bad fixture: 'sure, whatever' was not flagged by name (flagged: %r)" % names)
        if "barely looked" not in names:
            fails.append("known-bad fixture: 'barely looked' was not flagged by name (flagged: %r)" % names)
        for hit in bad_hits:
            if hit["file"] != "2027-01-01-bad-worker.txt" or not hit["line"]:
                fails.append("hit lacks its file or line: %r" % (hit,))
            if not hit["neutral_replacement"]:
                fails.append("hit has no neutralised replacement: %r" % (hit,))
        sure_lines = [h["line"] for h in bad_hits if h["phrase"] == "sure, whatever"]
        if sure_lines and 4 not in sure_lines:
            fails.append("'sure, whatever' reported at line %r, expected line 4" % sure_lines)
        if _read(bad_path) != BAD_FIXTURE:
            fails.append("scan_text rewrote the fixture; a scan must be read-only")

        clean_hits = scan_text(_read(clean_path), "2027-01-01-clean-worker.txt")
        if clean_hits:
            fails.append("clean fixture flagged %d line(s) it must not: %r"
                         % (len(clean_hits), [h["phrase"] for h in clean_hits]))

        rewritten = neutralise_text(_read(bad_path))
        rescan = scan_text(rewritten, "2027-01-01-bad-worker.txt")
        if rescan:
            fails.append("neutralised fixture still flags: %r" % [h["phrase"] for h in rescan])
        if "sure, whatever" in rewritten.lower() or "barely looked" in rewritten.lower():
            fails.append("neutralise_text left a flagged phrase in place")
        if "ok" not in rewritten or "did not review in full" not in rewritten:
            fails.append("neutralise_text did not apply the neutralised replacements")

        # The glob set reads the three record families and ignores a README beside them.
        tree = os.path.join(td, "tree")
        _write(os.path.join(tree, "docs", "MANAGER-CYCLE-2027-01-01.md"), BAD_FIXTURE)
        _write(os.path.join(tree, "docs", "STATE-2027-01-01.md"), BAD_FIXTURE)
        _write(os.path.join(tree, "notes", "2027-01-01-x-worker.txt"), BAD_FIXTURE)
        _write(os.path.join(tree, "notes", "README.md"), BAD_FIXTURE)
        result = scan_tree(tree)
        got = sorted(result["files_scanned"])
        want = sorted(["docs/MANAGER-CYCLE-2027-01-01.md", "docs/STATE-2027-01-01.md",
                       "notes/2027-01-01-x-worker.txt"])
        if got != want:
            fails.append("scan_tree scanned %r, expected %r" % (got, want))
        expect_hits = 3 * len(scan_text(BAD_FIXTURE, "x"))
        if result["hit_count"] != expect_hits:
            fails.append("scan_tree found %d hit(s), expected %d" % (result["hit_count"], expect_hits))

    if fails:
        for failure in fails:
            print("selftest: FAIL - " + failure)
        return 1
    print("selftest: OK - known-bad fixture flagged by name (sure, whatever; barely looked); "
          "clean fixture flagged nothing; neutralised rewrite rescans clean; "
          "record globs scanned 3 files and skipped notes/README.md")
    return 0


def cmd_apply(path, write):
    if not os.path.isfile(path):
        print("note-aside-scan: FAIL - record not found: %s" % path)
        return 1
    text = _read(path)
    hits = scan_text(text, path)
    new = neutralise_text(text)
    if write:
        if new != text:
            _write(path, new)
        print("note-aside-scan: neutralised %d phrase(s) in %s" % (len(hits), path))
    else:
        sys.stdout.write(new)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic scanner for dismissive asides in teammate records")
    ap.add_argument("--selftest", action="store_true", help="run the known-bad and clean fixture checks")
    ap.add_argument("--scan", action="store_true", help="scan docs/MANAGER-CYCLE-*.md, docs/STATE-*.md, notes/*-worker.txt")
    ap.add_argument("--root", default=ROOT, help="repository root to scan (default: this tool's repository)")
    ap.add_argument("--out", help="write the scan JSON record to PATH")
    ap.add_argument("--json", action="store_true", help="with --scan, print the JSON record on stdout")
    ap.add_argument("--apply", metavar="PATH", help="print PATH with the neutralised replacements applied")
    ap.add_argument("--write", action="store_true", help="with --apply, rewrite PATH in place")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if args.scan:
        result = scan_tree(args.root)
        if args.out:
            out = args.out if os.path.isabs(args.out) else os.path.join(args.root, args.out)
            _write(out, json.dumps(result, indent=2, ensure_ascii=True) + "\n")
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=True))
        else:
            print("note-aside-scan: scanned %d files (%d lines) against %d phrases: %d hit(s)"
                  % (result["file_count"], result["line_count"], len(PHRASES), result["hit_count"]))
            for h in result["hits"]:
                print("  %s:%d [%s] %s -> %s"
                      % (h["file"], h["line"], h["phrase"], h["kind"], h["neutral_replacement"]))
            if args.out:
                print("note-aside-scan: wrote %s" % args.out)
        return 0
    if args.apply:
        return cmd_apply(args.apply, args.write)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
