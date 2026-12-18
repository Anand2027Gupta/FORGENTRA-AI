
import json

from pydantic import ValidationError

from forgentra.agents.base import BaseAgent
from forgentra.agents.prompts import PRODUCT_MANAGER_SYSTEM_PROMPT
from forgentra.schemas.prd import PRD


class ProductManagerAgent(BaseAgent[PRD]):

    async def run(self, task: str) -> PRD:

        prompt = f"""
        {PRODUCT_MANAGER_SYSTEM_PROMPT}

        # User's Software Requirement:
        {task}
        """

        response = await self.llm.generate(prompt)

        try:
            data = json.loads(response)

        except json.JSONDecodeError as error:
            raise ValueError(
                "Product Manager Agent returned invalid JSON."
            ) from error

        try:
            return PRD.model_validate(data)

        except ValidationError as error:
            raise ValueError(
                "Product Manager Agent returned an invalid PRD."
            ) from error
