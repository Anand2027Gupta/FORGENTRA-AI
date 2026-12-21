
import pytest

from forgentra.agents.architect import ArchitectAgent
from forgentra.agents.architect_prompts import (
    ARCHITECT_AGENT_SYSTEM_PROMPT
)


class FakeLLMProvider:

    def __init__(self, response: str):
        self.response = response
        self.last_prompt = None

    async def generate(self, prompt: str, model=None) -> str:
        self.last_prompt = prompt
        return self.response


@pytest.mark.anyio
async def test_architect_agent_returns_valid_architecture():

    fake_response = """
    {
        "project_name": "Job Portal",
        "architecture_overview": "A web-based job portal with frontend, backend and database components.",
        "technology_stack": [
            {
                "name": "FastAPI",
                "category": "backend",
                "reason": "Provides asynchronous API development."
            }
        ],
        "components": [
            {
                "name": "Backend",
                "responsibility": "Handles application business logic and API requests."
            }
        ],
        "api_contracts": [
            {
                "endpoint": "/api/users",
                "method": "GET",
                "purpose": "Retrieve registered users.",
                "request_fields": [],
                "response_fields": ["id", "name", "email"]
            }
        ],
        "data_models": [
            {
                "name": "User",
                "fields": ["id", "name", "email"]
            }
        ],
        "architecture_decisions": [
            {
                "decision": "Use FastAPI for the backend.",
                "reason": "It supports asynchronous API development."
            }
        ],
        "assumptions": [],
        "open_questions": []
    }
    """

    fake_llm = FakeLLMProvider(fake_response)

    agent = ArchitectAgent(llm=fake_llm)

    prd_input = "Build a job portal."

    development_plan_input = "1. Create database. 2. Build backend."

    architecture = await agent.run(
        prd=prd_input,
        development_plan=development_plan_input
    )

    assert architecture.project_name == "Job Portal"
    assert len(architecture.technology_stack) == 1
    assert len(architecture.components) == 1
    assert len(architecture.api_contracts) == 1
    assert architecture.data_models[0].name == "User"


@pytest.mark.anyio
async def test_architect_agent_rejects_invalid_json():

    fake_llm = FakeLLMProvider(
        '{"project_name": "Job Portal", invalid json}'
    )

    agent = ArchitectAgent(llm=fake_llm)

    with pytest.raises(
        ValueError,
        match="Architect Agent returned invalid JSON."
    ):
        await agent.run(
            prd="Build a job portal.",
            development_plan="Create database and backend."
        )


@pytest.mark.anyio
async def test_architect_agent_rejects_invalid_architecture():

    fake_response = """
    {
        "project_name": "Job Portal",
        "architecture_overview": "A web-based job portal architecture.",
        "technology_stack": [],
        "components": [],
        "api_contracts": [
            {
                "endpoint": "/api/users",
                "method": "INVALID",
                "purpose": "Retrieve registered users."
            }
        ],
        "data_models": [],
        "architecture_decisions": [],
        "assumptions": [],
        "open_questions": []
    }
    """

    fake_llm = FakeLLMProvider(fake_response)

    agent = ArchitectAgent(llm=fake_llm)

    with pytest.raises(
        ValueError,
        match="Architect Agent returned an invalid architecture."
    ):
        await agent.run(
            prd="Build a job portal.",
            development_plan="Create database and backend."
        )


@pytest.mark.anyio
async def test_architect_agent_rejects_empty_prd():

    fake_llm = FakeLLMProvider("{}")

    agent = ArchitectAgent(llm=fake_llm)

    with pytest.raises(
        ValueError,
        match="PRD input cannot be empty."
    ):
        await agent.run(
            prd="   ",
            development_plan="Create database."
        )

    assert fake_llm.last_prompt is None


@pytest.mark.anyio
async def test_architect_agent_rejects_empty_development_plan():

    fake_llm = FakeLLMProvider("{}")

    agent = ArchitectAgent(llm=fake_llm)

    with pytest.raises(
        ValueError,
        match="Development plan input cannot be empty."
    ):
        await agent.run(
            prd="Build a job portal.",
            development_plan="   "
        )

    assert fake_llm.last_prompt is None


@pytest.mark.anyio
async def test_architect_agent_includes_all_inputs_in_prompt():

    fake_response = """
    {
        "project_name": "Demo Project",
        "architecture_overview": "A simple software demonstration architecture.",
        "technology_stack": [],
        "components": [],
        "api_contracts": [],
        "data_models": [],
        "architecture_decisions": [],
        "assumptions": [],
        "open_questions": []
    }
    """

    fake_llm = FakeLLMProvider(fake_response)

    agent = ArchitectAgent(llm=fake_llm)

    prd_input = "Build a task management application."

    development_plan_input = "Create database and authentication."

    await agent.run(
        prd=prd_input,
        development_plan=development_plan_input
    )

    assert ARCHITECT_AGENT_SYSTEM_PROMPT in fake_llm.last_prompt
    assert prd_input in fake_llm.last_prompt
    assert development_plan_input in fake_llm.last_prompt
