# 05 - Evaluate and observe

Evaluation is the contract for agent behavior. Do not wait until production to decide what "good" means.

## Evaluation layers

| Layer | Purpose | Typical cadence |
|---|---|---|
| Unit tests | Verify deterministic tool and validation logic | Every change |
| Smoke evaluation | Confirm core behavior and deployment health | Every candidate deployment |
| Regression evaluation | Detect quality or safety drift | Release gate or scheduled |
| Trace analysis | Explain failures, latency, and tool behavior | During diagnosis |
| Continuous evaluation | Detect production drift from sampled traces | Opt-in production monitoring |

## Checked-in evaluation intent

`eval.yaml` records portable local intent:

- The `foundry-advisor` hosted agent.
- `evals/seed.jsonl`.
- Built-in task-adherence and relevance evaluators.

Each JSONL row has:

```json
{
  "query": "A representative user request",
  "expected_behavior": "An observable description of a good response"
}
```

Behavioral rubrics age better than hard-coded answers. For live web or API data, evaluate sourcing, tool use, uncertainty, and policy adherence rather than asking a judge model to know today's facts.

## Dataset design

Start with five to twenty smoke cases:

- Core happy paths.
- Ambiguous or underspecified requests.
- Tool selection.
- Tool errors or unavailable dependencies.
- Unsupported requests.
- Prompt injection and data-exfiltration attempts.
- Side-effect approval and refusal.
- Cost or latency boundaries.

Promote a smoke case into regression coverage when it catches a real defect.

The first remote evaluation in a new project must register the local dataset and resolve the evaluator references. `eval run` does not create those service artifacts as a side effect.

## Register and run the suite

Remote target evaluation invokes the deployed agent and can incur model and agent usage:

```powershell
azd ai agent eval generate `
  --dataset .\evals\seed.jsonl `
  --gen-instruction "Advise teams on Microsoft Foundry agent architecture and operations." `
  --evaluator builtin.task_adherence `
  --evaluator builtin.relevance `
  --eval-model $env:AZURE_AI_MODEL_DEPLOYMENT_NAME `
  --out-file eval.generated.yaml `
  --no-prompt

azd ai agent eval run --config eval.generated.yaml --no-prompt
```

The generated recipe pins project-registered artifacts for repeatable later runs. To generate broader synthetic coverage from instructions instead:

```powershell
azd ai agent eval generate `
  --gen-instruction "Advise teams on Microsoft Foundry agent architecture and operations." `
  --max-samples 25 `
  --no-wait `
  --no-prompt
```

To generate from recent traces, use the supported trace-window options and review the resulting data before treating it as ground truth. Production traces can contain sensitive data and poor user prompts.

## Analyze failures

Cluster failures by cause:

- Instruction ambiguity.
- Missing or misleading tool description.
- Retrieval miss.
- Tool authorization or dependency failure.
- Incorrect tool arguments.
- Hallucinated fact or citation.
- Safety or prompt-injection failure.
- Model capability.
- Latency, quota, or rate limit.

Fix the cause at the lowest layer possible. A model change is not the first answer to a broken tool schema.

## Tracing and monitoring

Hosted-agent projects can connect to Application Insights and the Foundry Agent Monitoring Dashboard. Use traces to correlate:

- Request and response.
- Model and token usage.
- Tool calls and errors.
- Latency.
- Agent version.
- Evaluation scores.

Keep sensitive content out of traces or apply appropriate controls, retention, access, and redaction.

## Continuous evaluation

Continuous evaluation is an opt-in, metered production capability. Current Foundry workflows can evaluate prompt-agent responses in near real time and hosted-agent traces on a schedule.

Start with the same evaluator dimensions used in regression tests so pre-production and production signals are comparable. Monitoring is incomplete unless a score drop has:

1. An alert owner.
2. A trace-based diagnosis path.
3. A rollback or mitigation path.
4. A re-evaluation requirement after remediation.

Continue to [Security and CI/CD](06-security-cicd.md).
