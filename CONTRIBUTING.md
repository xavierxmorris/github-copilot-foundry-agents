# Contributing

Contributions should preserve the repository's single-agent, docs-first learning path.

## Before changing code

1. Read `AGENTS.md` and `.github/copilot-instructions.md`.
2. Check `docs/sources.md` for version-sensitive guidance.
3. Keep the change focused on one measurable outcome.
4. Add or update evaluation cases when agent behavior changes.

## Development

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
```

Run:

```powershell
.\.venv\Scripts\ruff check .
.\.venv\Scripts\python -m pytest
.\.venv\Scripts\python -m compileall -q src tests scripts
.\.venv\Scripts\python scripts\validate_repo.py
```

## Pull requests

- Explain the user-visible behavior, not only the files changed.
- Keep Azure deployment and infrastructure changes explicit.
- Document role, identity, data-access, network, cost, and rollback implications.
- Never commit credentials, customer identifiers, real project endpoints, or production evaluation data.
- Use current **Microsoft Foundry** terminology and link first-party sources.

## Adding capabilities

Prefer this order:

1. Improve instructions.
2. Add or refine a typed tool.
3. Improve retrieval and data quality.
4. Add evaluation coverage.
5. Change the model or deployment.
6. Add another agent only when evaluation evidence proves it is necessary.
