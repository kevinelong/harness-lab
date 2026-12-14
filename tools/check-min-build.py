#!/usr/bin/env python3
"""Refuse a model pack whose published minimum engine build is newer than the installed one.

The GGUF metadata cannot carry this requirement. Measured 2026-12-04: Ternary Bonsai
`Q2_0` loads on llama.cpp b10883 WITHOUT A WARNING and produces garbage; only the
publisher's page says "b11556 or newer". So the signal has to come from beside the
weights, and this checker reads two places before any tensor is opened:

  1. `<pack>.min-build.json` - the sidecar a download writes next to the weights:

         {"pack": "Ternary-Bonsai-2.5-27B-Q2_0.gguf",
          "min_build": "b11556",
          "source": "https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF"}

     `pack` is optional, but when present it must name this file: a sidecar left by
     another pack is a refusal, not a requirement to apply to this one. A sidecar that
     cannot be read or does not state `min_build` is also a refusal, because a pack we
     cannot clear is not a pack we load.

  2. DECLARED below - the repository's record of published requirements, matched on the
     pack's file name. It is a fallback for packs whose sidecar was never written and a
     second opinion that a stale sidecar cannot weaken: every matching requirement is
     applied, so the strictest one decides.

A pack with no requirement from either source is accepted (`requires=none`). The check
never reads the weights, never runs an engine, and never guesses a build from a commit
hash: `--build` must name one unambiguous number such as `b12994`, `12994` or
`build 12994`.

Usage:
  python tools/check-min-build.py --build b10883 D:/models/bonsai
  python tools/check-min-build.py --build b12994 D:/models/bonsai/Ternary-Bonsai-2.5-27B-Q2_0.gguf
  python tools/check-min-build.py --selftest

A positional argument may be a pack file ending in `.gguf` or a directory (its top-level
*.gguf files). Anything else is a usage error, because the sidecar sits beside the weights
under a name that ends `.min-build.json`: passing it by mistake must not read as
`PASS requires=none`.
Exit 0 when every pack is accepted, 1 when any pack is refused, 2 on a usage error.
"""
import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
import tempfile

SIDECAR_SUFFIX = '.min-build.json'

# Published minimum engine builds, recorded with the source that states them. Matched
# case-insensitively against the pack's file name. Add an entry only with a source and
# the date it was read; a requirement without provenance cannot be re-checked.
DECLARED = [
    {
        'pattern': 'ternary-bonsai-*-q2_0*.gguf',
        'min_build': 'b11556',
        'source': ('huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF publisher README, '
                   'read 2026-12-04; recorded local-llm-lab/BONSAI-2026-12-04.md'),
    },
]

BUILD_FULL = re.compile(r'^[bB]?(\d+)$')
BUILD_IN_TEXT = re.compile(r'\bbuild\s+(\d+)(?!\d)|\bb(\d{4,})(?!\d)', re.IGNORECASE)


class Usage(Exception):
    pass


def parse_build(text):
    """Return the numeric build from one unambiguous spelling, or raise Usage."""
    raw = text.strip()
    m = BUILD_FULL.match(raw)
    if m:
        return int(m.group(1))
    hits = set()
    for a, b in BUILD_IN_TEXT.findall(raw):
        hits.add(int(a or b))
    if len(hits) == 1:
        return hits.pop()
    if not hits:
        raise Usage('--build %r names no build number (try b12994 or "build 12994")' % text)
    raise Usage('--build %r names more than one build number (%s)'
                % (text, ', '.join(str(n) for n in sorted(hits))))


def sidecar_requirement(pack):
    """Return (min_build, source) from the pack's sidecar, or None when absent.

    Raises ValueError with a refusal reason when the sidecar is present but cannot be
    trusted. The caller turns that into a REFUSED line.
    """
    path = pack + SIDECAR_SUFFIX
    if not os.path.isfile(path):
        return None
    try:
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        raise ValueError('sidecar %s is not readable JSON (%s)' % (os.path.basename(path), exc))
    if not isinstance(data, dict):
        raise ValueError('sidecar %s is not a JSON object' % os.path.basename(path))
    named = data.get('pack')
    if named is not None:
        if not isinstance(named, str):
            raise ValueError('sidecar %s has a non-string "pack"' % os.path.basename(path))
        if os.path.basename(named.replace('\\', '/')) != os.path.basename(pack):
            raise ValueError('sidecar %s names pack %r, not this file'
                             % (os.path.basename(path), named))
    raw = data.get('min_build')
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError('sidecar %s does not state "min_build"' % os.path.basename(path))
    try:
        build = parse_build(raw)
    except Usage as exc:
        raise ValueError('sidecar %s: %s' % (os.path.basename(path), exc))
    source = data.get('source')
    if not isinstance(source, str) or not source.strip():
        source = os.path.basename(path)
    return build, source.strip()


def requirements_for(pack):
    """Return ([ (min_build, source) ], refusal_reason_or_None)."""
    found = []
    try:
        from_sidecar = sidecar_requirement(pack)
    except ValueError as exc:
        return [], str(exc)
    if from_sidecar:
        found.append(from_sidecar)
    name = os.path.basename(pack).lower()
    for entry in DECLARED:
        if fnmatch.fnmatchcase(name, entry['pattern']):
            try:
                build = parse_build(entry['min_build'])
            except Usage as exc:
                return [], 'declared entry for %r is invalid: %s' % (entry['pattern'], exc)
            found.append((build, 'declared: ' + entry['source']))
    return found, None


def check(pack, installed):
    """Return a result line and whether the pack was refused."""
    name = os.path.basename(pack)
    found, refusal = requirements_for(pack)
    if refusal:
        return ('REFUSED %s: %s; refusing rather than loading it and answering from it'
                % (name, refusal), True)
    if not found:
        return 'PASS %s requires=none installed=b%d' % (name, installed), False
    needed, source = max(found, key=lambda pair: pair[0])
    if installed < needed:
        return ('REFUSED %s: requires llama.cpp b%d or newer (%s), installed b%d; '
                'refusing rather than loading it and answering from it'
                % (name, needed, source, installed), True)
    return 'PASS %s requires=b%d installed=b%d source=%s' % (name, needed, installed, source), False


def collect(paths):
    """Expand files and directories to a sorted list of pack paths."""
    packs = []
    for raw in paths:
        path = os.path.abspath(raw)
        if os.path.isdir(path):
            names = sorted(n for n in os.listdir(path) if n.lower().endswith('.gguf'))
            if not names:
                raise Usage('directory %s holds no .gguf pack' % raw)
            packs.extend(os.path.join(path, n) for n in names)
        elif os.path.isfile(path):
            if not path.lower().endswith('.gguf'):
                raise Usage('pack %s is not a .gguf file (a directory scans its top-level '
                            '*.gguf packs)' % raw)
            packs.append(path)
        else:
            raise Usage('pack %s does not exist' % raw)
    seen, unique = set(), []
    for pack in packs:
        key = os.path.normcase(pack)
        if key not in seen:
            seen.add(key)
            unique.append(pack)
    return unique


def run(paths, installed):
    packs = collect(paths)
    refused = 0
    for pack in packs:
        line, bad = check(pack, installed)
        print(line)
        refused += 1 if bad else 0
    print('SUMMARY packs=%d passed=%d refused=%d installed=b%d'
          % (len(packs), len(packs) - refused, refused, installed))
    return 1 if refused else 0


def selftest():
    """Prove both directions with fixtures, then prove the real pack's declared entry.

    Cases: one run with a refused pack and an accepted pack (the acceptance case); the
    equality boundary (min == installed is accepted); the declared Ternary Bonsai Q2_0
    entry below and above b11556; a sidecar naming another pack; a malformed sidecar; a
    sidecar path passed as the pack (a usage error, measured 2026-12-14).
    """
    script = os.path.abspath(__file__)

    def make(dirpath, name, sidecar=None):
        os.makedirs(dirpath, exist_ok=True)
        open(os.path.join(dirpath, name), 'wb').close()
        if sidecar is not None:
            body = sidecar if isinstance(sidecar, str) else json.dumps(sidecar)
            with open(os.path.join(dirpath, name + SIDECAR_SUFFIX), 'w', encoding='utf-8') as fh:
                fh.write(body)

    def run_case(args):
        return subprocess.run(
            [sys.executable, script] + args,
            capture_output=True, text=True, timeout=60)

    def fail(why, proc=None):
        print('check-min-build: SELFTEST FAILED - ' + why)
        if proc is not None:
            print((proc.stdout or '').strip())
            if proc.stderr:
                print(proc.stderr.strip())
        return False

    with tempfile.TemporaryDirectory(prefix='check-min-build-') as tmp:
        both = os.path.join(tmp, 'both')
        make(both, 'old-engine.gguf',
             {'pack': 'old-engine.gguf', 'min_build': 'b11556', 'source': 'selftest'})
        make(both, 'new-engine.gguf',
             {'pack': 'new-engine.gguf', 'min_build': 'b20000', 'source': 'selftest'})

        proc = run_case(['--build', 'b12000', both])
        out = proc.stdout or ''
        if proc.returncode != 1:
            return fail('one refused pack and one accepted pack did not exit 1 (exit %s)'
                        % proc.returncode, proc)
        for need in ('REFUSED new-engine.gguf', 'PASS old-engine.gguf', 'refusing'):
            if need not in out:
                return fail('expected %r in the refusal run' % need, proc)
        print('check-min-build: selftest case, installed b12000:')
        print(out.strip())

        boundary = os.path.join(tmp, 'boundary')
        make(boundary, 'old-engine.gguf',
             {'pack': 'old-engine.gguf', 'min_build': 'b11556', 'source': 'selftest'})
        proc = run_case(['--build', 'b11556', boundary])
        if proc.returncode != 0 or 'PASS old-engine.gguf' not in (proc.stdout or ''):
            return fail('min_build equal to the installed build was not accepted', proc)

        declared = os.path.join(tmp, 'declared')
        make(declared, 'Ternary-Bonsai-2.5-27B-Q2_0.gguf')
        proc = run_case(['--build', 'b10883', declared])
        out = proc.stdout or ''
        if proc.returncode != 1 or 'REFUSED Ternary-Bonsai-2.5-27B-Q2_0.gguf' not in out:
            return fail('the declared Ternary Bonsai Q2_0 entry did not refuse on b10883', proc)
        if 'b11556' not in out:
            return fail('the declared refusal did not state the published minimum b11556', proc)
        proc = run_case(['--build', 'b12994', declared])
        if proc.returncode != 0 or 'PASS Ternary-Bonsai-2.5-27B-Q2_0.gguf' not in (proc.stdout or ''):
            return fail('the declared Ternary Bonsai Q2_0 entry did not accept on b12994', proc)

        mismatched = os.path.join(tmp, 'mismatched')
        make(mismatched, 'this-pack.gguf',
             {'pack': 'other-pack.gguf', 'min_build': 'b1', 'source': 'selftest'})
        proc = run_case(['--build', 'b12994', mismatched])
        if proc.returncode != 1 or 'names pack' not in (proc.stdout or ''):
            return fail('a sidecar naming another pack was not refused', proc)

        malformed = os.path.join(tmp, 'malformed')
        make(malformed, 'broken.gguf', '{not json')
        proc = run_case(['--build', 'b12994', malformed])
        if proc.returncode != 1 or 'not readable JSON' not in (proc.stdout or ''):
            return fail('a malformed sidecar was not refused', proc)

        # Measured 2026-12-14: the sidecar sits beside the weights, so it is the file most
        # easily passed by mistake, and it used to read as `PASS requires=none`.
        nonpack = os.path.join(tmp, 'nonpack')
        make(nonpack, 'Ternary-Bonsai-2.5-27B-Q2_0.gguf',
             {'pack': 'Ternary-Bonsai-2.5-27B-Q2_0.gguf', 'min_build': 'b20000', 'source': 'selftest'})
        proc = run_case(['--build', 'b12994',
                         os.path.join(nonpack, 'Ternary-Bonsai-2.5-27B-Q2_0.gguf' + SIDECAR_SUFFIX)])
        if proc.returncode != 2 or 'not a .gguf file' not in (proc.stderr or ''):
            return fail('a sidecar path passed as a pack was not a usage error', proc)
        if 'PASS' in (proc.stdout or ''):
            return fail('a sidecar path passed as a pack was accepted', proc)

    print('check-min-build: selftest ok (one pack refused by name and one accepted on '
          'b12000; b11556 boundary accepted; declared Ternary Bonsai Q2_0 refused on '
          'b10883 and accepted on b12994; misplaced and malformed sidecars refused; '
          'a sidecar path passed as a pack is a usage error)')
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('packs', nargs='*', help='pack files or directories of *.gguf')
    ap.add_argument('--build', help='installed llama.cpp build, e.g. b12994')
    ap.add_argument('--selftest', action='store_true', help='run the fixture selftest and exit')
    a = ap.parse_args()

    if a.selftest:
        sys.exit(0 if selftest() else 1)
    try:
        if not a.build:
            raise Usage('--build is required (the installed engine build, e.g. b12994)')
        installed = parse_build(a.build)
        if not a.packs:
            raise Usage('name at least one pack file or directory')
        code = run(a.packs, installed)
    except Usage as exc:
        print('check-min-build: %s' % exc, file=sys.stderr)
        sys.exit(2)
    sys.exit(code)


if __name__ == '__main__':
    main()
