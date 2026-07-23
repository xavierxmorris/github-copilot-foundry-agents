---
agent: "agent"
description: "Add a safe, typed tool to the reference Foundry hosted agent"
---

Add this capability to the Foundry Advisor:

${input:capability:Describe the data or action the tool provides}

Before editing, decide whether the capability should be:

- a local Agent Framework function tool,
- a Foundry built-in tool,
- an OpenAPI tool,
- an MCP server, or
- a Foundry Toolbox entry.

Prefer the least complex option. For local tools:

1. Put pure logic and validation in `src/foundry-advisor/foundry_tools.py`.
2. Add a thin typed `@tool` wrapper.
3. Require approval if the tool changes external state.
4. Add deterministic unit tests and evaluation cases.
5. Update the relevant documentation and sources.

Do not add credentials or deploy resources.
