from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from forgentra.llm.base import LLMProvider


OutputT = TypeVar("OutputT")


class BaseAgent(ABC, Generic[OutputT]):

    def __init__(self, llm: LLMProvider):
        self.llm = llm

    @abstractmethod
    async def run(self, task: str) -> OutputT:
        pass