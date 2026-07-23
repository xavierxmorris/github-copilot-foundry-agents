# 00 - Prerequisites

Reviewed: **23 July 2026**

## Required tooling

| Tool | Baseline | Check |
|---|---:|---|
| Python | 3.13+ | `python --version` |
| Git | Current supported release | `git --version` |
| Azure CLI | Current release | `az version` |
| Azure Developer CLI | 1.27.1+ required by the released agent extension; 1.28.0 is the latest stable verified on 23 Jul 2026 | `azd version` |
| Foundry azd extensions | `microsoft.foundry` meta-package | `azd ext install microsoft.foundry` |
| GitHub CLI | Optional; 2.90+ for preview `gh skill` commands | `gh --version` |

The `microsoft.foundry` package installs the Foundry azd extension set. Current hosted-agent samples may still declare a required `azure.ai.agents` extension version in `azure.yaml`; the meta-package installs it.

## Accounts and access

You need:

- A GitHub account with access to the Copilot features you intend to use.
- An Azure subscription.
- An authenticated Azure Developer CLI session: `azd auth login`.
- An authenticated Azure CLI session for local `DefaultAzureCredential`: `az login`.

### Foundry roles

Foundry has separate Azure Resource Manager control-plane and Foundry data-plane permissions.

| Task | Typical minimum |
|---|---|
| Use an existing project and deploy a hosted agent | Foundry Project Manager at project scope |
| Create a new resource group and Foundry project | Owner at resource-group scope |
| Invoke an agent without managing it | Foundry Agent Consumer |
| CI provisioning and deployment | Contributor plus the required Foundry data-plane role; use `azd pipeline config` to bootstrap |

Role names were recently changed from Azure AI-prefixed names to Foundry names. Role IDs and core permissions remain the reliable reference.

## Capacity and cost

Before provisioning:

1. Confirm the target region supports the model and hosted-agent features.
2. Check subscription quota and available capacity.
3. Review the model deployment in `azure.yaml`.
4. Decide whether the environment is disposable or shared.
5. Set a budget and identify the owner of ongoing resources.

`azd provision`, `azd up`, `azd deploy`, remote invocation, evaluation, tracing retention, search, and always-on resources can create charges.

## Preview status

Microsoft Foundry hosted-agent and azd evaluation documentation currently marks some capabilities as preview. GitHub prompt files are public preview and limited to VS Code, Visual Studio, and JetBrains IDEs. Custom agents are public preview in some IDEs. Agent skills have broader support across Copilot cloud agent, code review, CLI, app, VS Code, and JetBrains.

Do not treat preview features as production commitments. Check [official sources](sources.md) immediately before a production design or rollout.

## Prepare the repository

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m pytest
.\.venv\Scripts\python scripts\validate_repo.py
```

Continue to [Use GitHub Copilot](01-use-copilot.md).
