---
agent: "agent"
description: "Choose and design the correct Microsoft knowledge or IQ layer for an agent"
---

Design the knowledge layer for:

- Knowledge: ${input:knowledge:Describe the documents, data, analytics, or work context}
- Users: ${input:users:Who asks questions and how their permissions differ}
- Freshness: ${input:freshness:How current the answers must be}
- Actions: ${input:actions:Whether the agent only reads or also takes action}
- Governance: ${input:governance:Data residency, compliance, and citation requirements}

Read `docs/04-tools-rag.md`, `docs/04-foundry-iq.md`, `docs/sources.md`, and the current agent source.

Return:

1. A decision among no retrieval, File Search, documentation Toolbox, Foundry IQ, Fabric IQ, or Work IQ.
2. Why the other options do not fit.
3. Knowledge sources, ingestion or remote-query path, and refresh model.
4. Service identity and end-user permission enforcement.
5. Toolbox, MCP, and hosted-agent integration.
6. Preview, regional, compliance-boundary, and cost risks.
7. Evaluation cases for retrieval, citations, missing knowledge, prompt injection, and denied access.
8. The smallest implementation plan.

Do not edit files, create cloud resources, or assume all IQ features are generally available.
