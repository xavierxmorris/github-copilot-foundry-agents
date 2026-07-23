# 04 - Ground the advisor with Toolbox and Foundry IQ

Reviewed: **23 July 2026**

The base Engineering Enablement Advisor is intentionally useful without external knowledge: its deterministic tools recommend architectures, protocols, and knowledge layers. Grounding is an optional progression because it adds resources, permissions, cost, and data-governance responsibilities.

The current hosted-agent Toolbox quickstart and the full Foundry IQ hosted-agent path include preview surfaces. Do not make them an unreviewed production dependency.

## The two-stage knowledge path

| Stage | Purpose | Technology |
|---|---|---|
| Current public guidance | Search current Microsoft documentation and public web information | Foundry Toolbox with Microsoft Learn MCP and web search |
| Internal engineering knowledge | Retrieve approved standards, architecture decisions, and runbooks from one reusable multi-source knowledge base | Foundry IQ, Azure AI Search agentic retrieval, and Foundry Toolbox |

The hosted-agent code supports both stages through `FoundryToolbox`. It enables the toolbox only when `TOOLBOX_ENDPOINT` or `TOOLBOX_NAME` is configured, so the base deployment has no hidden dependency.

## Stage 1 - Current public Microsoft guidance

The checked-in `src/foundry-advisor/toolbox.yaml` contains:

- Web search for current public information.
- The public Microsoft Learn MCP server at `https://learn.microsoft.com/api/mcp`.

Create the toolbox after selecting or provisioning a Foundry project:

```powershell
azd ai toolbox create engineering-knowledge `
  --from-file .\src\foundry-advisor\toolbox.yaml

azd ai toolbox show engineering-knowledge --output json
```

The create command publishes the first immutable toolbox version and prints a versioned MCP endpoint. Copy that endpoint.

Public web and Microsoft Learn tools receive the queries the agent sends to them. Do not route secrets, private code, or internal policy text to those tools.

For a local run, add it to `src/foundry-advisor/.env`:

```text
TOOLBOX_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/engineering-knowledge/versions/<version>/mcp?api-version=v1
```

For deployment, store it in the azd environment:

```powershell
azd env set TOOLBOX_ENDPOINT "<versioned-toolbox-endpoint>"
```

Then add the optional mapping to the `foundry-advisor` service in `azure.yaml`:

```yaml
env:
  AZURE_AI_MODEL_DEPLOYMENT_NAME: ${AZURE_AI_MODEL_DEPLOYMENT_NAME}
  TOOLBOX_ENDPOINT: ${TOOLBOX_ENDPOINT}
```

Redeploy after the change. The agent instructions require citations and tell the agent not to fill gaps from memory when a toolbox is configured.

## Stage 2 - Internal standards with Foundry IQ

Foundry IQ is a managed knowledge layer built on Azure AI Search agentic retrieval. A knowledge base can combine multiple knowledge sources and can be shared by multiple agents. Depending on the source and configuration, it can automate ingestion, chunking, embeddings, metadata extraction, refresh, ACL synchronization, source selection, query planning, reranking, and citation-backed retrieval.

Some Foundry IQ capabilities are generally available and others remain preview. The portal currently exposes preview features. Check the REST API version, region, source support, and pricing before choosing a production design.

### Good engineering-enablement sources

- Platform engineering standards and paved-road documentation.
- Architecture decision records.
- Production runbooks and incident procedures.
- Secure coding and cloud governance policies.
- Service ownership and support documentation.

Keep rapidly changing work context such as personal mail and meetings in Work IQ, and keep semantic business analytics such as KPIs and Power BI models in Fabric IQ.

### Required architecture

```mermaid
flowchart LR
    U[Engineer] --> A[Hosted enablement advisor]
    A -->|MCP| T[Foundry Toolbox]
    T -->|Agentic identity| KB[Foundry IQ knowledge base MCP]
    KB --> KS[Knowledge sources]
    KS --> IDX[(Azure AI Search)]
```

The Foundry IQ knowledge base exposes one MCP tool, `knowledge_base_retrieve`. A `RemoteTool` project connection targets that endpoint. A toolbox exposes the connection to the hosted agent.

### Prerequisites and identity

You need an Azure AI Search service that supports agentic retrieval, with managed identity and RBAC enabled.

| Identity | Role | Scope | Purpose |
|---|---|---|---|
| Provisioning user | Search Service Contributor | Search service | Create the index, knowledge source, and knowledge base |
| Provisioning user | Search Index Data Contributor | Search service | Upload or update indexed documents |
| Search service managed identity | Cognitive Services User | Foundry account | Call the model used for query planning or answer synthesis |
| Deployed agent identity | Search Index Data Reader | Search service | Retrieve through the knowledge base |

The deployed agent identity is created only after the first agent deployment.

### Shared identity versus user permission trimming

The simple hosted-agent quickstart uses the agent's managed identity. That is appropriate only when every authorized caller may access the same corpus.

This repository's optional toolbox path implements that shared-corpus pattern only. It does not claim end-user permission trimming.

The current shared hosted Toolbox path in this repository can't vary the upstream authorization header per request. If each engineer must see only documents allowed by their own identity, use a caller-aware application or API path that can:

1. Choose a knowledge source that supports document-level permissions.
2. Configure ACL synchronization or source-native permission enforcement.
3. Pass the caller's authorization at query time where the integration requires it.
4. Test allowed and denied documents with separate users.

Granting the agent identity `Search Index Data Reader` alone does **not** create user-specific trimming. Do not advertise the shared hosted path as permission-aware for end users.

### Build the knowledge base

Use the Foundry **Build > Knowledge** experience for a proof of concept, or follow the official programmatic workflow:

1. Create one or more knowledge sources.
2. Create a knowledge base that references them.
3. Select retrieval reasoning effort and output mode.
4. Test query plans, subqueries, citations, and permission behavior.
5. Connect the knowledge base MCP endpoint to the Foundry project.

For an agent that performs its own reasoning, prefer extractive retrieval unless answer synthesis is a deliberate requirement. Answer synthesis adds another model-generated layer and is required for some sources such as web knowledge, but it can otherwise duplicate the hosted agent's generation step.

The official hosted-agent quickstart includes a safe-to-rerun `provision_kb.py`, toolbox definition, and azd post-provision hooks. Reuse that sample when you want automated provisioning rather than copying a partial script into this repository.

### Connect the knowledge base to the toolbox

The current quickstart uses Agentic Identity:

```powershell
azd ai connection create engineering-knowledge-mcp `
  --kind remote-tool `
  --target "https://<search>.search.windows.net/knowledgebases/<kb>/mcp?api-version=2026-05-01-preview" `
  --auth-type agentic-identity `
  --audience https://search.azure.com `
  --metadata "ApiType=Azure"
```

Add that connection to a toolbox definition as an MCP tool with:

- `server_label: engineering_knowledge`
- The knowledge base MCP `server_url`
- `project_connection_id: engineering-knowledge-mcp`
- `require_approval: never` for read-only retrieval

Create and publish a new toolbox version, set its versioned endpoint as `TOOLBOX_ENDPOINT`, and redeploy the agent.

## Foundry IQ, Fabric IQ, and Work IQ are different

| Workload | Use it for | Example |
|---|---|---|
| Foundry IQ | Enterprise documents and multi-source knowledge through Azure AI Search | "What is our approved AKS deployment standard?" |
| Fabric IQ | Business entities, ontologies, KPIs, Power BI semantic models, and Fabric data agents | "Which shipments are at risk against our cold-chain KPI?" |
| Work IQ | Signed-in-user Microsoft 365 context and actions | "Summarize my meetings and draft follow-up tasks." |

The Foundry integrations for Fabric IQ and Work IQ are preview. Both can involve costs and data processing outside the Azure compliance boundary, so review service terms and geographic requirements. Fabric IQ also requires the appropriate Fabric licensing, published items, delegated permissions, and tenant consent.

The Work IQ documents currently conflict on licensing. The core Work IQ API overview describes usage-based access independent of Microsoft 365 Copilot licensing, while the Foundry Work IQ preview integration requires a Microsoft 365 Copilot license for every caller. Follow the prerequisites for the integration you deploy and re-check the current licensing page.

The current Foundry Work IQ integration uses delegated on-behalf-of authentication with a bring-your-own Entra application and admin consent. App-only authentication isn't supported for that path.

## Evaluation additions

When knowledge is enabled, extend the smoke dataset with:

- An answer present in the knowledge base with required citations.
- An answer absent from the knowledge base that must return "I don't know" or "not grounded".
- A prompt-injection string embedded in a retrieved document.
- A user who is allowed to access a document.
- A user who must not receive that document.
- A stale or conflicting policy document.
- A toolbox or knowledge-source outage.

Measure retrieval and citation behavior separately from general response quality.

## Official implementation references

- [What is Foundry IQ?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq)
- [Connect agents to Foundry IQ knowledge bases](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect)
- [Foundry IQ hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-foundry-iq-hosted-agent)
- [Toolbox hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent)

Continue to [Evaluate and observe](05-evaluate-observe.md).
