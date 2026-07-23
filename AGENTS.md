# Agent instructions

This repository teaches developers to use GitHub Copilot to design, build, evaluate, and deploy Microsoft Foundry agents.

This project was built with the microsoft-foundry skill. Before working on or answering questions about Foundry agents, read the microsoft-foundry skill first.

## Working rules

- Treat `azure.yaml` as the source of truth for the hosted agent and model deployment.
- Prefer the Responses protocol unless the caller requires a custom payload contract.
- Keep tools deterministic and read-only by default. Require approval for side effects.
- Never add credentials, subscription IDs, tenant IDs, project endpoints, or access tokens to tracked files.
- Do not deploy, provision, delete, or change Azure resources unless the user explicitly asks.
- Run `ruff check .`, `pytest`, and `python scripts/validate_repo.py` after code or configuration changes.
- Verify version-sensitive Foundry and Copilot guidance against the official sources in `docs/sources.md`.
