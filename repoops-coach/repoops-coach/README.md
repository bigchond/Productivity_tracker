# RepoOps Coach

A CLI tool for repository operations and coaching workflows, demonstrating cost-efficient Claude Code usage patterns.

## Setup

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e .
```

## Usage

```bash
# Health check
repoops ping

# Scan repository
repoops scan <path>
```

## Verification

```bash
# Run tests
pytest -q

# Check code quality
ruff check .
```

## Claude Code Workflow

### CLAUDE.md Working Agreement

This project follows a plan-first, evidence-driven workflow:

- **Plan first**: Start every task with a 5-bullet plan listing exact files and commands. Wait for "execute" confirmation.
- **Minimal diffs**: Smallest possible changes to satisfy acceptance criteria. No refactors unless requested.
- **Evidence required**: Every task ends with (a) files changed, (b) commands run, (c) pass/fail summary.
- **Stop on green**: Immediately stop once verification passes.

### Slash Commands

- **/verify**: Run full test suite and linting (pytest + ruff)
- **/fix**: Auto-fix linting issues and re-verify
- **/tdd**: Test-driven development workflow (test-first approach)

### Automated Hooks

`.claude/settings.json` configures PostToolUse hooks:

```json
{
  "hooks": {
    "postToolUse": [
      {
        "tools": ["Write", "Edit", "MultiEdit"],
        "filePattern": "*.py",
        "command": "pytest -q && ruff check ."
      }
    ]
  }
}
```

After editing Python files, Claude automatically runs verification.

### Cost-Control Principles

1. **Scope lock**: Define exact files and acceptance criteria upfront. No scope creep.
2. **Focused tests**: Run single test files during dev; full suite only on final verification.
3. **Budget guard**: Ask before reading additional files or directories.
4. **Stop conditions**: Exit immediately when tests pass. No "just in case" improvements.
5. **Fresh sessions**: Clear context after major milestones to avoid context bloat.
