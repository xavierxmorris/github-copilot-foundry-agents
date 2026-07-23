from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _result_counts(run: dict[str, Any]) -> dict[str, int]:
    counts = run.get("result_counts")
    if not isinstance(counts, dict):
        raise ValueError("Evaluation output does not contain result_counts")

    required = ("total", "passed", "failed", "errored")
    if any(not isinstance(counts.get(name), int) for name in required):
        raise ValueError("Evaluation result_counts contains invalid values")
    return {name: counts[name] for name in required}


def select_run(
    payload: dict[str, Any],
    *,
    run_name: str | None = None,
) -> dict[str, Any]:
    if isinstance(payload.get("result_counts"), dict):
        if run_name and payload.get("name") != run_name:
            raise ValueError(f"Evaluation output does not contain run {run_name!r}")
        return payload

    runs = payload.get("runs")
    if not isinstance(runs, list) or not runs:
        raise ValueError("Evaluation output does not contain any runs")
    if not all(isinstance(run, dict) for run in runs):
        raise ValueError("Evaluation output contains an invalid run")
    if run_name:
        matches = [run for run in runs if run.get("name") == run_name]
        if len(matches) != 1:
            raise ValueError(f"Expected one evaluation run named {run_name!r}")
        return matches[0]

    return max(
        runs,
        key=lambda run: str(run.get("created_at", "")),
    )


def evaluate_run(
    run: dict[str, Any],
    *,
    min_pass_rate: float,
    max_failed: int,
    max_errored: int,
) -> list[str]:
    if not 0 <= min_pass_rate <= 1:
        raise ValueError("min_pass_rate must be between 0 and 1")
    if max_failed < 0 or max_errored < 0:
        raise ValueError("Failure thresholds must be non-negative")

    counts = _result_counts(run)
    if counts["total"] <= 0:
        return ["evaluation produced no scored results"]

    pass_rate = counts["passed"] / counts["total"]
    failures: list[str] = []
    if pass_rate < min_pass_rate:
        failures.append(
            f"pass rate {pass_rate:.1%} is below required {min_pass_rate:.1%}"
        )
    if counts["failed"] > max_failed:
        failures.append(
            f"{counts['failed']} failed criteria exceeds maximum {max_failed}"
        )
    if counts["errored"] > max_errored:
        failures.append(
            f"{counts['errored']} errored criteria exceeds maximum {max_errored}"
        )
    return failures


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail CI when a Foundry eval misses thresholds.")
    parser.add_argument("results", type=Path, help="JSON exported by azd ai agent eval show")
    parser.add_argument("--run-name", help="Exact run name started by the current workflow")
    parser.add_argument("--min-pass-rate", type=float, default=1.0)
    parser.add_argument("--max-failed", type=int, default=0)
    parser.add_argument("--max-errored", type=int, default=0)
    args = parser.parse_args()

    payload = json.loads(args.results.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Evaluation output must contain a JSON object")

    run = select_run(payload, run_name=args.run_name)
    failures = evaluate_run(
        run,
        min_pass_rate=args.min_pass_rate,
        max_failed=args.max_failed,
        max_errored=args.max_errored,
    )
    counts = _result_counts(run)
    print(
        "Evaluation results: "
        f"{counts['passed']}/{counts['total']} passed, "
        f"{counts['failed']} failed, {counts['errored']} errored."
    )
    if failures:
        raise SystemExit("Evaluation quality gate failed: " + "; ".join(failures))
    print("Evaluation quality gate passed.")


if __name__ == "__main__":
    main()
