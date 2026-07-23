from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "azure.yaml",
    "eval.yaml",
    ".github/copilot-instructions.md",
    ".github/workflows/ci.yml",
    ".github/workflows/copilot-setup-steps.yml",
    ".github/workflows/deploy-foundry.yml",
    ".github/skills/foundry-agent-lifecycle/SKILL.md",
    "src/foundry-advisor/main.py",
    "src/foundry-advisor/foundry_tools.py",
    "src/foundry-advisor/requirements.txt",
    "evals/seed.jsonl",
]

LOCAL_LINK_PATTERN = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)]+)\)")


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path.relative_to(REPO_ROOT)} must contain a YAML mapping")
    return data


def validate_required_files() -> None:
    missing = [path for path in REQUIRED_FILES if not (REPO_ROOT / path).is_file()]
    if missing:
        raise ValueError(f"Missing required files: {', '.join(missing)}")


def validate_azure_yaml() -> None:
    config = load_yaml(REPO_ROOT / "azure.yaml")
    services = config.get("services", {})
    project_service = services.get("ai-project")
    if not isinstance(project_service, dict) or project_service.get("host") != "azure.ai.project":
        raise ValueError("azure.yaml must define the ai-project service")

    agent = services.get("foundry-advisor")
    if not isinstance(agent, dict):
        raise ValueError("azure.yaml must define the foundry-advisor service")
    if agent.get("host") != "azure.ai.agent":
        raise ValueError("foundry-advisor must use host: azure.ai.agent")
    if agent.get("kind") != "hosted":
        raise ValueError("foundry-advisor must use kind: hosted")
    if agent.get("language") != "python":
        raise ValueError("foundry-advisor must declare language: python")

    project = REPO_ROOT / str(agent.get("project", ""))
    code = agent.get("codeConfiguration", {})
    if code.get("runtime") != "python_3_13":
        raise ValueError("foundry-advisor must target python_3_13")
    if code.get("dependencyResolution") != "remote_build":
        raise ValueError("foundry-advisor must use remote_build dependency resolution")

    entry_command = code.get("entryPoint")
    if (
        not isinstance(entry_command, list)
        or len(entry_command) < 2
        or entry_command[0] != "python"
    ):
        raise ValueError("foundry-advisor entryPoint must be a Python command list")
    entry_point = project / str(entry_command[-1])
    if not entry_point.is_file():
        raise ValueError(f"Agent entry point does not exist: {entry_point}")

    env = agent.get("env", {})
    if env.get("AZURE_AI_MODEL_DEPLOYMENT_NAME") != "${AZURE_AI_MODEL_DEPLOYMENT_NAME}":
        raise ValueError("foundry-advisor must map AZURE_AI_MODEL_DEPLOYMENT_NAME")

    protocols = agent.get("protocols", [])
    if not any(
        protocol.get("protocol") == "responses" and protocol.get("version") == "2.0.0"
        for protocol in protocols
        if isinstance(protocol, dict)
    ):
        raise ValueError("foundry-advisor must declare Responses protocol version 2.0.0")

    infra = config.get("infra", {})
    if infra.get("provider") != "microsoft.foundry":
        raise ValueError("azure.yaml must use the microsoft.foundry infrastructure provider")


def validate_eval_config() -> None:
    config = load_yaml(REPO_ROOT / "eval.yaml")
    dataset = config.get("dataset", {})
    local_uri = dataset.get("local_uri") if isinstance(dataset, dict) else None
    if not local_uri:
        raise ValueError("eval.yaml must define dataset.local_uri")
    dataset_path = (REPO_ROOT / local_uri).resolve()
    if not dataset_path.is_file():
        raise ValueError(f"Evaluation dataset does not exist: {dataset_path}")

    evaluators = config.get("evaluators")
    if not isinstance(evaluators, list) or not evaluators:
        raise ValueError("eval.yaml must define at least one evaluator")

    azure_config = load_yaml(REPO_ROOT / "azure.yaml")
    deployments = azure_config["services"]["ai-project"].get("deployments", [])
    deployment_names = {
        deployment.get("name")
        for deployment in deployments
        if isinstance(deployment, dict) and deployment.get("name")
    }
    eval_model = config.get("options", {}).get("eval_model")
    if eval_model not in deployment_names:
        raise ValueError("eval.yaml options.eval_model must match an azure.yaml deployment")


def validate_json_data() -> None:
    use_cases_path = REPO_ROOT / "src/foundry-advisor/use_cases.json"
    use_cases = json.loads(use_cases_path.read_text(encoding="utf-8"))
    if not isinstance(use_cases, list) or not use_cases:
        raise ValueError("use_cases.json must be a non-empty array")

    ids = [item.get("id") for item in use_cases if isinstance(item, dict)]
    if len(ids) != len(use_cases) or any(not item_id for item_id in ids):
        raise ValueError("Every use case must be an object with a non-empty id")
    if len(ids) != len(set(ids)):
        raise ValueError("use_cases.json contains duplicate ids")

    dataset_path = REPO_ROOT / "evals/seed.jsonl"
    rows = []
    for line_number, line in enumerate(dataset_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid JSON at evaluation line {line_number}") from error
        if not row.get("query") or not row.get("expected_behavior"):
            raise ValueError(f"Invalid evaluation row at line {line_number}")
        rows.append(row)
    if len(rows) < 5:
        raise ValueError("Evaluation dataset must contain at least five rows")


def parse_frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path.relative_to(REPO_ROOT)} is missing YAML frontmatter")
    _, frontmatter, _ = text.split("---", 2)
    data = yaml.safe_load(frontmatter)
    if not isinstance(data, dict):
        raise ValueError(f"{path.relative_to(REPO_ROOT)} has invalid YAML frontmatter")
    return data


def validate_copilot_customizations() -> None:
    for path in (REPO_ROOT / ".github/agents").glob("*.agent.md"):
        data = parse_frontmatter(path)
        if not data.get("description"):
            raise ValueError(f"{path.relative_to(REPO_ROOT)} requires description")

    for path in (REPO_ROOT / ".github/prompts").glob("*.prompt.md"):
        data = parse_frontmatter(path)
        if not data.get("description"):
            raise ValueError(f"{path.relative_to(REPO_ROOT)} requires description")

    for path in (REPO_ROOT / ".github/instructions").glob("*.instructions.md"):
        data = parse_frontmatter(path)
        if not data.get("applyTo"):
            raise ValueError(f"{path.relative_to(REPO_ROOT)} requires applyTo")

    skill = parse_frontmatter(
        REPO_ROOT / ".github/skills/foundry-agent-lifecycle/SKILL.md"
    )
    if not skill.get("name") or not skill.get("description"):
        raise ValueError("Foundry lifecycle skill requires name and description")


def validate_local_markdown_links() -> None:
    broken: list[str] = []
    for markdown_file in REPO_ROOT.rglob("*.md"):
        relative_path = markdown_file.relative_to(REPO_ROOT)
        if any(part in {".git", ".venv"} for part in relative_path.parts):
            continue
        text = markdown_file.read_text(encoding="utf-8")
        for match in LOCAL_LINK_PATTERN.finditer(text):
            target = match.group(1).split("#", 1)[0].strip()
            if not target or target.startswith("<"):
                continue
            resolved = (markdown_file.parent / target).resolve()
            if not resolved.exists():
                broken.append(
                    f"{relative_path} -> {match.group(1)}"
                )
    if broken:
        raise ValueError("Broken local Markdown links:\n" + "\n".join(broken))


def main() -> None:
    validate_required_files()
    validate_azure_yaml()
    validate_eval_config()
    validate_json_data()
    validate_copilot_customizations()
    validate_local_markdown_links()
    print("Repository validation passed.")


if __name__ == "__main__":
    main()
