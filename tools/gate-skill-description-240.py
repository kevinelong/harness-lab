#!/usr/bin/env python3
"""Gate for the-skill-description-check-flags-a-trigger-past-240-chars.

Fails at base: check-skills-spec.py only enforces the 1024-character description cap, so a
description whose trigger clause starts after character 240 is reported clean. Once the
checker adds the 240-character trigger-prefix rule, this gate passes and still proves a
short, well-formed skill is accepted.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECKER = ROOT / 'tools' / 'check-skills-spec.py'


def write_skill(root: pathlib.Path, name: str, description: str) -> None:
    skill = root / name
    skill.mkdir(parents=True, exist_ok=True)
    (skill / 'SKILL.md').write_text(
        '---\n'
        f'name: {name}\n'
        f'description: {description}\n'
        '---\n\n# Body\n\nText.\n',
        encoding='utf-8',
    )


def run_checker(root: pathlib.Path):
    proc = subprocess.run(
        [sys.executable, str(CHECKER), '--root', str(root), '--json'],
        capture_output=True,
        text=True,
    )
    try:
        payload = json.loads(proc.stdout)
    except Exception as exc:
        raise SystemExit(f'gate-skill-description-240: checker output is not JSON: {exc}\n{proc.stdout}\n{proc.stderr}')
    return proc, payload


def main() -> int:
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='skill-240-'))
    try:
        # The trigger ("Use when ...") starts well past character 240, while the whole
        # description is under the spec's 1024 cap.
        prefix = 'A'.join([''] * 1)  # keep the literal obvious
        prefix = 'A' * 260
        bad_root = tmp / 'bad'
        write_skill(bad_root, 'late-trigger', prefix + ' Use when the user asks to route a skill.')
        bad_proc, bad_payload = run_checker(bad_root)
        bad_errors = '\n'.join(bad_payload.get('errors', []))
        if bad_proc.returncode == 0:
            print('gate-skill-description-240: FAIL - a trigger clause past 240 characters was accepted')
            return 1
        if '240' not in bad_errors or ('trigger' not in bad_errors.lower() and 'use when' not in bad_errors.lower()):
            print('gate-skill-description-240: FAIL - the error does not name the 240-character trigger prefix')
            print(bad_errors)
            return 1

        ok_root = tmp / 'ok'
        write_skill(ok_root, 'early-trigger', 'Use when the user asks to route a skill. ' + 'B' * 80)
        ok_proc, ok_payload = run_checker(ok_root)
        if ok_proc.returncode != 0 or ok_payload.get('errors'):
            print('gate-skill-description-240: FAIL - a short valid skill was rejected')
            print(ok_proc.stdout)
            print(ok_proc.stderr)
            return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print('gate-skill-description-240: OK - a trigger past 240 chars is rejected; a short skill passes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
