import pytest

from foundry_tools import (
    assess_production_readiness_data,
    calculate_token_volume,
    lookup_use_case_data,
    recommend_knowledge_layer_data,
    recommend_pattern_data,
)


def test_developer_enablement_is_the_golden_use_case() -> None:
    result = lookup_use_case_data("platform-engineering")

    assert result["id"] == "developer-enablement"
    assert "Foundry IQ" in result["tools"]


def test_lookup_use_case_supports_aliases() -> None:
    result = lookup_use_case_data("RAG")

    assert result["id"] == "enterprise-knowledge"
    assert "Azure AI Search" in result["tools"]


def test_lookup_use_case_rejects_unknown_value() -> None:
    with pytest.raises(ValueError, match="Unknown use case"):
        lookup_use_case_data("telepathy")


def test_calculate_token_volume() -> None:
    result = calculate_token_volume(
        requests_per_day=1_000,
        average_input_tokens=800,
        average_output_tokens=200,
    )

    assert result["tokens_per_request"] == 1_000
    assert result["estimated_daily_tokens"] == 1_000_000
    assert result["estimated_30_day_tokens"] == 30_000_000


@pytest.mark.parametrize("value", [-1, 1.5, True])
def test_calculate_token_volume_rejects_invalid_counts(value: object) -> None:
    with pytest.raises(ValueError):
        calculate_token_volume(
            requests_per_day=value,  # type: ignore[arg-type]
            average_input_tokens=100,
            average_output_tokens=100,
        )


def test_recommend_prompt_agent_for_managed_scenario() -> None:
    result = recommend_pattern_data(
        requires_custom_code=False,
        requires_custom_request_schema=False,
        requires_managed_conversation_history=True,
    )

    assert result["agent_type"] == "prompt"
    assert result["protocol"] == "responses"


def test_recommend_invocations_for_custom_contract() -> None:
    result = recommend_pattern_data(
        requires_custom_code=True,
        requires_custom_request_schema=True,
        requires_managed_conversation_history=False,
    )

    assert result["agent_type"] == "hosted"
    assert result["protocol"] == "invocations"


def test_recommend_foundry_iq_for_permission_aware_enterprise_documents() -> None:
    result = recommend_knowledge_layer_data(
        "enterprise-documents",
        requires_user_scoped_access=True,
    )

    assert result["layer"] == "Foundry IQ"
    assert "Unsupported" in result["permission_requirement"]
    assert "caller-aware" in result["permission_requirement"]


def test_recommend_knowledge_layer_rejects_invalid_domain() -> None:
    with pytest.raises(ValueError, match="Unknown knowledge domain"):
        recommend_knowledge_layer_data(
            "telepathy",
            requires_user_scoped_access=False,
        )


def test_recommend_knowledge_layer_requires_boolean_access_flag() -> None:
    with pytest.raises(ValueError, match="must be a boolean"):
        recommend_knowledge_layer_data(
            "enterprise-documents",
            requires_user_scoped_access="yes",  # type: ignore[arg-type]
        )


@pytest.mark.parametrize(
    ("domain", "expected_layer"),
    [
        ("microsoft-learn", "Foundry Toolbox with Microsoft Learn MCP and optional web search"),
        ("fabric-iq", "Fabric IQ"),
        ("work-iq", "Work IQ"),
        ("files", "File Search"),
    ],
)
def test_recommend_knowledge_layer_aliases(domain: str, expected_layer: str) -> None:
    result = recommend_knowledge_layer_data(
        domain,
        requires_user_scoped_access=False,
    )

    assert result["layer"] == expected_layer


def test_recommend_pattern_requires_boolean_inputs() -> None:
    with pytest.raises(ValueError, match="requires_custom_code must be a boolean"):
        recommend_pattern_data(
            requires_custom_code="yes",  # type: ignore[arg-type]
            requires_custom_request_schema=False,
            requires_managed_conversation_history=False,
        )


def test_readiness_assessment_returns_no_go_when_controls_are_missing() -> None:
    result = assess_production_readiness_data(
        handles_sensitive_or_user_scoped_data=True,
        has_side_effecting_tools=True,
        uses_preview_features=True,
        identity_review_complete=False,
        evaluation_gate_present=False,
        observability_present=True,
        rollback_plan_present=False,
        approvals_and_permission_tests_present=False,
        idempotency_and_audit_present=False,
        privacy_and_data_governance_review_complete=False,
        preview_risk_accepted=False,
    )

    assert result["decision"] == "no-go"
    assert result["risk_tier"] == "high"
    assert len(result["missing_controls"]) == 7


def test_readiness_assessment_returns_go_for_complete_low_risk_agent() -> None:
    result = assess_production_readiness_data(
        handles_sensitive_or_user_scoped_data=False,
        has_side_effecting_tools=False,
        uses_preview_features=False,
        identity_review_complete=True,
        evaluation_gate_present=True,
        observability_present=True,
        rollback_plan_present=True,
        approvals_and_permission_tests_present=False,
        idempotency_and_audit_present=False,
        privacy_and_data_governance_review_complete=False,
        preview_risk_accepted=False,
    )

    assert result["decision"] == "go"
    assert result["risk_tier"] == "low"
    assert result["missing_controls"] == []


def test_readiness_assessment_returns_conditional_go_for_controlled_preview() -> None:
    result = assess_production_readiness_data(
        handles_sensitive_or_user_scoped_data=False,
        has_side_effecting_tools=False,
        uses_preview_features=True,
        identity_review_complete=True,
        evaluation_gate_present=True,
        observability_present=True,
        rollback_plan_present=True,
        approvals_and_permission_tests_present=False,
        idempotency_and_audit_present=False,
        privacy_and_data_governance_review_complete=False,
        preview_risk_accepted=True,
    )

    assert result["decision"] == "conditional-go"
    assert result["risk_tier"] == "moderate"
    assert result["conditions"]
