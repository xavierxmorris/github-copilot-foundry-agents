# 08 - Host a GitHub Copilot SDK agent in Foundry

There are two distinct ideas in this repository:

1. **GitHub Copilot as the development agent** that plans, edits, tests, and reviews this codebase.
2. **GitHub Copilot SDK as an application runtime** that can itself be hosted as a Microsoft Foundry agent.

The golden path uses Microsoft Agent Framework because it is the smallest clear baseline for Foundry-native model, tool, protocol, and evaluation concepts. The Copilot SDK path is an advanced alternative.

## Current official sample

Microsoft's Foundry samples include a Python GitHub Copilot SDK agent using the Invocations protocol and server-sent event streaming:

`microsoft-foundry/foundry-samples/samples/python/hosted-agents/bring-your-own/invocations/github-copilot`

The sample supports two model backends:

- A GitHub Copilot model using a fine-grained token with Copilot Requests read permission.
- A Foundry model using `FOUNDRY_PROJECT_ENDPOINT`, `AZURE_AI_MODEL_DEPLOYMENT_NAME`, and managed identity.

If both are configured, the sample selects the Foundry model.

## When this pattern is useful

- You want Copilot SDK sessions, events, permissions, or skills in your application.
- You want the same runtime to use a Copilot model locally and a Foundry model in Azure.
- You need a custom Invocations response stream rather than the standard Responses contract.
- You understand the licensing, entitlement, token, and operational implications.

## Security review points

The official getting-started sample uses permissive choices for demonstration, including automatic permission approval. Do not copy those choices into production without a separate authorization and approval design.

Review:

- Fine-grained token scope and storage when using a Copilot model.
- Managed identity roles when using a Foundry model.
- Session persistence and tenant isolation.
- Skill directories as executable instruction dependencies.
- Tool permission handlers.
- The custom Invocations payload and SSE event contract.
- Error handling, backpressure, cancellation, and session cleanup.

## Recommended learning sequence

1. Complete the Agent Framework golden path.
2. Understand Responses and Invocations.
3. Review the official Copilot SDK hosted-agent sample.
4. Create a separate experiment rather than replacing the reference agent immediately.
5. Compare both runtimes with the same dataset, evaluators, latency, and cost metrics.
6. Adopt the Copilot SDK runtime only when its distinct capabilities justify the added dependency and security surface.

Continue to [Optimize or fine-tune](09-optimize-finetune.md).
