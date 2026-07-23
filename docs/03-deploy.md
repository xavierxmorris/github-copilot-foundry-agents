# 03 - Deploy to Microsoft Foundry

Deployment is a controlled progression: resolve the target, validate capacity and permissions, provision if needed, test locally, deploy, smoke-test once, then evaluate.

## 1. Confirm the target

Before any Azure change, identify:

- Subscription
- azd environment
- Region and data-residency constraints
- New or existing Foundry project
- Model deployment and capacity
- Resource owner and cost center
- Required network isolation

Do not silently choose a project or subscription.

## 2. Check tooling

```powershell
azd version
azd ext install microsoft.foundry
azd auth login
az login
```

The released `azure.ai.agents` 1.0.0-beta.6 extension requires azd 1.27.1 or later. This repository was validated with azd 1.28.0.

## 3. Review `azure.yaml`

The unified file defines:

- `ai-project`: Foundry project and model deployment.
- `foundry-advisor`: hosted-agent source, Python 3.13 runtime, entry point, protocol, environment, and resources.
- `infra.provider: microsoft.foundry`: the extension-registered Foundry synthesis provider; it does not require checked-in Bicep files.

Standalone `agent.yaml` and `agent.manifest.yaml` are legacy for current azd hosted-agent projects. Do not add them.

The sample uses direct code deployment:

```yaml
codeConfiguration:
  runtime: python_3_13
  entryPoint: main.py
  dependencyResolution: remote_build
```

This uploads source and lets Foundry build it. Use container deployment only for a Dockerfile, custom system packages, or a prebuilt image.

## 4. Create or select an environment

```powershell
azd env new foundry-agents-dev
azd env set AZURE_AI_MODEL_DEPLOYMENT_NAME gpt-5.4-mini
```

For an existing environment:

```powershell
azd env list
azd env select foundry-agents-dev
```

Keep `.azure/` untracked.

Keep `AZURE_AI_MODEL_DEPLOYMENT_NAME` aligned with the deployment name in `services.ai-project.deployments`. If you select a different model or existing deployment, set that name instead.

## 5. Provision

This step creates or changes billable resources:

```powershell
azd provision
```

If you are targeting an existing Foundry project, initialize or configure the azd context with its project resource ID rather than provisioning a second project. Existing-project flows do not automatically create every role assignment, so validate RBAC.

## 6. Local smoke test

```powershell
azd ai agent run
```

Wait for the server readiness message. In another terminal:

```powershell
azd ai agent invoke --local "Recommend a Foundry pattern for enterprise knowledge."
```

Stop the local server before deployment.

## 7. Deploy

```powershell
azd deploy
```

Each successful deployment creates an immutable hosted-agent version. A code deployment packages the source, uploads it, builds the runtime, and activates the new version.

## 8. Remote smoke test

Remote invocation is billable. One successful representative request is sufficient:

```powershell
azd ai agent show --output json
azd ai agent invoke "Recommend a Foundry pattern for enterprise knowledge."
```

If the agent is not active or invocation fails, inspect status and logs before retrying. Do not create repeated billable calls while the deployment is still warming.

### Current diagnostic mismatch

On 23 July 2026, `azd` 1.28.0 with `azure.ai.agents` 1.0.0-beta.6 successfully detected this Python code project, installed its dependencies, started `python main.py`, and returned `200 {"status":"healthy"}` from `/readiness`.

The same extension's `azd ai agent doctor` command still reported that the deprecated per-service `agent.yaml` was missing. Do not add a legacy `agent.yaml` only to satisfy that diagnostic. Treat the generated `azure.yaml`, successful local run, and current source-code deployment documentation as authoritative while this preview diagnostic is inconsistent.

## 9. Evaluate

The checked-in `eval.intent.yaml` is portable local intent, deliberately named so `azd ai agent eval run` cannot mistake it for a registered recipe. On a new Foundry project, register the local dataset and evaluator references once:

```powershell
azd ai agent eval generate `
  --dataset .\evals\seed.jsonl `
  --gen-instruction "Help platform teams design and govern GitHub Copilot-built agents on Microsoft Foundry." `
  --evaluator builtin.task_adherence `
  --evaluator builtin.relevance `
  --eval-model $env:AZURE_AI_MODEL_DEPLOYMENT_NAME `
  --out-file eval.yaml `
  --no-prompt

azd ai agent eval run --config eval.yaml --no-prompt
```

The extension writes the recipe under `src/foundry-advisor/eval.yaml`. Review its registered dataset and evaluator versions, add the registered behavioral evaluator when required, and commit the stable recipe before enabling the workflow's evaluation option. Do not regenerate it on every deployment.

For broader generated coverage after deployment:

```powershell
azd ai agent eval generate `
  --gen-instruction "Help platform teams design and govern GitHub Copilot-built agents on Microsoft Foundry." `
  --no-wait `
  --no-prompt
```

Then run the generated suite when it is ready.

## Version and rollback

- Treat agent versions as immutable.
- Preserve the last known-good evaluation result.
- Compare the candidate against the same dataset and evaluators.
- Promote or route to the approved version rather than editing a deployed version in place.
- Endpoint-only metadata changes can use the dedicated endpoint update path when supported.

## Cleanup

`azd down` can permanently delete the entire resource group, including the Foundry project, model deployments, agents, telemetry, and unrelated resources in that group.

Never run it against a shared or production group. Require explicit confirmation and inspect the selected environment first.

Continue to [Tools and RAG](04-tools-rag.md).
