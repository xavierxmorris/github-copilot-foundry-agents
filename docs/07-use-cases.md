# 07 - Microsoft Foundry use cases

Use cases should drive agent type, protocol, tools, evaluators, and operational controls.

## Pattern matrix

| Use case | Starting point | Tools | Primary evaluation |
|---|---|---|---|
| Customer support | Prompt agent with managed tools; hosted when custom logic is required | File Search, Azure AI Search, functions, MCP | Task adherence, relevance, groundedness, indirect attack |
| Enterprise knowledge | Prompt or hosted Responses agent | Azure AI Search, File Search, Toolbox | Retrieval, groundedness, citation quality |
| Action automation | Hosted Responses agent | Typed functions, OpenAPI, MCP, Toolbox | Tool-call accuracy, task completion, approval |
| Data analysis | Prompt agent with Code Interpreter; hosted for custom libraries | Code Interpreter, files, functions | Numeric correctness, task adherence, safety |
| Real-time research | Prompt or hosted Responses agent | Web search, MCP | Citation quality, relevance, sourced behavior |
| Event or webhook processing | Hosted Invocations agent | Functions, OpenAPI, MCP | Schema compliance, latency, error handling |
| Multi-agent orchestration | Hosted orchestrator only after simpler options fail | A2A, MCP, functions | Handoff accuracy, task completion, latency, cost |
| Voice or real-time streaming | Hosted agent with a supported duplex protocol | Voice and media services | End-to-end latency, interruption handling, safety |

## Decision questions

Before selecting a pattern:

1. Is the primary output an answer, an action, or a structured event?
2. Does the agent need custom code or only instructions and managed tools?
3. Does the caller require an OpenAI-compatible conversation or a custom payload?
4. Which data must be fresh, cited, and authorization-aware?
5. Which actions are irreversible?
6. What quality, safety, latency, and cost thresholds define success?
7. Who owns incidents and rollback?

## Avoid premature complexity

Do not add:

- A second agent when a tool is enough.
- RAG when a small stable instruction is enough.
- Fine-tuning when retrieval or prompt quality is the problem.
- An MCP server for a single private function.
- A hosted runtime when a prompt agent meets the requirements.
- A custom protocol when Responses is sufficient.

The data behind this guide is also available to the reference agent in `src/foundry-advisor/use_cases.json`.

Continue to [GitHub Copilot SDK on Foundry](08-copilot-sdk-on-foundry.md).
