---
agent: "agent"
description: "Design a Microsoft Foundry agent from a use case and measurable success criteria"
---

Design a Microsoft Foundry agent for:

- Use case: ${input:useCase:Describe the business use case}
- Users: ${input:users:Who will use the agent?}
- Data: ${input:data:What data sources may it access?}
- Actions: ${input:actions:What actions may it perform?}
- Success: ${input:success:How will quality be measured?}

Read `AGENTS.md`, `azure.yaml`, `src/foundry-advisor/use_cases.json`, and `docs/`.

Return:

1. Prompt agent versus hosted agent decision.
2. Responses versus Invocations decision.
3. Minimal architecture and tool choices.
4. Identity, RBAC, approval, data, and network boundaries.
5. Evaluation dataset outline and deployment gates.
6. Incremental implementation plan with explicit non-goals.

Do not edit files or deploy resources.
