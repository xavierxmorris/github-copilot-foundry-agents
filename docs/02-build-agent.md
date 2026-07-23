# 02 - Build the reference hosted agent

The reference application is a **Foundry Solution Advisor**. It recommends agent types, protocols, tools, evaluation approaches, and operational guardrails.

## Why this design

- One agent keeps the architecture understandable.
- The Responses protocol provides an OpenAI-compatible conversational contract.
- Function tools are local, typed, deterministic, and read-only.
- Pure functions are testable without an Azure subscription or model.
- Direct code deployment avoids Docker and Azure Container Registry when custom system packages are unnecessary.

## Source flow

`src/foundry-advisor/main.py`:

1. Loads local `.env` values when present.
2. Requires `FOUNDRY_PROJECT_ENDPOINT`.
3. Resolves `AZURE_AI_MODEL_DEPLOYMENT_NAME` or `FOUNDRY_MODEL_NAME`.
4. Authenticates with `DefaultAzureCredential`.
5. Creates a `FoundryChatClient`.
6. Creates an Agent Framework `Agent` with three tools.
7. Starts `ResponsesHostServer` on the hosted-agent contract.

`src/foundry-advisor/foundry_tools.py` provides:

- `lookup_foundry_use_case`
- `recommend_agent_pattern`
- `estimate_token_volume`

The decorated tools call pure functions that are covered by `tests/test_foundry_tools.py`.

## Run deterministic checks

```powershell
.\.venv\Scripts\ruff check .
.\.venv\Scripts\python -m pytest
.\.venv\Scripts\python -m compileall -q src tests scripts
.\.venv\Scripts\python scripts\validate_repo.py
```

## Add a new local tool

Use `/add-foundry-tool` or select `foundry-builder`.

The implementation pattern is:

```python
def lookup_data(identifier: str) -> dict[str, str]:
    if not identifier.strip():
        raise ValueError("identifier must not be empty")
    return {"identifier": identifier, "status": "example"}


@tool(
    name="lookup_data",
    description="Look up read-only data by identifier.",
    approval_mode="never_require",
)
def lookup_data_tool(identifier: str) -> dict[str, str]:
    return lookup_data(identifier)
```

Use `never_require` only for read-only, bounded, deterministic work. A state-changing tool should use approval and must include authorization, idempotency, validation, audit logging, and tests.

## Run against a Foundry project

Copy the environment template:

```powershell
Copy-Item src\foundry-advisor\.env.example src\foundry-advisor\.env
```

Set a real project endpoint and model deployment, then authenticate:

```powershell
az login
```

Prefer the azd-managed local loop:

```powershell
azd ai agent run
```

In another terminal:

```powershell
azd ai agent invoke --local "Compare prompt and hosted agents for a support use case."
```

`azd ai agent run` manages the service setup and hosted-agent protocol. Use direct `python main.py` only when you intentionally provide all required environment values and understand the difference from the azd local loop.

## When to use Invocations

Stay on Responses unless the caller needs a custom JSON body, webhook-style request, event payload, or non-conversational contract. Invocations is bytes-in and bytes-out; publish and validate the schema rather than guessing it.

Continue to [Deploy to Microsoft Foundry](03-deploy.md).
