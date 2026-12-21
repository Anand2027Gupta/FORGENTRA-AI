
import json

from pydantic import ValidationError

from forgentra.agents.base import BaseAgent
from forgentra.agents.architect_prompts import (
    ARCHITECT_AGENT_SYSTEM_PROMPT
)
from forgentra.schemas.architecture import Architecture


class ArchitectAgent(BaseAgent[Architecture]):

    async def run(
        self,
        prd: str,
        development_plan: str
    ) -> Architecture:

        if not prd.strip():
            raise ValueError("PRD input cannot be empty.")

        if not development_plan.strip():
            raise ValueError(
                "Development plan input cannot be empty."
            )

        prompt = f"""
        {ARCHITECT_AGENT_SYSTEM_PROMPT}

        # Product Requirements Document:
        {prd}

        # Development Plan:
        {development_plan}
        """

        response = await self.llm.generate(prompt)

        try:
            data = json.loads(response)

        except json.JSONDecodeError as error:
            raise ValueError(
                "Architect Agent returned invalid JSON."
            ) from error

        try:
            return Architecture.model_validate(data)

        except ValidationError as error:
            raise ValueError(
                "Architect Agent returned an invalid architecture."
            ) from error

