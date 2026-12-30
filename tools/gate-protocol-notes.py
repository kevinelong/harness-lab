#!/usr/bin/env python3
"""Gate for the-protocol-note-gate-passes.

Red at base (measured 2026-12-29 18:05): tools/notes-index.ps1 does not exist, notes/INDEX.md is
missing, and tools/protocol-check.ps1 -Json exits 1 with
  FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt   (line 2 is '=' * 73, a setext heading)
  FAIL notes/INDEX.md is missing - run tools/notes-index.ps1               (the tool has never existed)
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROTOCOL_CHECK = os.path.join(ROOT, "tools", "protocol-check.ps1")
NOTES_INDEX = os.path.join(ROOT, "tools", "notes-index.ps1")
INDEX_MD = os.path.join(ROOT, "notes", "INDEX.md")

NOTE_FAIL_MARKERS = ("note without a heading", "notes/INDEX.md is missing", "notes/INDEX.md is stale")


def run_protocol(repo):
    p = subprocess.run(
        ["powershell", "-NoProfile", "-File", PROTOCOL_CHECK, "-Repo", repo, "-Json"],
        capture_output=True, text=True, timeout=300)
    out = (p.stdout or "").strip()
    try:
        data = json.loads(out) if out else None
    except Exception:
        data = None
    return p.returncode, data, out + "\n" + (p.stderr or "")


def note_failures(data):
    if not data:
        return None
    return [f for f in data.get("failures", []) if any(m in f for m in NOTE_FAIL_MARKERS)]


def main():
    checks = 0
    failed = 0

    def check(name, ok, detail=""):
        nonlocal checks, failed
        checks += 1
        if ok:
            print("PASS  %s" % name)
        else:
            failed += 1
            print("FAIL  %s  %s" % (name, detail))

    check("tools/notes-index.ps1 exists", os.path.isfile(NOTES_INDEX))

    # --- this repo's own notes ---
    notes_dir = os.path.join(ROOT, "notes")
    note_files = sorted(n for n in os.listdir(notes_dir)
                        if n not in ("README.md", "INDEX.md")
                        and os.path.isfile(os.path.join(notes_dir, n)))
    print("info  notes/: %d note files" % len(note_files))
    check("notes/INDEX.md exists", os.path.isfile(INDEX_MD))
    if os.path.isfile(INDEX_MD):
        body = open(INDEX_MD, encoding="utf-8", errors="replace").read()
        missing = [n for n in note_files if n not in body]
        check("notes/INDEX.md names every note file", not missing, "missing %d: %s" % (len(missing), missing[:5]))

    rc, data, raw = run_protocol(ROOT)
    check("protocol-check -Json on this repo returns a JSON object", isinstance(data, dict), raw[:300])
    nf = note_failures(data)
    check("this repo's note arms pass (no heading/INDEX failure)",
          nf is not None and not nf, "still failing: %s" % (nf,))

    if not os.path.isfile(NOTES_INDEX):
        print("gate: %d check(s), %d failed" % (checks, failed))
        return 1

    # --- fixtures: the gate must accept a real heading and still reject no heading at all ---
    base = tempfile.mkdtemp(prefix="gate-protocol-notes-")
    try:
        setext = os.path.join(base, "setext")
        os.makedirs(os.path.join(setext, "notes"))
        with open(os.path.join(setext, "notes", "2026-01-01-fixture.txt"), "w", encoding="utf-8") as fh:
            fh.write("Fixture note\n============\n\nbody\n")
        with open(os.path.join(setext, "notes", "INDEX.md"), "w", encoding="utf-8") as fh:
            fh.write("# Index\n\n- 2026-01-01-fixture.txt\n")
        rc, data, raw = run_protocol(setext)
        nf = note_failures(data)
        check("a setext heading counts as a heading (fixture passes)",
              isinstance(data, dict) and not nf, "failures=%s out=%s" % (nf, raw[:200]))

        bad = os.path.join(base, "noheading")
        os.makedirs(os.path.join(bad, "notes"))
        with open(os.path.join(bad, "notes", "2026-01-01-bad.txt"), "w", encoding="utf-8") as fh:
            fh.write("just prose with no heading at all\nsecond line\nthird line\n")
        with open(os.path.join(bad, "notes", "INDEX.md"), "w", encoding="utf-8") as fh:
            fh.write("# Index\n\n- 2026-01-01-bad.txt\n")
        rc, data, raw = run_protocol(bad)
        nf = note_failures(data) or []
        check("a note with no heading still fails, naming the file",
              rc != 0 and any("note without a heading" in f and "2026-01-01-bad.txt" in f for f in nf),
              "rc=%s failures=%s" % (rc, nf))

        noindex = os.path.join(base, "noindex")
        os.makedirs(os.path.join(noindex, "notes"))
        with open(os.path.join(noindex, "notes", "2026-01-01-fixture.txt"), "w", encoding="utf-8") as fh:
            fh.write("Fixture note\n============\n\nbody\n")
        rc, data, raw = run_protocol(noindex)
        nf = note_failures(data) or []
        check("a missing INDEX.md still fails as 'notes/INDEX.md is missing'",
              rc != 0 and any("notes/INDEX.md is missing" in f for f in nf),
              "rc=%s failures=%s" % (rc, nf))

        # --- the tool itself: -Repo <dir> writes INDEX.md listing every note ---
        gen = os.path.join(base, "generated")
        os.makedirs(os.path.join(gen, "notes"))
        for name, head in (("2026-01-01-a.txt", "A\n=\n"), ("2026-01-02-b.md", "# B\n")):
            with open(os.path.join(gen, "notes", name), "w", encoding="utf-8") as fh:
                fh.write(head + "\nbody\n")
        p = subprocess.run(["powershell", "-NoProfile", "-File", NOTES_INDEX, "-Repo", gen],
                           capture_output=True, text=True, timeout=120)
        idx = os.path.join(gen, "notes", "INDEX.md")
        ok = p.returncode == 0 and os.path.isfile(idx)
        body = open(idx, encoding="utf-8", errors="replace").read() if ok else ""
        check("notes-index.ps1 writes notes/INDEX.md listing both fixture notes",
              ok and "2026-01-01-a.txt" in body and "2026-01-02-b.md" in body,
              "rc=%s out=%s" % (p.returncode, ((p.stdout or "") + (p.stderr or ""))[:300]))
    finally:
        shutil.rmtree(base, ignore_errors=True)

    p = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check-docs.py"), "--root", ROOT],
                       capture_output=True, text=True, timeout=180)
    check("check-docs.py --root . exits 0", p.returncode == 0, (p.stdout or p.stderr or "")[:300])

    print("gate: %d check(s), %d failed" % (checks, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
