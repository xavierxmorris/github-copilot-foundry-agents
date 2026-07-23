from __future__ import annotations

import json
from pathlib import Path
from typing import Annotated, Any, Literal

from agent_framework import tool
from pydantic import Field

_USE_CASES_PATH = Path(__file__).with_name("use_cases.json")


def _load_use_cases() -> list[dict[str, Any]]:
    with _USE_CASES_PATH.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list) or not data:
        raise RuntimeError("use_cases.json must contain a non-empty JSON array")
    if not all(
        isinstance(item, dict)
        and isinstance(item.get("id"), str)
        and bool(item["id"].strip())
        and isinstance(item.get("aliases", []), list)
        for item in data
    ):
        raise RuntimeError("Every use case must have a non-empty id and an aliases array")
    return data


USE_CASES = _load_use_cases()

_KNOWLEDGE_LAYERS: dict[str, dict[str, str]] = {
    "public-microsoft-docs": {
        "layer": "Foundry Toolbox with Microsoft Learn MCP and optional web search",
        "best_for": "Current public Microsoft product documentation and release information.",
        "integration": "Connect the hosted agent to one versioned toolbox MCP endpoint.",
        "identity_model": "No upstream authentication is required for Microsoft Learn MCP.",
        "avoid_when": "The answer must come from private enterprise content.",
    },
    "enterprise-documents": {
        "layer": "Foundry IQ",
        "best_for": (
            "Reusable, multi-source enterprise knowledge bases over authoritative documents "
            "and data with agentic retrieval and citations."
        ),
        "integration": (
            "Expose the Azure AI Search knowledge base MCP endpoint through a Foundry Toolbox."
        ),
        "identity_model": (
            "Use managed identity for service access; configure source ACL synchronization "
            "and query-time user identity when end-user trimming is required."
        ),
        "avoid_when": "The corpus is small, static, and adequately served by File Search.",
    },
    "business-analytics": {
        "layer": "Fabric IQ",
        "best_for": (
            "Business entities, KPIs, ontologies, Power BI semantic models, and analytical "
            "or operational data in Microsoft Fabric."
        ),
        "integration": "Connect the Foundry agent through the Fabric IQ preview tool.",
        "identity_model": (
            "The signed-in user's Fabric permissions govern accessible data; verify Fabric "
            "licensing and tenant consent for every intended caller."
        ),
        "avoid_when": "The need is document retrieval rather than semantic business analytics.",
    },
    "microsoft-365-work": {
        "layer": "Work IQ",
        "best_for": (
            "User-scoped Microsoft 365 context and actions across mail, calendar, files, "
            "people, chats, and sites."
        ),
        "integration": (
            "Connect through the Work IQ preview integration. Current Foundry integration "
            "docs require a Microsoft 365 Copilot license for each caller, while the core "
            "Work IQ API overview describes usage-based access; verify the chosen path."
        ),
        "identity_model": "Every request runs in the signed-in user's Microsoft 365 context.",
        "avoid_when": "The need is a centrally managed document knowledge base.",
    },
    "small-static-corpus": {
        "layer": "File Search",
        "best_for": "A small, stable file collection that doesn't need multi-source planning.",
        "integration": "Attach a vector store or file-search tool directly to the agent.",
        "identity_model": "The application controls which files are attached for each caller.",
        "avoid_when": (
            "The corpus needs recurring ingestion, source routing, or ACL synchronization."
        ),
    },
}

_KNOWLEDGE_LAYER_ALIASES = {
    "docs": "public-microsoft-docs",
    "microsoft-learn": "public-microsoft-docs",
    "policies": "enterprise-documents",
    "runbooks": "enterprise-documents",
    "foundry-iq": "enterprise-documents",
    "fabric": "business-analytics",
    "fabric-iq": "business-analytics",
    "m365": "microsoft-365-work",
    "work-iq": "microsoft-365-work",
    "files": "small-static-corpus",
}

_READINESS_REQUIRED_EVIDENCE = [
    "Identity and RBAC review",
    "Evaluation results",
    "Trace and alert evidence",
    "Rollback record",
    "Privacy and data-governance review when sensitive data is used",
    "Idempotency and audit evidence when actions are enabled",
]


def _require_boolean_values(**values: bool) -> None:
    for name, value in values.items():
        if not isinstance(value, bool):
            raise ValueError(f"{name} must be a boolean")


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


def recommend_knowledge_layer_data(
    knowledge_domain: str,
    *,
    requires_user_scoped_access: bool,
) -> dict[str, str]:
    _require_boolean_values(requires_user_scoped_access=requires_user_scoped_access)

    normalized = knowledge_domain.strip().lower()
    normalized = _KNOWLEDGE_LAYER_ALIASES.get(normalized, normalized)
    if normalized not in _KNOWLEDGE_LAYERS:
        choices = ", ".join(sorted(_KNOWLEDGE_LAYERS))
        raise ValueError(
            f"Unknown knowledge domain '{knowledge_domain}'. Choose one of: {choices}"
        )

    recommendation = dict(_KNOWLEDGE_LAYERS[normalized])
    if normalized == "enterprise-documents" and requires_user_scoped_access:
        recommendation["permission_requirement"] = (
            "Unsupported by this repository's shared hosted Toolbox path. Do not rely on the "
            "agent managed identity for user trimming. Use a caller-aware application or API "
            "path that passes the user's authorization to a supported ACL-aware knowledge source."
        )
    elif requires_user_scoped_access:
        recommendation["permission_requirement"] = (
            "Verify that the selected integration preserves the signed-in user's permissions "
            "end to end before exposing results."
        )
    else:
        recommendation["permission_requirement"] = (
            "A service identity can be sufficient only when every authorized caller may see "
            "the same corpus."
        )
    return recommendation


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


def _readiness_missing_controls(
    *,
    handles_sensitive_or_user_scoped_data: bool,
    has_side_effecting_tools: bool,
    uses_preview_features: bool,
    identity_review_complete: bool,
    evaluation_gate_present: bool,
    observability_present: bool,
    rollback_plan_present: bool,
    approvals_and_permission_tests_present: bool,
    idempotency_and_audit_present: bool,
    privacy_and_data_governance_review_complete: bool,
    preview_risk_accepted: bool,
) -> list[str]:
    missing_controls = []
    if not identity_review_complete:
        missing_controls.append("Complete identity, RBAC, and data-access review.")
    if not evaluation_gate_present:
        missing_controls.append("Add a repeatable evaluation gate with explicit thresholds.")
    if not observability_present:
        missing_controls.append("Add traces, failure telemetry, and an operational owner.")
    if not rollback_plan_present:
        missing_controls.append("Document and test rollback to a known-good agent version.")
    if (
        handles_sensitive_or_user_scoped_data or has_side_effecting_tools
    ) and not approvals_and_permission_tests_present:
        missing_controls.append(
            "Add approval, authorization, and allowed-versus-denied permission tests."
        )
    if has_side_effecting_tools and not idempotency_and_audit_present:
        missing_controls.append(
            "Add idempotency, replay protection, and durable audit logging for actions."
        )
    if (
        handles_sensitive_or_user_scoped_data
        and not privacy_and_data_governance_review_complete
    ):
        missing_controls.append(
            "Complete privacy, retention, residency, and data-governance review."
        )
    if uses_preview_features and not preview_risk_accepted:
        missing_controls.append(
            "Record preview acceptance, regional availability, fallback, and service terms."
        )
    return missing_controls


def _readiness_risk_tier(
    *,
    handles_sensitive_or_user_scoped_data: bool,
    has_side_effecting_tools: bool,
    uses_preview_features: bool,
) -> str:
    if handles_sensitive_or_user_scoped_data or has_side_effecting_tools:
        return "high"
    if uses_preview_features:
        return "moderate"
    return "low"


def _readiness_values(
    *,
    handles_sensitive_or_user_scoped_data: bool,
    has_side_effecting_tools: bool,
    uses_preview_features: bool,
    identity_review_complete: bool,
    evaluation_gate_present: bool,
    observability_present: bool,
    rollback_plan_present: bool,
    approvals_and_permission_tests_present: bool,
    idempotency_and_audit_present: bool,
    privacy_and_data_governance_review_complete: bool,
    preview_risk_accepted: bool,
) -> dict[str, bool]:
    return {
        "handles_sensitive_or_user_scoped_data": handles_sensitive_or_user_scoped_data,
        "has_side_effecting_tools": has_side_effecting_tools,
        "uses_preview_features": uses_preview_features,
        "identity_review_complete": identity_review_complete,
        "evaluation_gate_present": evaluation_gate_present,
        "observability_present": observability_present,
        "rollback_plan_present": rollback_plan_present,
        "approvals_and_permission_tests_present": approvals_and_permission_tests_present,
        "idempotency_and_audit_present": idempotency_and_audit_present,
        "privacy_and_data_governance_review_complete": (
            privacy_and_data_governance_review_complete
        ),
        "preview_risk_accepted": preview_risk_accepted,
    }


def _readiness_decision(risk_tier: str, missing_controls: list[str]) -> str:
    if missing_controls:
        return "no-go"
    if risk_tier == "low":
        return "go"
    return "conditional-go"


def _readiness_conditions(
    *,
    decision: str,
    risk_tier: str,
    uses_preview_features: bool,
) -> list[str]:
    conditions = []
    if decision == "conditional-go" and risk_tier == "high":
        conditions.append(
            "Use a high-risk release approval and retain authorization and audit evidence."
        )
    if decision == "conditional-go" and uses_preview_features:
        conditions.append(
            "Limit rollout scope, monitor preview behavior, and keep a tested fallback."
        )
    return conditions


def _readiness_result(values: dict[str, bool]) -> dict[str, Any]:
    missing_controls = _readiness_missing_controls(**values)
    risk_tier = _readiness_risk_tier(
        handles_sensitive_or_user_scoped_data=values[
            "handles_sensitive_or_user_scoped_data"
        ],
        has_side_effecting_tools=values["has_side_effecting_tools"],
        uses_preview_features=values["uses_preview_features"],
    )
    decision = _readiness_decision(risk_tier, missing_controls)
    return {
        "decision": decision,
        "risk_tier": risk_tier,
        "missing_controls": missing_controls,
        "conditions": _readiness_conditions(
            decision=decision,
            risk_tier=risk_tier,
            uses_preview_features=values["uses_preview_features"],
        ),
        "required_evidence": _READINESS_REQUIRED_EVIDENCE,
    }


def assess_production_readiness_data(
    *,
    handles_sensitive_or_user_scoped_data: bool,
    has_side_effecting_tools: bool,
    uses_preview_features: bool,
    identity_review_complete: bool,
    evaluation_gate_present: bool,
    observability_present: bool,
    rollback_plan_present: bool,
    approvals_and_permission_tests_present: bool,
    idempotency_and_audit_present: bool,
    privacy_and_data_governance_review_complete: bool,
    preview_risk_accepted: bool,
) -> dict[str, Any]:
    values = _readiness_values(
        handles_sensitive_or_user_scoped_data=handles_sensitive_or_user_scoped_data,
        has_side_effecting_tools=has_side_effecting_tools,
        uses_preview_features=uses_preview_features,
        identity_review_complete=identity_review_complete,
        evaluation_gate_present=evaluation_gate_present,
        observability_present=observability_present,
        rollback_plan_present=rollback_plan_present,
        approvals_and_permission_tests_present=approvals_and_permission_tests_present,
        idempotency_and_audit_present=idempotency_and_audit_present,
        privacy_and_data_governance_review_complete=privacy_and_data_governance_review_complete,
        preview_risk_accepted=preview_risk_accepted,
    )
    _require_boolean_values(**values)
    return _readiness_result(values)


def recommend_pattern_data(
    *,
    requires_custom_code: bool,
    requires_custom_request_schema: bool,
    requires_managed_conversation_history: bool,
) -> dict[str, str]:
    _require_boolean_values(
        requires_custom_code=requires_custom_code,
        requires_custom_request_schema=requires_custom_request_schema,
        requires_managed_conversation_history=requires_managed_conversation_history,
    )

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
    name="recommend_knowledge_layer",
    description=(
        "Choose between a documentation toolbox, Foundry IQ, Fabric IQ, Work IQ, "
        "and File Search for an agent's grounding needs."
    ),
    approval_mode="never_require",
)
def recommend_knowledge_layer(
    knowledge_domain: Annotated[
        Literal[
            "public-microsoft-docs",
            "enterprise-documents",
            "business-analytics",
            "microsoft-365-work",
            "small-static-corpus",
        ],
        Field(description="The kind of knowledge or context the agent needs."),
    ],
    requires_user_scoped_access: Annotated[
        bool,
        Field(
            description=(
                "Whether each user must see only content allowed by their own identity."
            )
        ),
    ],
) -> dict[str, str]:
    return recommend_knowledge_layer_data(
        knowledge_domain,
        requires_user_scoped_access=requires_user_scoped_access,
    )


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
    name="assess_production_readiness",
    description=(
        "Return a go, conditional-go, or no-go assessment and missing controls "
        "for a proposed production agent."
    ),
    approval_mode="never_require",
)
def assess_production_readiness(
    handles_sensitive_or_user_scoped_data: bool,
    has_side_effecting_tools: bool,
    uses_preview_features: bool,
    identity_review_complete: bool,
    evaluation_gate_present: bool,
    observability_present: bool,
    rollback_plan_present: bool,
    approvals_and_permission_tests_present: bool,
    idempotency_and_audit_present: bool,
    privacy_and_data_governance_review_complete: bool,
    preview_risk_accepted: bool,
) -> dict[str, Any]:
    return assess_production_readiness_data(
        handles_sensitive_or_user_scoped_data=handles_sensitive_or_user_scoped_data,
        has_side_effecting_tools=has_side_effecting_tools,
        uses_preview_features=uses_preview_features,
        identity_review_complete=identity_review_complete,
        evaluation_gate_present=evaluation_gate_present,
        observability_present=observability_present,
        rollback_plan_present=rollback_plan_present,
        approvals_and_permission_tests_present=approvals_and_permission_tests_present,
        idempotency_and_audit_present=idempotency_and_audit_present,
        privacy_and_data_governance_review_complete=(
            privacy_and_data_governance_review_complete
        ),
        preview_risk_accepted=preview_risk_accepted,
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
