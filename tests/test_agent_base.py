
import pytest

from forgentra.agents.base import BaseAgent
from forgentra.llm.base import LLMProvider


class FakeLLMProvider(LLMProvider):

    async def generate(
        self,
        prompt: str,
        model: str | None = None
    ) -> str:
        return "Fake response"


def test_base_agent_cannot_be_instantiated():

    provider = FakeLLMProvider()

    with pytest.raises(TypeError):
        BaseAgent(llm=provider)


def test_child_agent_can_be_instantiated():

    class ExampleAgent(BaseAgent):

        async def run(self, task: str) -> str:
            return "Task completed"

    provider = FakeLLMProvider()

    agent = ExampleAgent(llm=provider)

    assert agent.llm is provider
