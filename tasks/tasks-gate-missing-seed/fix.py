#!/usr/bin/env python3
"""Reference fix: remove the task that cannot plant anything."""
import os
import shutil
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
DIR = os.path.join(ROOT, 'tasks', 'seed-fixture-no-seed')
if os.path.isdir(DIR):
    shutil.rmtree(DIR)
    print('fix: removed tasks/seed-fixture-no-seed')
else:
    print('fix: the seeded task directory is already gone')
