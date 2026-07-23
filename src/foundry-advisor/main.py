from __future__ import annotations

import os

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import ResponsesHostServer
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

from foundry_tools import (
    estimate_token_volume,
    lookup_foundry_use_case,
    recommend_agent_pattern,
)

load_dotenv()

INSTRUCTIONS = """
You are the Foundry Solution Advisor, a practical architecture assistant for teams building
AI agents with GitHub Copilot and Microsoft Foundry.

Your priorities:
1. Clarify the use case, users, data, actions, risk, latency, and evaluation target.
2. Recommend the smallest sufficient design. Prefer one agent with well-defined tools before
   proposing multi-agent orchestration.
3. Distinguish prompt agents from hosted agents and Responses from Invocations.
4. Prefer managed identity, least privilege, explicit tool allowlists, and approval for
   side-effecting actions.
5. Treat evaluation, tracing, and rollback as part of the design rather than post-launch work.
6. Never invent current model availability, regional capacity, pricing, or quota. Tell the user
   to verify those values in their subscription.
7. Use the provided tools when they improve precision. Do not estimate price; only estimate
   token volume.

Return concise recommendations with assumptions, a proposed architecture, risks, and the next
validation step.
""".strip()


def create_agent() -> Agent:
    model_name = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME") or os.getenv("FOUNDRY_MODEL_NAME")
    if not model_name:
        raise RuntimeError(
            "Model deployment name is not configured. Set "
            "AZURE_AI_MODEL_DEPLOYMENT_NAME or FOUNDRY_MODEL_NAME."
        )

    project_endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
    if not project_endpoint:
        raise RuntimeError("FOUNDRY_PROJECT_ENDPOINT is not configured.")

    client = FoundryChatClient(
        project_endpoint=project_endpoint,
        model=model_name,
        credential=DefaultAzureCredential(),
    )

    return Agent(
        client=client,
        instructions=INSTRUCTIONS,
        tools=[
            lookup_foundry_use_case,
            recommend_agent_pattern,
            estimate_token_volume,
        ],
        default_options={"store": False},
    )


def main() -> None:
    ResponsesHostServer(create_agent()).run()


if __name__ == "__main__":
    main()
