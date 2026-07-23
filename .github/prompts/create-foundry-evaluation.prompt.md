---
agent: "agent"
description: "Create or extend a Foundry agent evaluation dataset and quality gates"
---

Create evaluation coverage for:

- Behavior: ${input:behavior:Describe the behavior or failure mode}
- Risk: ${input:risk:Describe safety, security, or business risk}
- Target threshold: ${input:threshold:Describe the acceptable quality threshold}

Read `eval.intent.yaml`, `evals/seed.jsonl`, the agent instructions, tools, and `docs/05-evaluate-observe.md`.

Add the smallest useful set of cases. Each JSONL row must contain `query` and `expected_behavior`. Cover at least one positive case, one ambiguous case, one tool or dependency failure, and one adversarial case when relevant.

Run repository validation and explain which evaluators are appropriate. Do not run a billable remote evaluation unless explicitly requested.
