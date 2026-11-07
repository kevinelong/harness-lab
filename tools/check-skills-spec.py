#!/usr/bin/env python3
"""Check vendored skills against the published Agent Skills spec (agentskills.io, read 2026-11-06).

Read-only: it never edits a vendored tree. Findings are for a task or an upstream report.

Rules checked:
  * name <= 64 chars, lowercase/digits/hyphens, no leading/trailing/double hyphen
  * name == parent directory name
  * description 1..1024 chars
  * compatibility <= 500 chars (when present)
  * SKILL.md body "under 500 lines" (the spec's recommendation, reported as a warning)
"""
import os, re, sys, pathlib

NAME_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
ROOTS = [pathlib.Path(os.path.expanduser('~/.omp/vendor')), pathlib.Path(os.path.expanduser('~/.omp/skills'))]

BLOCK_SCALARS = ('|', '|-', '|+', '>', '>-', '>+')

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

def main():
    errors, warnings, seen = [], [], 0
    for root in ROOTS:
        if not root.is_dir():
            continue
        for skill in sorted(root.rglob('SKILL.md')):
            seen += 1
            text = skill.read_text(encoding='utf-8', errors='replace')
            fm = front_matter(text)
            name = fm.get('name', '')
            desc = fm.get('description', '')
            parent = skill.parent.name
            rel = str(skill.relative_to(root))
            if not name:
                errors.append(f'{rel}: no name')
            else:
                if len(name) > 64: errors.append(f'{rel}: name {len(name)} > 64')
                if not NAME_RE.match(name): errors.append(f'{rel}: name {name!r} is not lowercase/digit/hyphen')
                if name != parent: errors.append(f'{rel}: name {name!r} != directory {parent!r}')
            if not desc: errors.append(f'{rel}: no description')
            elif len(desc) > 1024: errors.append(f'{rel}: description {len(desc)} > 1024')
            comp = fm.get('compatibility', '')
            if comp and len(comp) > 500: errors.append(f'{rel}: compatibility {len(comp)} > 500')
            lines = len(text.splitlines())
            if lines > 500: warnings.append(f'{rel}: body {lines} lines (spec recommends under 500)')
    print(f'checked {seen} SKILL.md files in {", ".join(str(r) for r in ROOTS)}')
    print(f'errors={len(errors)} warnings={len(warnings)}')
    for e in errors + warnings:
        print('  ' + e)
    return 0 if not errors else 1

if __name__ == '__main__':
    sys.exit(main())
