import pytest

from foundry_tools import (
    calculate_token_volume,
    lookup_use_case_data,
    recommend_pattern_data,
)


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
