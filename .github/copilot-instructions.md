# Repository guidance for GitHub Copilot

## Purpose

This is a Python 3.13 learning repository and working reference for using GitHub Copilot to build and deploy Microsoft Foundry agents. The runnable example is a Microsoft Agent Framework hosted agent exposed through the Responses 2.0 protocol and deployed with Azure Developer CLI (`azd`).

## Layout

- `src/foundry-advisor/`: hosted-agent source, read-only function tools, and runtime dependencies.
- `tests/`: deterministic unit tests for tool logic; tests must not call Azure or a model.
- `azure.yaml`: unified azd and hosted-agent configuration.
- `eval.yaml` and `evals/`: local evaluation intent and seed cases.
- `docs/`: progressive workshop and current official-source register.
- `.github/agents/`, `.github/prompts/`, `.github/skills/`: reusable Copilot customizations.
- `scripts/validate_repo.py`: structural and configuration validation.

## Commands

From the repository root:

```text
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\ruff check .
.\.venv\Scripts\python -m pytest
.\.venv\Scripts\python scripts\validate_repo.py
```

On Linux or macOS, use `.venv/bin/` instead of `.venv\Scripts\`.

## Implementation conventions

- Use type hints and small, deterministic functions.
- Keep agent tool implementations in `src/foundry-advisor/foundry_tools.py`.
- Separate pure business logic from `@tool` wrappers so unit tests do not require a model.
- Raise explicit errors for invalid input; do not silently substitute success-shaped defaults.
- Use `DefaultAzureCredential` for local development and hosted managed identity. Never use API keys in source.
- Keep state-changing tools out of the sample. If one is added, it must use approval, least privilege, idempotency, and audit logging.
- Do not add a second agent until one agent with tools is demonstrably insufficient.

## Foundry conventions

- Current baseline: Python 3.13+, Azure Developer CLI 1.25.3+, `microsoft.foundry` azd extension.
- Treat standalone `agent.yaml` and `agent.manifest.yaml` as legacy; keep hosted-agent configuration in `azure.yaml`.
- Prefer direct code deployment (`codeConfiguration`) over Docker unless system packages or custom images are required.
- Prefer Responses for conversational agents. Use Invocations only for a documented custom request and response contract.
- Never assume model availability, regional capacity, quota, or price. Verify them in the target subscription.
- `azd up`, `azd provision`, `azd deploy`, remote invocation, and evaluations can create billable resources or usage. Do not run them without explicit user intent.

## Documentation conventions

- Use the current product name **Microsoft Foundry**. Mention former names only when explaining migration or renamed roles.
- Distinguish GitHub Copilot as the development agent from the Microsoft Foundry agent being built.
- State preview status and review dates for version-sensitive features.
- Prefer official GitHub and Microsoft Learn sources listed in `docs/sources.md`.
