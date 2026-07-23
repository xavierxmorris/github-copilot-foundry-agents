# 09 - Optimize, change models, or fine-tune

Use evaluation evidence to choose the lowest-cost intervention that addresses the root cause.

## Improvement order

1. Fix the requirement and success criteria.
2. Improve system instructions and examples.
3. Fix tool descriptions, schemas, validation, and errors.
4. Improve retrieval data, chunking, ranking, authorization, and citations.
5. Add missing evaluation coverage.
6. Optimize the prompt or agent instructions.
7. Change model or deployment settings.
8. Fine-tune only when the remaining gap is stable, measurable, and data-supported.

## Diagnose before changing

| Failure pattern | Likely lever |
|---|---|
| Agent chooses the wrong tool | Tool name, description, schema, or instructions |
| Answer lacks current facts | Retrieval or web grounding |
| Correct evidence, poor answer | Instructions, examples, evaluator rubric, or model |
| Inconsistent JSON or style | Structured output, examples, or SFT |
| Preference or tone mismatch | Instructions first, then preference optimization where supported |
| Verifiable reasoning failure | Better tools and decomposition first; RFT only with a strong grader and supported model |
| Safety regression | Guardrails, tool boundaries, policy instructions, and adversarial evaluation |

## Prompt optimization

Foundry's evaluation and optimization flow can:

1. Generate or register an evaluation suite.
2. Run a baseline.
3. Cluster failures.
4. Generate candidate instructions.
5. Evaluate candidates against the same suite.
6. Deploy a candidate only after review.
7. Compare the new and previous agent versions.

Do not optimize against a dataset that leaks answers, lacks hard negatives, or fails to represent production traffic.

## Fine-tuning choices

| Method | Best fit | Data |
|---|---|---|
| Supervised fine-tuning | Stable task, format, extraction, classification, or domain response pattern | High-quality input/output examples |
| Direct preference optimization | Preference, tone, style, or ranking of good versus bad responses | Chosen/rejected pairs |
| Reinforcement fine-tuning | Objectively gradable reasoning or tool-use behavior | Prompts plus a reliable grader |

Availability varies by model, region, subscription, and preview program. Verify current model support rather than copying a static compatibility table.

## Fine-tuning gates

Proceed only when:

- The base model has a measured baseline.
- Prompt, tool, and retrieval improvements were tried.
- Training, validation, and held-out test data are separated.
- Data is licensed, governed, representative, and free from secrets.
- The expected gain is worth training, hosting, evaluation, and maintenance cost.
- A rollback model and deployment plan exists.

After training, evaluate checkpoints rather than assuming the final checkpoint is best. Measure quality, safety, latency, and token cost against the original baseline.

Return to the [README](../README.md) or consult [official sources](sources.md).
