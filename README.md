# GitHub Copilot to Microsoft Foundry Agents

A docs-first, runnable repository for using GitHub Copilot to design, build, evaluate, secure, and deploy AI agents to Microsoft Foundry.

The repository dogfoods GitHub Copilot custom instructions, custom agents, prompt files, agent skills, and cloud-agent setup steps. Its single golden-path application is an **Engineering Enablement Advisor**: a Python 3.13 Microsoft Agent Framework hosted agent that helps platform teams design and govern agents, can use current Microsoft Learn content through a Foundry Toolbox, and can be extended with a Foundry IQ knowledge base for shared internal standards and runbooks.

> **Currency:** Guidance and sources were reviewed on **23 July 2026**. Hosted-agent, evaluation, optimization, prompt-file, and some custom-agent surfaces may be preview features. Confirm preview status and regional availability before production use.

> **Responsible use:** AI responses can be inaccurate and agent actions require appropriate human oversight. Test the behavior, data access, safety controls, and legal or regulatory fit for your use case.

## What you will learn

1. Shape Copilot with repository instructions, specialized agents, reusable prompts, and skills.
2. Choose a prompt agent or hosted agent and the Responses or Invocations protocol.
3. Build a typed Agent Framework agent with safe function tools.
4. Provision and deploy through the unified `azure.yaml` and `azd`.
5. Add Foundry tools, MCP, Foundry Toolbox, Foundry IQ, and Azure AI Search.
6. Build evaluation datasets, run quality gates, trace failures, and monitor production.
7. Apply managed identity, least privilege, tool approval, guardrails, OIDC, and environment protection.
8. Decide when to optimize instructions, retrieval, tools, models, or fine-tune.

## Golden-path architecture

```mermaid
flowchart LR
    Dev[Developer using GitHub Copilot]
    Repo[Copilot-customized repository]
    Agent[Engineering Enablement Advisor<br/>Agent Framework]
    Tools[Typed read-only tools]
    Toolbox[Optional Foundry Toolbox<br/>Learn MCP + web search]
    IQ[Optional Foundry IQ<br/>internal standards + runbooks]
    Runtime[Foundry Agent Service<br/>Responses 2.0]
    Model[Foundry model deployment]
    Obs[Application Insights<br/>evaluations and traces]

    Dev --> Repo
    Repo --> Agent
    Agent --> Tools
    Agent -. current public knowledge .-> Toolbox
    Toolbox -. private enterprise knowledge .-> IQ
    Agent --> Runtime
    Runtime --> Model
    Runtime --> Obs
```

The sample deliberately uses **one agent**. Add tools and knowledge before adding agents, and add multi-agent orchestration only when a measured requirement cannot be met by a simpler design.

## Meaningful use case

The advisor models a realistic internal developer-platform service:

- **GitHub Copilot** accelerates and governs repository work through versioned instructions, custom agents, prompt files, skills, CI, and code review.
- **Microsoft Foundry** hosts the runtime advisor with managed identity, immutable versions, evaluation, tracing, and OIDC deployment.
- A deterministic **production-readiness assessment** returns go, conditional-go, or no-go plus missing identity, evaluation, observability, rollback, approval, permission, idempotency, audit, privacy, governance, and preview controls.
- **Foundry Toolbox** optionally supplies current public Microsoft documentation without changing agent code.
- **Foundry IQ** optionally supplies reusable, multi-source internal standards, architecture decisions, and operational runbooks with citations. The repository documents but does not implement end-user permission trimming.
- **Fabric IQ** and **Work IQ** are treated as separate choices for business analytics and Microsoft 365 work context, not aliases for Foundry IQ.

The base agent remains runnable without a toolbox. Knowledge integrations are opt-in because they require additional resources, identity, RBAC, cost, and preview decisions.

## Repository map

| Path | Purpose |
|---|---|
| `src/foundry-advisor/` | Runnable hosted agent and deterministic tool logic |
| `src/foundry-advisor/toolbox.yaml` | Optional current-docs toolbox with web search and Microsoft Learn MCP |
| `azure.yaml` | Unified Foundry project, model deployment, and hosted-agent definition |
| `eval.intent.yaml`, `evals/` | Portable evaluation intent and seed behavioral cases |
| `.github/copilot-instructions.md` | Always-on repository guidance for Copilot |
| `.github/agents/` | Specialized architect, builder, and evaluator agents |
| `.github/prompts/` | Reusable IDE prompt files |
| `.github/skills/` | On-demand Foundry lifecycle skill |
| `.github/workflows/` | Copilot environment setup, CI, and manual OIDC deployment |
| `docs/` | Progressive workshop and official-source register |

## Local validation

No Azure subscription or model call is required for the deterministic checks.

### PowerShell

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\ruff check .
.\.venv\Scripts\python -m pytest
.\.venv\Scripts\python -m compileall -q src tests scripts
.\.venv\Scripts\python scripts\validate_repo.py
```

### Bash

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/ruff check .
.venv/bin/python -m pytest
.venv/bin/python -m compileall -q src tests scripts
.venv/bin/python scripts/validate_repo.py
```

## Deploy the reference agent

Deployment creates or changes billable Azure resources. Review [prerequisites](docs/00-prerequisites.md) and [deployment](docs/03-deploy.md) first.

```powershell
azd version
azd ext install microsoft.foundry
azd auth login
az login

azd env new foundry-agents-dev
azd env set AZURE_AI_MODEL_DEPLOYMENT_NAME gpt-5.4-mini
azd provision
azd ai agent run
```

In a second terminal:

```powershell
azd ai agent invoke --local "Design an engineering standards assistant with permission-aware grounding."
```

Stop the local server, then deploy and run one remote smoke test:

```powershell
azd deploy
azd ai agent invoke "Design an engineering standards assistant with permission-aware grounding."
```

The checked-in `azure.yaml` follows the current Foundry source-code deployment guidance and declares `gpt-5.4-mini`. Keep the azd environment value aligned if you change that deployment. Model versions, regions, quota, and capacity vary by subscription. Verify them before provisioning rather than assuming this deployment is available.

To enable current public documentation or internal enterprise grounding, follow [Toolbox and Foundry IQ](docs/04-foundry-iq.md).

## Use the Copilot customizations

- Select `foundry-architect` for a read-only design.
- Select `foundry-builder` for an implementation task.
- Select `foundry-evaluator` to add behavioral evaluation coverage.
- In supported IDEs, run `/design-foundry-agent`, `/design-knowledge-layer`, `/assess-production-readiness`, `/add-foundry-tool`, `/prepare-foundry-deployment`, or `/create-foundry-evaluation`.
- Agent skills are loaded when relevant from `.github/skills/foundry-agent-lifecycle/`.
- Copilot cloud agent receives a ready Python environment from `.github/workflows/copilot-setup-steps.yml`.

See [Using GitHub Copilot](docs/01-use-copilot.md) for support and preview details.

## Learning path

| Guide | Outcome |
|---|---|
| [Prerequisites](docs/00-prerequisites.md) | Install supported tooling and understand roles, cost, and preview status |
| [Use GitHub Copilot](docs/01-use-copilot.md) | Apply instructions, prompt files, custom agents, skills, setup steps, and MCP |
| [Build the agent](docs/02-build-agent.md) | Understand and extend the reference Agent Framework application |
| [Deploy to Foundry](docs/03-deploy.md) | Provision, run, deploy, invoke, version, and clean up safely |
| [Tools and RAG](docs/04-tools-rag.md) | Choose function tools, built-ins, OpenAPI, MCP, Toolbox, and Azure AI Search |
| [Toolbox and Foundry IQ](docs/04-foundry-iq.md) | Ground the advisor in current public docs and optional permission-aware internal knowledge |
| [Evaluate and observe](docs/05-evaluate-observe.md) | Run smoke and regression evaluations and diagnose failures from traces |
| [Security and CI/CD](docs/06-security-cicd.md) | Apply RBAC, managed identity, OIDC, guardrails, and protected deployments |
| [Foundry use cases](docs/07-use-cases.md) | Map business scenarios to suitable agent patterns |
| [Copilot SDK on Foundry](docs/08-copilot-sdk-on-foundry.md) | Understand the advanced option of hosting a GitHub Copilot SDK runtime in Foundry |
| [Optimize or fine-tune](docs/09-optimize-finetune.md) | Choose the lowest-cost improvement lever based on evaluation evidence |
| [Official sources](docs/sources.md) | Check current GitHub and Microsoft documentation, dates, and versions |

## Non-goals

- A separate sample application for every Foundry feature.
- Automatic production deployment from pull requests.
- Secret-based Azure authentication.
- Multi-agent orchestration before a single-agent design is measured and found insufficient.
- Claiming a model, region, quota, price, or preview feature is universally available.

## License

[MIT](LICENSE)
