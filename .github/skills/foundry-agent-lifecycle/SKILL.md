---
name: foundry-agent-lifecycle
description: Build, evaluate, secure, and deploy Microsoft Foundry agents with azd. Use for any task involving azure.yaml, hosted agents, Foundry tools, evaluation, or deployment.
license: MIT
---

# Microsoft Foundry agent lifecycle

Use this workflow for changes in this repository.

## 1. Resolve the task

Identify the user, use case, data, actions, risk, latency, scale, and quality target. Read `AGENTS.md`, `.github/copilot-instructions.md`, and the relevant guide in `docs/`.

## 2. Choose the smallest agent

- Use a prompt agent when instructions and managed tools are sufficient.
- Use a hosted agent when custom code, libraries, runtime control, or protocols are required.
- Use Responses for conversational agents.
- Use Invocations only for a documented custom request and response contract.
- Prefer one agent with tools before multi-agent orchestration.
- Use a current-documentation toolbox for public Microsoft guidance, Foundry IQ for reusable enterprise document knowledge, Fabric IQ for business semantics and analytics, and Work IQ for signed-in-user Microsoft 365 context.

## 3. Implement safely

- Keep hosted-agent configuration in unified `azure.yaml`.
- Prefer direct code deployment with `codeConfiguration`.
- Keep model-independent logic in pure functions.
- Use managed identity and least privilege.
- Allowlist tools. Require approval for side effects.
- For user-specific knowledge, verify source ACL support and caller identity propagation; a shared agent identity alone is not user trimming.
- Never commit credentials or fixed customer resource identifiers.

## 4. Validate locally

Run:

```text
ruff check .
python -m pytest
python -m compileall -q src tests scripts
python scripts/validate_repo.py
```

Do not require Azure credentials for unit tests.

## 5. Evaluate before deployment

Update `evals/seed.jsonl` and `eval.intent.yaml` for changed behavior. Prefer observable behavioral rubrics. Include security, tool-failure, citation, missing-knowledge, prompt-injection, and permission-denial cases.

## 6. Deploy only with explicit intent

Current baseline:

- Python 3.13+
- Azure Developer CLI 1.27.1+; repository validation used 1.28.0
- `azd ext install microsoft.foundry`

Before any deployment, confirm target subscription, environment, project, region, model deployment, capacity, quota, and RBAC. Explain that provisioning, deployment, invocation, and evaluation can create charges.

Use `azd provision`, local run and invoke, `azd deploy`, one remote smoke invocation, then evaluation. Never run `azd down` unless the user explicitly confirms deletion of the entire resource group.

## 7. Keep guidance current

Foundry and Copilot features change quickly. Check `docs/sources.md` and re-verify official Microsoft Learn and GitHub Docs before changing version-sensitive commands, schemas, roles, or availability claims.
