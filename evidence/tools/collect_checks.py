"""Collect real setup/checker receipts without changing assignment deliverables.

Run from the repository: py evidence/tools/collect_checks.py
Each invocation keeps a separate directory. No skill-test result is inferred.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone, timedelta

ROOT = Path(__file__).resolve().parents[2]
NOW = datetime.now(timezone(timedelta(hours=7)))
RUN = ROOT / 'evidence' / 'checks' / NOW.strftime('%Y%m%dT%H%M%S%f%z')


def hashes():
    paths = []
    for folder in ('du-lieu', 'labkit', 'scripts', 'bo-thuc-hanh', 'capstone', 'ngay-04'):
        paths.extend(p for p in (ROOT / folder).rglob('*')
                     if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc')
    paths.append(ROOT / 'check_setup.py')
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths)}


def main():
    RUN.mkdir(parents=True, exist_ok=False)
    env = dict(os.environ, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')
    before = hashes()
    (RUN / 'hashes-before.json').write_text(json.dumps(before, indent=2), encoding='utf-8')
    commands = [
        ('git-status', ['git', 'status', '--short']),
        ('git-remote', ['git', 'remote', '-v']),
        ('git-branch', ['git', 'branch', '--show-current']),
        ('git-head', ['git', 'rev-parse', 'HEAD']),
        ('python-version', [sys.executable, '--version']),
        ('setup', [sys.executable, 'check_setup.py']),
        ('pipeline', [sys.executable, 'scripts/chay_pipeline.py']),
        ('labkit', [sys.executable, '-m', 'labkit']),
        ('rules', [sys.executable, '-m', 'labkit', '--chay-luat']),
        ('day5', [sys.executable, '-m', 'labkit', '--ngay-5']),
        ('git-diff-check', ['git', 'diff', '--check']),
        ('git-diff-stat', ['git', 'diff', '--stat']),
        ('testing-workspace', [sys.executable, 'scripts/tao_phong_thu.py']),
    ]
    receipts = []
    for name, command in commands:
        started = datetime.now(timezone.utc).isoformat()
        result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True,
                                text=True, encoding='utf-8', errors='replace')
        (RUN / f'{name}.stdout.txt').write_text(result.stdout, encoding='utf-8')
        (RUN / f'{name}.stderr.txt').write_text(result.stderr, encoding='utf-8')
        receipts.append({'id': name, 'command': command, 'started_utc': started,
                         'finished_utc': datetime.now(timezone.utc).isoformat(),
                         'exit_code': result.returncode})
        print(f'{name}: exit {result.returncode}')
    after = hashes()
    (RUN / 'hashes-after.json').write_text(json.dumps(after, indent=2), encoding='utf-8')
    changed = [p for p in sorted(before.keys() | after.keys()) if before.get(p) != after.get(p)]
    record = {'run_id': RUN.name, 'timestamp_utc7': NOW.isoformat(),
              'workspace': str(ROOT), 'tool': 'Python subprocess via Codex development session',
              'skill_test_session': False, 'commands': receipts,
              'changed_assignment_or_protected_files': changed,
              'setup_note': 'check_setup.py invokes official profile.py on 10-row CSV only. '
                            'This is setup evidence, not an instructions-only baseline.'}
    (RUN / 'receipts.json').write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding='utf-8')
    (ROOT / 'evidence' / 'latest-check-run.txt').write_text(RUN.relative_to(ROOT).as_posix() + '\n', encoding='utf-8')
    print(f'Evidence: {RUN.relative_to(ROOT)}')
    print(f'Changed protected/assignment files: {len(changed)}')


if __name__ == '__main__':
    main()
