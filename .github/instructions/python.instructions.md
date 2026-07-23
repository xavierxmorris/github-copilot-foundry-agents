---
applyTo: "**/*.py"
---

- Target Python 3.13 and use modern type syntax.
- Keep model-independent logic in pure functions that can be tested without Azure credentials.
- Use explicit exceptions for missing environment variables and invalid tool inputs.
- Keep hosted-agent entry points thin; put reusable behavior in separate modules.
- Read-only tools may use `approval_mode="never_require"`. Any tool with side effects must require approval.
- Run Ruff, pytest, compileall, and `scripts/validate_repo.py` after changes.
