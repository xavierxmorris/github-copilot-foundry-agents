import pytest

from scripts.check_eval_results import evaluate_run, select_run


def test_select_run_uses_latest_created_at_by_default() -> None:
    payload = {
        "runs": [
            {"id": "old", "created_at": "2026-07-22T10:00:00Z", "result_counts": {}},
            {"id": "new", "created_at": "2026-07-23T10:00:00Z", "result_counts": {}},
        ]
    }

    assert select_run(payload)["id"] == "new"


def test_select_run_matches_workflow_run_name() -> None:
    payload = {
        "runs": [
            {"name": "other", "result_counts": {}},
            {"name": "github-123-1", "result_counts": {}},
        ]
    }

    assert select_run(payload, run_name="github-123-1")["name"] == "github-123-1"


def test_select_run_rejects_missing_workflow_run_name() -> None:
    with pytest.raises(ValueError, match="Expected one evaluation run"):
        select_run(
            {"runs": [{"name": "other", "result_counts": {}}]},
            run_name="github-123-1",
        )


def test_evaluate_run_passes_healthy_results() -> None:
    failures = evaluate_run(
        {
            "result_counts": {
                "total": 20,
                "passed": 20,
                "failed": 0,
                "errored": 0,
            }
        },
        min_pass_rate=1.0,
        max_failed=0,
        max_errored=0,
    )

    assert failures == []


def test_evaluate_run_reports_all_threshold_failures() -> None:
    failures = evaluate_run(
        {
            "result_counts": {
                "total": 20,
                "passed": 16,
                "failed": 3,
                "errored": 1,
            }
        },
        min_pass_rate=0.9,
        max_failed=1,
        max_errored=0,
    )

    assert len(failures) == 3


@pytest.mark.parametrize("pass_rate", [-0.1, 1.1])
def test_evaluate_run_rejects_invalid_pass_rate(pass_rate: float) -> None:
    with pytest.raises(ValueError, match="between 0 and 1"):
        evaluate_run(
            {
                "result_counts": {
                    "total": 1,
                    "passed": 1,
                    "failed": 0,
                    "errored": 0,
                }
            },
            min_pass_rate=pass_rate,
            max_failed=0,
            max_errored=0,
        )
