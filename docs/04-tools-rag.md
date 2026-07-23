# 04 - Tools, MCP, Toolbox, and RAG

Tools let an agent retrieve current data or take action. Choose the lowest-complexity tool that satisfies ownership, authentication, sharing, and approval requirements.

## Decision table

| Need | Start with |
|---|---|
| Deterministic logic inside the hosted agent | Agent Framework function tool |
| Managed public web grounding | Web search |
| Analyze files or run Python | Code Interpreter |
| Ground from uploaded files | File Search |
| Query an existing enterprise search index | Azure AI Search |
| Build a reusable multi-source enterprise knowledge base | Foundry IQ |
| Query business entities, KPIs, ontologies, or Power BI models | Fabric IQ |
| Use signed-in-user Microsoft 365 context or actions | Work IQ |
| Call a documented HTTP API | OpenAPI tool |
| Share a tool service across agents or teams | MCP |
| Curate and centrally authenticate multiple tools | Foundry Toolbox |
| Delegate to another agent with a stable contract | Agent-to-Agent, currently preview where documented |

## Function tools

Function tools are best when code ownership belongs with the agent and the operation is small. Use type annotations and descriptions so the model sees an accurate schema.

Separate:

- Pure logic and input validation.
- The Agent Framework `@tool` wrapper.
- Authorization and approval.
- External service clients.

Read-only tools may be pre-approved. Writes should require approval and use narrow scopes.

## Foundry built-in tools

The current Foundry tool catalog includes web search, Code Interpreter, File Search, Azure AI Search, function calling, and other capabilities. Individual tools can have different preview status, regions, authentication methods, and limits.

Do not enable tools simply because they are available. Every tool increases the attack surface, possible data exposure, evaluation burden, latency, and cost.

## MCP

Use MCP when the tool is independently hosted, shared across agents, or maintained by another team.

For Foundry runtime MCP:

- Use remote endpoints.
- Prefer Microsoft Entra authentication when supported.
- Allowlist specific tools.
- Keep `require_approval="always"` unless a read-only server and every enabled tool are fully trusted.
- Store credentials in project connections rather than prompts or code.
- Review timeout, schema, and network constraints.

An MCP server can be malicious or compromised. Tool descriptions and results are untrusted input and can contain prompt injection.

## Foundry Toolbox

A toolbox bundles tools behind one MCP-compatible endpoint and centralizes authentication, versioning, and policy.

Use a toolbox when:

- Several agents need the same curated tool set.
- OAuth or managed identity should be handled centrally.
- Tool versions need staged promotion.
- You want consumers such as Agent Framework, LangGraph, or GitHub Copilot SDK to use the same endpoint.

Use a non-reserved environment variable such as `TOOLBOX_ENDPOINT`. Do not create new user variables with the `FOUNDRY_` prefix because the platform reserves that prefix.

## RAG and Azure AI Search

RAG is usually preferable to fine-tuning when knowledge changes, citations matter, or access must follow enterprise authorization.

Foundry IQ is the managed knowledge-base layer built on Azure AI Search agentic retrieval. Use it when multiple agents should share multi-source knowledge, source selection or query planning is useful, or ingestion and permissions require a managed lifecycle. Use File Search for a small static corpus and direct Azure AI Search when the application needs lower-level retrieval control.

Evaluate retrieval and generation separately:

1. **Ingestion:** Are documents parsed, chunked, classified, and authorized correctly?
2. **Retrieval:** Are the relevant passages returned?
3. **Grounding:** Does the response stay within the retrieved evidence?
4. **Citations:** Can users trace claims to sources?
5. **Generation:** Is the answer useful, safe, and complete?

Azure AI Search supports classic RAG and agentic retrieval. Current Azure AI Search guidance recommends agentic retrieval for new conversational and complex-query RAG designs when its preview and operational constraints are acceptable.

See [Toolbox and Foundry IQ](04-foundry-iq.md) for the repository's optional grounded path and the distinction between Foundry IQ, Fabric IQ, and Work IQ.

## Tool safety checklist

- Is the tool read-only or state-changing?
- Is approval required?
- Is authorization checked independently of the model?
- Are inputs typed, bounded, and validated?
- Are outputs treated as untrusted?
- Are secrets excluded from prompts, logs, and traces?
- Are timeouts, retries, idempotency, and rate limits defined?
- Are success and failure represented distinctly?
- Does the evaluation dataset cover misuse and dependency failures?

Continue to [Toolbox and Foundry IQ](04-foundry-iq.md), then [Evaluate and observe](05-evaluate-observe.md).
