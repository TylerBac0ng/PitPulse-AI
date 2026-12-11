# Automated Test Run

Generated: 2026-12-11T06:58:27.910130+00:00  
Commit: `b7e0b4b926215fb27af804a07b79360b5a2c0d5d`  
Working tree at start: Changes present (including uncommitted docs); review before release  
OS: Linux-6.18.44-fc-v1523-x86_64-with-glibc2.39  
Python: Python 3.13.18  
Node: v22.23.5  
npm: 10.9.9

| Check | Observed status | Details | Log |
|---|---|---|---|
| Backend pytest (offline / mocked) | Command succeeded | 61 passed / 0 failed / 0 errors / 0 skipped / 61 total | [Log](evidence/backend-pytest.log) |
| Frontend Vitest | Command succeeded | 14 passed / 0 failed / 0 pending / 14 total | [Log](evidence/frontend-vitest.log) |
| Frontend build | Command succeeded | Completed | [Log](evidence/frontend-build.log) |

A zero exit code establishes only the outcome of that command. Review counts, skips and critical-function coverage before marking NFR-11 passed. No live historical-data check, actual service startup, browser, usability, timing, or manual acceptance test is certified by this script. See [manual test record](Manual_Test_Record.md) and [test specification](../Test_Case_Specification.md).
