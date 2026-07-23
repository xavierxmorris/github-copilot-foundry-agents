import pytest
from agent_framework import Agent
from agent_framework_foundry_hosting import FoundryToolbox
from azure.identity import DefaultAzureCredential

import main


def test_create_agent_requires_model_deployment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TOOLBOX_ENDPOINT", raising=False)
    monkeypatch.delenv("TOOLBOX_NAME", raising=False)
    monkeypatch.delenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", raising=False)
    monkeypatch.setenv(
        "FOUNDRY_PROJECT_ENDPOINT",
        "https://example.services.ai.azure.com/api/projects/example",
    )

    with pytest.raises(RuntimeError, match="AZURE_AI_MODEL_DEPLOYMENT_NAME"):
        main.create_agent()


def test_create_agent_requires_project_endpoint(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TOOLBOX_ENDPOINT", raising=False)
    monkeypatch.delenv("TOOLBOX_NAME", raising=False)
    monkeypatch.delenv("FOUNDRY_PROJECT_ENDPOINT", raising=False)
    monkeypatch.setenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "test-model")

    with pytest.raises(RuntimeError, match="FOUNDRY_PROJECT_ENDPOINT"):
        main.create_agent()


def test_create_agent_constructs_without_network_call(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TOOLBOX_ENDPOINT", raising=False)
    monkeypatch.delenv("TOOLBOX_NAME", raising=False)
    monkeypatch.setenv(
        "FOUNDRY_PROJECT_ENDPOINT",
        "https://example.services.ai.azure.com/api/projects/example",
    )
    monkeypatch.setenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "test-model")

    agent = main.create_agent()
    tools = main.create_tools(DefaultAzureCredential())

    assert isinstance(agent, Agent)
    assert not main.toolbox_is_configured()
    assert not any(isinstance(tool, FoundryToolbox) for tool in tools)


def test_create_agent_adds_optional_toolbox(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(
        "FOUNDRY_PROJECT_ENDPOINT",
        "https://example.services.ai.azure.com/api/projects/example",
    )
    monkeypatch.setenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "test-model")
    monkeypatch.setenv(
        "TOOLBOX_ENDPOINT",
        "https://example.services.ai.azure.com/api/projects/example/"
        "toolboxes/engineering-knowledge/versions/1/mcp?api-version=v1",
    )
    monkeypatch.delenv("TOOLBOX_NAME", raising=False)

    agent = main.create_agent()
    tools = main.create_tools(DefaultAzureCredential())

    assert isinstance(agent, Agent)
    assert main.toolbox_is_configured()
    assert any(isinstance(tool, FoundryToolbox) for tool in tools)
