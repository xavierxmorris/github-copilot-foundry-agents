---
agent: "agent"
description: "Prepare a Microsoft Foundry hosted-agent deployment without executing it"
---

Prepare this repository for deployment to:

- Environment: ${input:environment:dev, staging, or production}
- Existing project: ${input:project:New project or existing Foundry project details}
- Region constraints: ${input:region:Required region or data-residency constraints}

Inspect `azure.yaml`, `.github/workflows/deploy-foundry.yml`, tests, evaluation assets, and `docs/03-deploy.md`.

Return a deployment readiness report covering:

1. Required CLI and extension versions.
2. Model availability, quota, and capacity checks that must be run.
3. Required RBAC at each scope.
4. OIDC and GitHub environment configuration.
5. Commands for provision, local smoke test, deploy, remote smoke test, evaluation, and rollback.
6. Cost-causing and destructive operations.
7. Blocking issues.

Do not run `azd provision`, `azd up`, `azd deploy`, remote invocation, evaluation, or cleanup.
