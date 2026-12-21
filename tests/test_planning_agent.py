import pytest

from forgentra.agents.planning import PlanningAgent


class FakeLLMProvider:

    def __init__(self, response: str):
        self.response = response
        self.last_prompt = None

    async def generate(self, prompt: str, model=None) -> str:
        self.last_prompt = prompt
        return self.response


@pytest.mark.anyio
async def test_planning_agent_returns_valid_plan():

    fake_response = """
    {
        "project_name": "E-Commerce Platform",
        "summary": "An online platform for buying and selling products.",
        "tasks": [
            {
                "task_id": "T1",
                "title": "Database Setup",
                "description": "Configure the project database.",
                "priority": "high",
                "dependencies": [],
                "expected_output": "Database schema"
            },
            {
                "task_id": "T2",
                "title": "Authentication",
                "description": "Implement user authentication.",
                "priority": "medium",
                "dependencies": ["T1"],
                "expected_output": "Authentication module"
            }
        ],
        "open_questions": []
    }
    """

    fake_llm = FakeLLMProvider(fake_response)

    agent = PlanningAgent(llm=fake_llm)

    prd_input = """
    Product: E-Commerce Platform
    Requirements:
    - Users should be able to register and log in.
    - The application needs a database.
    """

    plan = await agent.run(prd_input)

    assert plan.project_name == "E-Commerce Platform"
    assert len(plan.tasks) == 2
    assert plan.tasks[1].dependencies == ["T1"]
    assert plan.open_questions == []


@pytest.mark.anyio
async def test_planning_agent_rejects_invalid_json():

    fake_llm = FakeLLMProvider(
        '{"project_name": "E-Commerce", invalid json}'
    )

    agent = PlanningAgent(llm=fake_llm)

    with pytest.raises(
        ValueError,
        match="Planning Agent returned invalid JSON."
    ):
        await agent.run("Build an E-Commerce Platform")




@pytest.mark.anyio
async def test_planning_agent_rejects_invalid_plan():

    fake_response = """
    {
        "project_name": "E-Commerce Platform",
        "summary": "An online platform for buying and selling products.",
        "tasks": [
            {
                "task_id": "T1",
                "title": "Database Setup",
                "description": "Configure the project database.",
                "priority": "urgent",
                "dependencies": [],
                "expected_output": "Database schema"
            }
        ],
        "open_questions": []
    }
    """

    fake_llm = FakeLLMProvider(fake_response)

    agent = PlanningAgent(llm=fake_llm)

    with pytest.raises(
        ValueError,
        match="Planning Agent returned an invalid development plan."
    ):
        await agent.run("Build an E-Commerce Platform")



@pytest.mark.anyio
async def test_planning_agent_rejects_empty_input():

    fake_llm = FakeLLMProvider("{}")

    agent = PlanningAgent(llm=fake_llm)

    with pytest.raises(
        ValueError,
        match="PRD input cannot be empty."
    ):
        await agent.run("   ")

    assert fake_llm.last_prompt is None




@pytest.mark.anyio
async def test_planning_agent_includes_system_prompt_and_prd():

    from forgentra.agents.planning_prompts import (
        PLANNING_AGENT_SYSTEM_PROMPT
    )

    fake_response = """
    {
        "project_name": "Demo Project",
        "summary": "A simple software demonstration project.",
        "tasks": [],
        "open_questions": []
    }
    """

    fake_llm = FakeLLMProvider(fake_response)

    agent = PlanningAgent(llm=fake_llm)

    prd_input = "Build a task management application."

    await agent.run(prd_input)

    assert PLANNING_AGENT_SYSTEM_PROMPT in fake_llm.last_prompt
    assert prd_input in fake_llm.last_prompt