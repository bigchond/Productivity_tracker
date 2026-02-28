# Verify

Run all verification checks. Stop immediately on first failure.

## Steps
1. Run `pytest -q`
2. Run `ruff check .`
3. Run `repoops scan tests`

## Output
- If all pass: "✓ All checks pass"
- If any fail: List failures in max 5 lines, then stop

## Rules
- Do not fix anything
- Do not read files
- Output only pass/fail summary
- **Scope Lock**: No file access allowed
- **Budget Guard**: Single run only (no retries)
