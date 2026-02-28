# RepoOps Coach — Claude Code Working Agreement (Cost Efficient)

## Operating Rules
1. Start every task with a plan (max 5 bullets) and list the exact files + commands you intend to use. Do not edit or run commands until I say "execute".
2. Keep scope minimal: smallest diff possible to satisfy acceptance criteria. No refactors unless explicitly requested.
3. Do not read additional files/directories without asking first.
4. Always provide evidence: (a) files changed, (b) commands run, (c) pass/fail summary.
5. Stop immediately once the verification command passes.

## Dev Commands (use the smallest scope possible)
- Tests: `pytest -q`
- Lint: `ruff check .`
- Auto-fix lint: `ruff check . --fix`

## Defaults
- Prefer focused tests (single test file) over full suite when possible.
- If uncertain, ask one targeted question rather than guessing.
