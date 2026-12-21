
import uuid

from forgentra.agents.architect import ArchitectAgent
from forgentra.agents.product_manager import ProductManagerAgent
from forgentra.agents.planning import PlanningAgent
from forgentra.orchestration.workflow import WorkflowState
from forgentra.orchestration.state import (
    WorkflowStatus,
    transition_to
)


class Orchestrator:

    def __init__(
        self,
        product_manager: ProductManagerAgent,
        planning_agent: PlanningAgent,
        architect_agent: ArchitectAgent
    ):
        self.product_manager = product_manager
        self.planning_agent = planning_agent
        self.architect_agent = architect_agent

    def create_workflow(self, user_request: str) -> WorkflowState:

        if not user_request.strip():
            raise ValueError("User request cannot be empty.")

        return WorkflowState(
            workflow_id=str(uuid.uuid4()),
            user_request=user_request
        )

    async def run_workflow(
        self,
        workflow: WorkflowState
    ) -> WorkflowState:

        if workflow.status != WorkflowStatus.PENDING:
            raise ValueError(
                "Only pending workflows can be executed."
            )

        workflow.status = transition_to(
            workflow.status,
            WorkflowStatus.RUNNING
        )

        workflow.error = None

        try:
            # Stage 1: Generate PRD
            prd = await self.product_manager.run(
                workflow.user_request
            )

            workflow.prd = prd

            # Stage 2: Generate Development Plan
            prd_json = prd.model_dump_json(indent=2)

            development_plan = await self.planning_agent.run(
                prd_json
            )

            workflow.development_plan = development_plan

            # Stage 3: Generate Technical Architecture
            plan_json = development_plan.model_dump_json(indent=2)

            architecture = await self.architect_agent.run(
                prd_json,
                plan_json
            )

            workflow.architecture = architecture

            # Stage 4: Complete Workflow
            workflow.status = transition_to(
                workflow.status,
                WorkflowStatus.COMPLETED
            )

            return workflow

        except Exception as error:

            workflow.error = str(error)

            workflow.status = transition_to(
                workflow.status,
                WorkflowStatus.FAILED
            )

            raise
