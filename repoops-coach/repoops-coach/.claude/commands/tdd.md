# TDD

Test-driven development workflow for new features.

## Required Info
1. Acceptance criteria (explicit pass/fail conditions)
2. Allowed files list (e.g., `repoops_coach/feature.py, tests/test_feature.py`)

## Steps
1. Write failing test first (verify it fails by running it)
2. Implement minimal code to make test pass
3. Run focused test file only (e.g., `pytest tests/test_feature.py`)
4. Run `ruff check .`

## Stop Condition
Stop immediately when focused tests pass and ruff passes.

## Rules
- Test must fail before implementation
- No implementation without failing test
- Minimal diff only (smallest code to satisfy criteria)
- Focused tests only, not full suite
- Verify with evidence: files changed, commands run, pass/fail
- **Scope Lock**: Only edit allowed files; if more needed, ask first
- **Budget Guard**: Max 2 attempts; if not green, stop and request smallest missing input
