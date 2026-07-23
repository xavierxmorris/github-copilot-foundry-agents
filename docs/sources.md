# Official sources and currency register

Reviewed: **23 July 2026**

Use this page before changing version-sensitive commands, schemas, roles, availability, or preview claims. Prefer the most recently updated first-party page when sources disagree.

## Microsoft Foundry and Agent Framework

| Topic | Official source | Document date or update observed |
|---|---|---|
| Deploy your own hosted-agent code; the page still states azd 1.25.3+, Python 3.13+, `microsoft.foundry` | [Quickstart: Deploy your own code as a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-deploy-own-code) | Dated 30 Jun 2026; updated 2 Jul 2026 |
| Unified `azure.yaml`; legacy manifest deprecation; code deployment default | [Initialize a hosted agent project](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/init-agent-project) | Dated 15 Jun 2026; updated 7 Jul 2026 |
| Unified hosted-agent fields and service relationships | [Author azure.yaml for hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/author-azure-yaml) | Dated 1 Jul 2026; updated 7 Jul 2026 |
| Current code-deployment `entryPoint`, dependency resolution, and `env` shape | [Deploy a hosted agent from source code](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/deploy-hosted-agent-code) | Dated 9 Jul 2026; updated 21 Jul 2026 |
| Hosted-agent concepts and runtime | [What are hosted agents?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents) | Accessed 23 Jul 2026 |
| Agent Framework hosting, Responses and Invocations | [Host Microsoft Agent Framework agents as Foundry hosted agents](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/framework-hosted-agents) | Dated 30 Jun 2026; updated 2 Jul 2026 |
| Python function tools and approval modes | [Using function tools with an agent](https://learn.microsoft.com/en-us/agent-framework/agents/tools/function-tools) | Dated 1 Jul 2026; updated 10 Jul 2026 |
| Tool catalog, MCP, OpenAPI, Toolbox, built-ins | [Agent tools overview](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/tool-catalog) | Dated 23 Apr 2026; updated 11 Jul 2026 |
| Toolbox with web search and Microsoft Learn MCP | [Build a toolbox and use it with a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent) | Dated 9 Jul 2026; updated 13 Jul 2026 |
| Foundry IQ concepts and IQ workload distinctions | [What is Foundry IQ?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq) | Dated 19 May 2026; updated 5 Jun 2026 |
| Foundry IQ requirements, limits, security, and pricing | [Foundry IQ FAQ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/foundry-iq-faq) | Accessed 23 Jul 2026 |
| Connect a Foundry IQ knowledge base to an agent | [Connect agents to Foundry IQ knowledge bases](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect) | Dated 2 Jun 2026; updated 12 Jun 2026 |
| Foundry IQ hosted-agent and toolbox path | [Add a Foundry IQ knowledge base to a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-foundry-iq-hosted-agent) | Dated 17 Jun 2026; updated 7 Jul 2026 |
| Fabric IQ business semantics and analytics | [What is Fabric IQ?](https://learn.microsoft.com/en-us/fabric/iq/overview) | Dated 8 Jul 2026; updated 9 Jul 2026 |
| Foundry integration for Fabric IQ | [Connect agents to Fabric IQ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/fabric-iq) | Dated 26 Jun 2026; updated 9 Jul 2026 |
| Work IQ context, tools, governance, and usage billing | [Work IQ overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/) | Dated 16 Jun 2026; updated 17 Jun 2026 |
| Foundry integration for Work IQ | [Connect agents to Work IQ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/work-iq) | Dated 6 May 2026; updated 11 Jul 2026 |
| Hosted-agent RBAC and renamed roles | [Hosted agent permissions reference](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agent-permissions) | Dated 21 Apr 2026; updated 16 Jul 2026 |
| CI/CD with azd and OIDC | [Set up CI/CD for hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/set-up-ci-cd-cli) | Dated 15 Jun 2026; updated 7 Jul 2026 |
| Current Azure Developer CLI release | [Azure Developer CLI 1.28.0](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.28.0) | Published 15 Jul 2026 |
| OIDC from GitHub Actions to Azure | [Authenticate to Azure from GitHub Actions by OpenID Connect](https://learn.microsoft.com/en-us/azure/developer/github/connect-from-azure-openid-connect) | Updated 21 Jan 2026 |
| Hosted-agent evaluation | [Quickstart: Evaluate your hosted agent](https://learn.microsoft.com/en-us/azure/foundry/observability/quickstarts/quickstart-evaluate-hosted-agent) | Accessed 23 Jul 2026 |
| azd agent evaluation | [Run agent evaluations with azd](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/azure-developer-cli-evaluation) | Dated 2 Jun 2026; updated 18 Jun 2026 |
| Agent dashboard and continuous evaluation | [Monitor agents with the Agent Monitoring Dashboard](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/how-to-monitor-agents-dashboard) | Accessed 23 Jul 2026 |
| Guardrails | [Guardrails and controls overview](https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview) | Accessed 23 Jul 2026 |
| Prompt injection defenses | [Prompt Shields in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-prompt-shields) | Accessed 23 Jul 2026 |
| Azure AI Search RAG | [Retrieval-augmented generation overview](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) | Accessed 23 Jul 2026 |
| Current hosted-agent samples and unified `azure.yaml` | [Microsoft Foundry samples](https://github.com/microsoft-foundry/foundry-samples) | Main branch reviewed 23 Jul 2026 |
| Core azd schema and extension-registered infrastructure providers | [azure.yaml JSON schema](https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json) | Main branch reviewed 23 Jul 2026 |
| Released hosted-agent extension schema | [azure.ai.agent JSON schema](https://github.com/Azure/azure-dev/blob/main/cli/azd/extensions/azure.ai.agents/schemas/azure.ai.agent.json) | Main branch reviewed 23 Jul 2026 |
| Released hosted-agent extension version and azd minimum | [azure.ai.agents extension manifest](https://github.com/Azure/azure-dev/blob/main/cli/azd/extensions/azure.ai.agents/extension.yaml) | 1.0.0-beta.6 requires azd 1.27.1+ |
| Agent Framework sample source | [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Main branch reviewed 23 Jul 2026 |

### Source conflict note

Some Agent Framework pages still show older extension commands or legacy manifests in a deployment section. This repository installs `microsoft.foundry`, uses unified `azure.yaml`, and follows the released extension's stricter azd minimum.

The current sources conflict on `codeConfiguration.entryPoint`: the source-code deployment page updated 21 July 2026 shows a command list, while the released `azure.ai.agents` 1.0.0-beta.6 schema and current official samples require a scalar source filename. This repository follows the released parser with `entryPoint: main.py` and retains `dependencyResolution: remote_build` and the `env` map.

The generic authoring page describes bicep-less projects without an `infra` block, but the current core azd schema explicitly allows extensions to register providers and lists `microsoft.foundry` as its example. Current Foundry hosted-agent samples also use `language: python` and `infra.provider: microsoft.foundry`, and `azd ai agent run` validated this repository's shape. These fields are therefore retained.

Live validation on 23 July 2026 used `azd` 1.28.0 and `azure.ai.agents` 1.0.0-beta.6. `azd ai agent run` detected the Python project and served a healthy `/readiness` endpoint, while `azd ai agent doctor` still requested a deprecated per-service `agent.yaml`. This is recorded as a preview diagnostic mismatch; the repository does not reintroduce the legacy file.

The Work IQ documents currently conflict. The core Work IQ overview states that API usage is independent of Microsoft 365 Copilot licensing and uses usage-based billing, while the Foundry Work IQ preview integration updated 11 July 2026 lists a Microsoft 365 Copilot license as a prerequisite for every caller. Follow the integration-specific prerequisite and re-check the Work IQ licensing page before deployment.

## GitHub Copilot

GitHub Docs pages below did not expose a publication date in the fetched page. All were accessed on **23 July 2026**.

| Topic | Official source |
|---|---|
| Repository, path-specific, and agent instructions | [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Instruction types and precedence | [About customizing Copilot responses](https://docs.github.com/en/copilot/concepts/prompting/response-customization) |
| Create repository custom agents | [Creating custom agents for Copilot cloud agent](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents) |
| Agent profile schema, tool aliases, and MCP | [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration) |
| Prompt files and current IDE availability | [Your first prompt file](https://docs.github.com/en/copilot/tutorials/customization-library/prompt-files/your-first-prompt-file) |
| Create, install, update, and publish agent skills | [Adding agent skills for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |
| Agent skill concepts and supported Copilot surfaces | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Copilot cloud-agent setup workflow | [Configure the development environment](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment) |
| Repository-level MCP for cloud agent and code review | [Configure MCP servers for your repository](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers) |

## Current versions used by this repository

| Component | Repository baseline |
|---|---|
| Python | 3.13 |
| Azure Developer CLI | 1.27.1+ required by `azure.ai.agents` 1.0.0-beta.6; latest stable verified as 1.28.0, released 15 Jul 2026 |
| Foundry azd meta-extension | `microsoft.foundry` |
| Hosted-agent extension schema | `azure.ai.agents >=1.0.0-beta.6` |
| Responses protocol | 2.0.0 |
| GitHub Actions checkout | v7.0.1, pinned to commit in CI |
| GitHub Actions setup-python | v7.0.0, pinned to commit in CI |
| Azure setup-azd action | v2 / 2.3.0, pinned to commit in deployment workflow |
| Dependency review action | v5.0.0, pinned to commit in CI |

Re-check versions before release. Model deployment availability and version are subscription- and region-specific.
