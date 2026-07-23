from __future__ import annotations

import json
from pathlib import Path
from typing import Annotated, Any

from agent_framework import tool
from pydantic import Field

_USE_CASES_PATH = Path(__file__).with_name("use_cases.json")


def _load_use_cases() -> list[dict[str, Any]]:
    with _USE_CASES_PATH.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list) or not data:
        raise RuntimeError("use_cases.json must contain a non-empty JSON array")
    return data


USE_CASES = _load_use_cases()


def lookup_use_case_data(use_case: str) -> dict[str, Any]:
    normalized = use_case.strip().lower()
    if not normalized:
        raise ValueError("use_case must not be empty")

    for item in USE_CASES:
        names = [item["id"], *item.get("aliases", [])]
        if normalized in {name.lower() for name in names}:
            return item

    choices = ", ".join(sorted(item["id"] for item in USE_CASES))
    raise ValueError(f"Unknown use case '{use_case}'. Choose one of: {choices}")


def calculate_token_volume(
    requests_per_day: int,
    average_input_tokens: int,
    average_output_tokens: int,
) -> dict[str, int]:
    values = {
        "requests_per_day": requests_per_day,
        "average_input_tokens": average_input_tokens,
        "average_output_tokens": average_output_tokens,
    }
    for name, value in values.items():
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError(f"{name} must be a non-negative integer")

    tokens_per_request = average_input_tokens + average_output_tokens
    daily_tokens = requests_per_day * tokens_per_request
    return {
        **values,
        "tokens_per_request": tokens_per_request,
        "estimated_daily_tokens": daily_tokens,
        "estimated_30_day_tokens": daily_tokens * 30,
    }


def recommend_pattern_data(
    *,
    requires_custom_code: bool,
    requires_custom_request_schema: bool,
    requires_managed_conversation_history: bool,
) -> dict[str, str]:
    agent_type = "hosted" if requires_custom_code or requires_custom_request_schema else "prompt"
    protocol = "invocations" if requires_custom_request_schema else "responses"

    if agent_type == "prompt":
        reason = (
            "The scenario can use a managed model, instructions, and tools "
            "without custom runtime code."
        )
    elif protocol == "invocations":
        reason = "The scenario needs custom code and a caller-defined request or response schema."
    else:
        reason = (
            "The scenario needs custom code but can use the OpenAI-compatible "
            "conversational contract."
        )

    history = (
        "Use the Responses protocol conversation or previous-response identifiers."
        if requires_managed_conversation_history
        else "Keep state minimal and add an explicit session only when the workflow needs it."
    )

    return {
        "agent_type": agent_type,
        "protocol": protocol,
        "reason": reason,
        "conversation_guidance": history,
    }


@tool(
    name="lookup_foundry_use_case",
    description=(
        "Look up a Microsoft Foundry agent use case and its recommended tools "
        "and evaluators."
    ),
    approval_mode="never_require",
)
def lookup_foundry_use_case(
    use_case: Annotated[
        str,
        Field(
            description=(
                "Use-case identifier or alias, such as customer-support, enterprise-knowledge, "
                "action-automation, data-analysis, realtime-research, multi-agent-orchestration, "
                "or event-processing."
            )
        ),
    ],
) -> dict[str, Any]:
    return lookup_use_case_data(use_case)


@tool(
    name="estimate_token_volume",
    description=(
        "Estimate daily and 30-day token volume. This does not calculate price because model "
        "pricing varies by model, region, deployment type, and date."
    ),
    approval_mode="never_require",
)
def estimate_token_volume(
    requests_per_day: Annotated[int, Field(description="Expected requests per day", ge=0)],
    average_input_tokens: Annotated[
        int,
        Field(description="Average input tokens per request", ge=0),
    ],
    average_output_tokens: Annotated[
        int,
        Field(description="Average output tokens per request", ge=0),
    ],
) -> dict[str, int]:
    return calculate_token_volume(
        requests_per_day,
        average_input_tokens,
        average_output_tokens,
    )


@tool(
    name="recommend_agent_pattern",
    description="Recommend prompt versus hosted agent and Responses versus Invocations protocol.",
    approval_mode="never_require",
)
def recommend_agent_pattern(
    requires_custom_code: Annotated[
        bool,
        Field(description="Whether the agent needs custom runtime code or third-party libraries"),
    ],
    requires_custom_request_schema: Annotated[
        bool,
        Field(description="Whether callers require a custom JSON or event payload contract"),
    ],
    requires_managed_conversation_history: Annotated[
        bool,
        Field(description="Whether the platform should manage conversational history"),
    ],
) -> dict[str, str]:
    return recommend_pattern_data(
        requires_custom_code=requires_custom_code,
        requires_custom_request_schema=requires_custom_request_schema,
        requires_managed_conversation_history=requires_managed_conversation_history,
    )
