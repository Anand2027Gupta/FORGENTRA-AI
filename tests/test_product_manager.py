import asyncio
import pytest
from forgentra.agents.product_manager import ProductManagerAgent
from forgentra.llm.base import LLMProvider


class FakeLLMProvider(LLMProvider):

    def __init__(self, response: str):
        self.response = response
        self.last_prompt = None

    async def generate(
        self,
        prompt: str,
        model: str | None = None
    ) -> str:

        self.last_prompt = prompt
        return self.response


def test_product_manager_returns_valid_prd():

    response = """
    {
        "product_name": "Task Manager",
        "product_overview": "A platform to manage daily tasks.",
        "target_users": ["Students"],
        "functional_requirements": ["Create tasks"],
        "non_functional_requirements": ["Secure application"],
        "acceptance_criteria": ["Users can create tasks."],
        "assumptions": [],
        "open_questions": []
    }
    """

    provider = FakeLLMProvider(response)

    agent = ProductManagerAgent(llm=provider)

    prd = asyncio.run(
        agent.run("Build a task management application.")
    )

    assert prd.product_name == "Task Manager"
    assert isinstance(prd.target_users, list)
    assert "Build a task management application." in provider.last_prompt


def test_product_manager_rejects_invalid_json():

    provider = FakeLLMProvider(
        '{"product_name": "Task Manager"'
    )

    agent = ProductManagerAgent(llm=provider)

    with pytest.raises(
        ValueError,
        match="returned invalid JSON"
    ):
        asyncio.run(
            agent.run("Build a task management application.")
        )


def test_product_manager_rejects_invalid_prd():

    response = """
    {
        "product_overview": "A task management platform.",
        "target_users": ["Students"],
        "functional_requirements": [],
        "non_functional_requirements": ["Secure"],
        "acceptance_criteria": ["Users can create tasks."]
    }
    """

    provider = FakeLLMProvider(response)
    agent = ProductManagerAgent(llm=provider)

    with pytest.raises(
        ValueError,
        match="returned an invalid PRD"
    ):
        asyncio.run(
            agent.run("Build a task management application.")
        )

    

def test_product_manager_includes_system_prompt():

    provider = FakeLLMProvider("{}")

    agent = ProductManagerAgent(llm=provider)

    with pytest.raises(ValueError):
        asyncio.run(
            agent.run("Build an e-commerce website.")
        )

    assert "Product Manager Agent" in provider.last_prompt
    assert "Build an e-commerce website." in provider.last_prompt
    assert "open_questions" in provider.last_prompt