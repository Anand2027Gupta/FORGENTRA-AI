
from abc import ABC, abstractmethod

from forgentra.llm.base import LLMProvider


class BaseAgent(ABC):

    def __init__(self, llm: LLMProvider):
        self.llm = llm

    @abstractmethod
    async def run(self, task: str) -> str:
        pass
