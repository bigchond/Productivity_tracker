# Fix

Debug and fix a failing test or command with minimal diff.

## Required Info
1. Repro command (e.g., `pytest tests/test_foo.py::test_bar`)
2. Error snippet (paste exact failure output)
3. Allowed files list (e.g., `repoops_coach/scanner.py, tests/test_scan.py`)

## Steps
1. Read ONLY the file(s) directly involved in the error
2. Apply minimal diff to fix root cause
3. Add regression test if none exists
4. Run focused test command (not full suite)
5. Run `ruff check .`

## Stop Condition
Stop immediately when focused tests pass and ruff passes.

## Rules
- No refactors, no scope creep
- Focused tests only (e.g., `pytest tests/test_foo.py`)
- Verify with evidence: files changed, commands run, pass/fail
- **Scope Lock**: Only edit allowed files; if more needed, ask first
- **Budget Guard**: Max 2 attempts; if not fixed, stop and request smallest missing input
