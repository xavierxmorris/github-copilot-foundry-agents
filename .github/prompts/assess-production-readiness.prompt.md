---
agent: "agent"
description: "Assess whether a Microsoft Foundry agent is ready for production"
---

Assess this agent:

- Data and users: ${input:data:Sensitive data, user-scoped data, and caller types}
- Tools and actions: ${input:actions:Read-only and side-effecting capabilities}
- Preview dependencies: ${input:preview:Preview models, tools, protocols, or IQ workloads}
- Identity evidence: ${input:identity:RBAC and authorization review status}
- Quality evidence: ${input:quality:Evaluation suite, thresholds, and latest results}
- Operations: ${input:operations:Tracing, alerts, ownership, rollback, idempotency, and audit logging}
- Data governance: ${input:governance:Privacy, retention, residency, and preview acceptance}

Read `src/foundry-advisor/foundry_tools.py`, `evals/`, `docs/05-evaluate-observe.md`, and `docs/06-security-cicd.md`.

Return:

1. Risk tier.
2. Go, conditional-go, or no-go decision.
3. Missing mandatory controls.
4. Evidence that must be attached to the release.
5. The smallest remediation plan.

Do not deploy resources or describe a control as complete without evidence.
