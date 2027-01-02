#!/usr/bin/env python3
"""Check vendored skills against the published Agent Skills spec (agentskills.io, read 2026-11-06).

Read-only: it never edits a vendored tree. Findings are for a task or an upstream report.

Rules checked:
  * name <= 64 chars, lowercase/digits/hyphens, no leading/trailing/double hyphen
  * name == parent directory name
  * description 1..1024 chars
  * description carries its trigger phrase ("Use when ...") within the first 240 chars
  * compatibility <= 500 chars (when present)
  * SKILL.md body "under 500 lines" (the spec's recommendation, reported as a warning)
  * no two scanned SKILL.md files share a frontmatter name (one error naming every file that holds it)

Roots:
  * default: ~/.omp/vendor and ~/.omp/skills
  * --root PATH (repeatable): that root
  * --registered: only skills.customDirectories from the omp config (default ~/.omp/agent/config.yml,
    overridden by --config PATH), so the scan covers what omp actually registers rather than everything
    vendored. A missing configured root is an error naming the directory, and a config without
    skills.customDirectories is an error naming the key.
"""
import os, re, sys, json, argparse, pathlib

NAME_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
ROOTS = [pathlib.Path(os.path.expanduser('~/.omp/vendor')), pathlib.Path(os.path.expanduser('~/.omp/skills'))]
DEFAULT_CONFIG = pathlib.Path(os.path.expanduser('~/.omp/agent/config.yml'))

BLOCK_SCALARS = ('|', '|-', '|+', '>', '>-', '>+')
TRIGGER_RE = re.compile(r'\buse\s+when\b', re.I)
TRIGGER_WINDOW = 240

def front_matter(text):
    """Parse the YAML frontmatter well enough for the fields we measure.

    Block scalars matter: `description: |-` followed by indented lines is the shape
    most long descriptions take, and a naive per-line split reads it as `|-` (2 chars),
    silently passing the 1024-char limit. Continuation lines are folded per YAML rules
    (newline for `|`, space for `>`), so the length is the length of the value.
    """
    if not text.startswith('---'):
        return {}
    end = text.find('\n---', 3)
    if end < 0:
        return {}
    lines = text[3:end].splitlines()
    out = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        if ':' not in line:
            continue
        k, v = line.split(':', 1)
        key, val = k.strip(), v.strip()
        if val in BLOCK_SCALARS:
            block, indent = [], None
            while i < len(lines):
                nxt = lines[i]
                if nxt.strip():
                    pad = len(nxt) - len(nxt.lstrip())
                    if pad == 0:
                        break
                    if indent is None:
                        indent = pad
                    if pad < indent:
                        break
                    block.append(nxt[indent:])
                else:
                    block.append('')
                i += 1
            while block and block[-1] == '':
                block.pop()
            sep = '\n' if val.startswith('|') else ' '
            out[key] = sep.join(block)
        else:
            out[key] = val.strip('"').strip("'")
    return out

def read_custom_directories(path):
    """Read skills.customDirectories from the small YAML subset omp's config.yml uses.

    Returns None when the key is absent, otherwise the list of configured directories.
    """
    in_skills = False
    in_list = False
    dirs = None
    for raw in path.read_text(encoding='utf-8', errors='replace').splitlines():
        if not raw.strip() or raw.lstrip().startswith('#'):
            continue
        indent = len(raw) - len(raw.lstrip(' '))
        s = raw.strip()
        if indent == 0:
            in_skills = (s == 'skills:')
            in_list = False
            continue
        if not in_skills:
            continue
        if in_list:
            if s.startswith('- '):
                dirs.append(s[2:].strip().strip('"').strip("'"))
                continue
            in_list = False
        if s.startswith('customDirectories:'):
            rest = s[len('customDirectories:'):].strip()
            if rest.startswith('['):
                inner = rest.strip('[]').strip()
                dirs = [x.strip().strip('"').strip("'") for x in inner.split(',') if x.strip()]
                in_list = False
            else:
                dirs = []
                in_list = True
    return dirs

def display_base(roots):
    """The common ancestor of the scanned roots, so two roots' files never share a display path.

    With the default roots (~/.omp/vendor, ~/.omp/skills) this is ~/.omp, so an error names
    `vendor/agent-skills/skills/...`; with one --root it is that root. When the roots share no
    ancestor (different drives) display_path falls back to the absolute path.
    """
    if not roots:
        return None
    try:
        return pathlib.Path(os.path.commonpath([str(r) for r in roots]))
    except ValueError:
        return None

def display_path(skill, base):
    if base is not None:
        try:
            return str(skill.relative_to(base))
        except ValueError:
            pass
    return str(skill)

def main(argv=None):
    ap = argparse.ArgumentParser(description='Check vendored skills against the Agent Skills spec.')
    ap.add_argument('--root', action='append', default=None,
                    help='root to scan; repeatable. Defaults to ~/.omp/vendor and ~/.omp/skills')
    ap.add_argument('--registered', action='store_true',
                    help='scan only skills.customDirectories from the omp config (see --config)')
    ap.add_argument('--config', default=None,
                    help='omp config path for --registered (default ~/.omp/agent/config.yml)')
    ap.add_argument('--json', action='store_true',
                    help='machine-readable output for a caller that must branch on the result')
    args = ap.parse_args(argv)
    errors, warnings, seen = [], [], 0
    roots = []
    if args.registered:
        if args.root:
            errors.append('--root and --registered cannot be combined')
        else:
            cfg = pathlib.Path(os.path.expanduser(args.config)) if args.config else DEFAULT_CONFIG
            if not cfg.is_file():
                errors.append(f'{cfg}: config file not found')
            else:
                dirs = read_custom_directories(cfg)
                if dirs is None:
                    errors.append(f'{cfg}: no skills.customDirectories key - nothing was scanned')
                elif not dirs:
                    errors.append(f'{cfg}: skills.customDirectories is empty - nothing was scanned')
                else:
                    roots = [pathlib.Path(os.path.expanduser(d)) for d in dirs]
    elif args.config:
        errors.append('--config is only meaningful with --registered')
    elif args.root:
        roots = [pathlib.Path(p) for p in args.root]
    else:
        roots = ROOTS
    base = display_base(roots)
    name_files = {}
    scanned = set()
    # A root that is not there is a FAILURE, not a skip. Learned 2026-11-08: with both roots absent the checker
    # printed "checked 0 ... errors=0" and exited 0, so a vendored tree that had been moved read as clean.
    for root in roots:
        if not root.is_dir():
            errors.append(f'{root}: no such directory - nothing was checked there')
            continue
        for skill in sorted(root.rglob('SKILL.md')):
            key = os.path.normcase(os.path.abspath(str(skill)))
            if key in scanned:
                continue
            scanned.add(key)
            seen += 1
            text = skill.read_text(encoding='utf-8', errors='replace')
            fm = front_matter(text)
            name = fm.get('name', '')
            desc = fm.get('description', '')
            parent = skill.parent.name
            rel = display_path(skill, base)
            if not name:
                errors.append(f'{rel}: no name')
            else:
                name_files.setdefault(name, []).append(rel)
                if len(name) > 64: errors.append(f'{rel}: name {len(name)} > 64')
                if not NAME_RE.match(name): errors.append(f'{rel}: name {name!r} is not lowercase/digit/hyphen')
                if name != parent: errors.append(f'{rel}: name {name!r} != directory {parent!r}')
            if not desc:
                errors.append(f'{rel}: no description')
            else:
                if len(desc) > 1024: errors.append(f'{rel}: description {len(desc)} > 1024')
                m = TRIGGER_RE.search(desc)
                if m is None:
                    errors.append(f'{rel}: no trigger phrase ("Use when ...") in the first {TRIGGER_WINDOW} characters of description')
                elif m.start() >= TRIGGER_WINDOW:
                    errors.append(f'{rel}: trigger phrase ("Use when") starts at character {m.start()}, past the {TRIGGER_WINDOW}-character prefix')
            comp = fm.get('compatibility', '')
            if comp and len(comp) > 500: errors.append(f'{rel}: compatibility {len(comp)} > 500')
            lines = len(text.splitlines())
            if lines > 500: warnings.append(f'{rel}: body {lines} lines (spec recommends under 500)')
    duplicates = []
    for name in sorted(name_files):
        files = sorted(set(name_files[name]))
        if len(files) > 1:
            duplicates.append({'name': name, 'files': files})
            errors.append(f'duplicate name {name}: ' + ', '.join(files))
    if seen == 0 and not errors:
        errors.append('no SKILL.md files found under any root - nothing was checked')
    if args.json:
        json.dump({'checked': seen, 'roots': [str(r) for r in roots],
                   'errors': errors, 'warnings': warnings, 'duplicates': duplicates},
                  sys.stdout, indent=2)
        sys.stdout.write('\n')
    else:
        print(f'checked {seen} SKILL.md files in {", ".join(str(r) for r in roots)}')
        print(f'errors={len(errors)} warnings={len(warnings)}')
        for e in errors + warnings:
            print('  ' + e)
    return 0 if not errors else 1

if __name__ == '__main__':
    sys.exit(main())
