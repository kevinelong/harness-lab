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

def front_matter(text):
    if not text.startswith('---'):
        return {}
    end = text.find('\n---', 3)
    if end < 0:
        return {}
    body = text[3:end]
    out = {}
    for line in body.splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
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
