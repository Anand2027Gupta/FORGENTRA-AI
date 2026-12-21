import json

from pydantic import ValidationError

from forgentra.agents.base import BaseAgent
from forgentra.agents.planning_prompts import PLANNING_AGENT_SYSTEM_PROMPT
from forgentra.schemas.plan import DevelopmentPlan


class PlanningAgent(BaseAgent[DevelopmentPlan]):

    async def run(self, task: str) -> DevelopmentPlan:

        if not task.strip():
            raise ValueError("PRD input cannot be empty.")

        prompt = f"""
        {PLANNING_AGENT_SYSTEM_PROMPT}

        # Product Requirements Document:
        {task}
        """

        response = await self.llm.generate(prompt)

        try:
            data = json.loads(response)

        except json.JSONDecodeError as error:
            raise ValueError(
                "Planning Agent returned invalid JSON."
            ) from error

        try:
            return DevelopmentPlan.model_validate(data)

        except ValidationError as error:
            raise ValueError(
                "Planning Agent returned an invalid development plan."
            ) from error