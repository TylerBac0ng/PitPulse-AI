#!/usr/bin/env python3
"""Run existing PitPulse checks; record observed results, never inferred passes.

Run from the repo after dependency installation: python docs/qa/run_checks.py
No additional Python packages are required by this reporting script.
"""
from datetime import datetime, timezone
from pathlib import Path
import json
import os
import platform
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
QA = Path(__file__).resolve().parent
OUT = QA / 'evidence'


def execute(name, command, cwd, env=None):
    path = OUT / (name + '.log')
    print(f'Running {name}: {command}', flush=True)
    try:
        proc = subprocess.run(command, cwd=cwd, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, encoding='utf-8',
                              errors='replace', timeout=600, check=False)
        path.write_text(proc.stdout, encoding='utf-8')
        return proc.returncode, 'Completed'
    except (OSError, subprocess.TimeoutExpired) as exc:
        output = getattr(exc, 'stdout', '') or ''
        if isinstance(output, bytes):
            output = output.decode('utf-8', 'replace')
        path.write_text(f'{output}\n{type(exc).__name__}: {exc}\n', encoding='utf-8')
        return None, f'Blocked: {type(exc).__name__}'


def version(command):
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                                timeout=15, check=False)
        return result.stdout.strip() if result.returncode == 0 else 'Unavailable'
    except (OSError, subprocess.TimeoutExpired):
        return 'Unavailable'


def pytest_totals(path):
    try:
        root = ET.parse(path).getroot()
        suites = [root] if root.tag == 'testsuite' else list(root.findall('testsuite'))
        total = sum(int(s.get('tests', '0')) for s in suites)
        failed = sum(int(s.get('failures', '0')) for s in suites)
        errors = sum(int(s.get('errors', '0')) for s in suites)
        skipped = sum(int(s.get('skipped', '0')) for s in suites)
        return f'{total - failed - errors - skipped} passed / {failed} failed / {errors} errors / {skipped} skipped / {total} total'
    except (OSError, ET.ParseError, ValueError):
        return 'No valid JUnit report generated; inspect log.'


def vitest_totals(path):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        required = ('numPassedTests', 'numFailedTests', 'numPendingTests', 'numTotalTests')
        if not all(k in data for k in required):
            raise ValueError('Incomplete JSON results')
        return (f"{data['numPassedTests']} passed / {data['numFailedTests']} failed / "
                f"{data['numPendingTests']} pending / {data['numTotalTests']} total")
    except (OSError, ValueError, TypeError):
        return 'No valid Vitest JSON report generated; inspect log.'


def status(code):
    if code is None:
        return 'Blocked / not completed'
    return 'Command succeeded' if code == 0 else f'Command failed (exit {code})'


def main():
    if not (ROOT / 'backend' / 'app').is_dir() or not (ROOT / 'frontend' / 'package.json').is_file():
        sys.exit('Extract the documentation into the existing PitPulse-AI repo root first.')
    OUT.mkdir(parents=True, exist_ok=True)
    py = ROOT / 'backend' / '.venv' / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')
    py = str(py) if py.is_file() else sys.executable
    npm = shutil.which('npm.cmd' if os.name == 'nt' else 'npm') or 'npm'
    xml = OUT / 'backend-pytest.xml'
    js = OUT / 'frontend-vitest.json'
    for p in (xml, js):
        p.unlink(missing_ok=True)  # remove stale reports from an earlier run only
    commit = version(['git', 'rev-parse', 'HEAD'])
    dirty = version(['git', 'status', '--porcelain'])
    env = dict(os.environ, PITPULSE_OFFLINE='1', PITPULSE_CACHE_DIR=str(OUT / 'test-cache'))
    b, bn = execute('backend-pytest', [py, '-m', 'pytest', '-q', f'--junitxml={xml}'], ROOT / 'backend', env)
    f, fn = execute('frontend-vitest', [npm, 'test', '--', '--reporter=json', f'--outputFile={js}'], ROOT / 'frontend')
    d, dn = execute('frontend-build', [npm, 'run', 'build'], ROOT / 'frontend')
    report = f'''# Automated Test Run

Generated: {datetime.now(timezone.utc).isoformat()}  
Commit: `{commit}`  
Working tree at start: {'Changes present (including uncommitted docs); review before release' if dirty and dirty != 'Unavailable' else ('Unavailable' if dirty == 'Unavailable' else 'Clean')}  
OS: {platform.platform()}  
Python: {version([py, '--version'])}  
Node: {version(['node', '--version'])}  
npm: {version([npm, '--version'])}

| Check | Observed status | Details | Log |
|---|---|---|---|
| Backend pytest (offline / mocked) | {status(b)} | {pytest_totals(xml)} | [Log](evidence/backend-pytest.log) |
| Frontend Vitest | {status(f)} | {vitest_totals(js)} | [Log](evidence/frontend-vitest.log) |
| Frontend build | {status(d)} | {dn} | [Log](evidence/frontend-build.log) |

A zero exit code establishes only the outcome of that command. Review counts, skips and critical-function coverage before marking NFR-11 passed. No live historical-data check, actual service startup, browser, usability, timing, or manual acceptance test is certified by this script. See [manual test record](Manual_Test_Record.md) and [test specification](../Test_Case_Specification.md).
'''
    (QA / 'Automated_Test_Run.md').write_text(report, encoding='utf-8')
    print(f'Report: {QA / "Automated_Test_Run.md"}')
    return 0 if b == f == d == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
