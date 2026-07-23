# Agent instructions

This repository teaches developers to use GitHub Copilot to design, build, evaluate, and deploy Microsoft Foundry agents.

If the Microsoft `microsoft-foundry` skill is installed in your agent host, load it before version-sensitive Foundry work. It is optional and isn't bundled with this repository. Every contributor can use the repository-local `.github/skills/foundry-agent-lifecycle/SKILL.md` plus `docs/sources.md` as the portable source of workflow guidance.

## Working rules

- Treat `azure.yaml` as the source of truth for the hosted agent and model deployment.
- Prefer the Responses protocol unless the caller requires a custom payload contract.
- Keep tools deterministic and read-only by default. Require approval for side effects.
- Use Foundry IQ for reusable enterprise document knowledge, Fabric IQ for business semantics and analytics, and Work IQ for Microsoft 365 work context.
- Do not equate service-level managed identity access with end-user permission trimming.
- Never add credentials, subscription IDs, tenant IDs, project endpoints, or access tokens to tracked files.
- Do not deploy, provision, delete, or change Azure resources unless the user explicitly asks.
- Run `ruff check .`, `pytest`, and `python scripts/validate_repo.py` after code or configuration changes.
- Verify version-sensitive Foundry and Copilot guidance against the official sources in `docs/sources.md`.
