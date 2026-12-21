import asyncio
import json

from forgentra.orchestration.orchestrator import Orchestrator
from forgentra.orchestration.state import WorkflowStatus
from forgentra.schemas.prd import PRD
from forgentra.schemas.plan import DevelopmentPlan


class FakeProductManagerAgent:

    async def run(self, task: str) -> PRD:

        self.received_task = task

        return PRD(
            product_name="Job Portal",
            product_overview="A platform connecting employers and job seekers.",
            target_users=["Employers", "Job Seekers"],
            functional_requirements=["User registration"],
            non_functional_requirements=["Secure authentication"],
            acceptance_criteria=["Users can register successfully"],
            assumptions=[],
            open_questions=[]
        )


class FakePlanningAgent:

    async def run(self, task: str) -> DevelopmentPlan:

        self.received_prd = task

        return DevelopmentPlan(
            project_name="Job Portal",
            summary="Development plan for a job portal application.",
            tasks=[],
            open_questions=[]
        )

class FailingProductManagerAgent:

    async def run(self, task: str) -> PRD:

        raise RuntimeError("LLM service unavailable")


class FailingPlanningAgent:

    async def run(self, task: str) -> DevelopmentPlan:

        raise RuntimeError("Planning service unavailable")

# Test function must be outside both classes
def test_orchestrator_completes_workflow():

    product_manager = FakeProductManagerAgent()
    planning_agent = FakePlanningAgent()

    orchestrator = Orchestrator(
        product_manager=product_manager,
        planning_agent=planning_agent
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    result = asyncio.run(
        orchestrator.run_workflow(workflow)
    )

    assert result.status == WorkflowStatus.COMPLETED
    assert result.prd is not None
    assert result.development_plan is not None
    assert result.error is None

    assert product_manager.received_task == "Build a job portal"

    received_prd = json.loads(planning_agent.received_prd)

    assert received_prd["product_name"] == "Job Portal"



def test_orchestrator_marks_workflow_failed():

    product_manager = FailingProductManagerAgent()
    planning_agent = FakePlanningAgent()

    orchestrator = Orchestrator(
        product_manager=product_manager,
        planning_agent=planning_agent
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    try:
        asyncio.run(
            orchestrator.run_workflow(workflow)
        )
        assert False, "Expected RuntimeError was not raised."

    except RuntimeError as error:

        assert str(error) == "LLM service unavailable"

    assert workflow.status == WorkflowStatus.FAILED

    assert workflow.error == "LLM service unavailable"

    assert workflow.prd is None



def test_orchestrator_preserves_prd_when_planning_fails():

    product_manager = FakeProductManagerAgent()
    planning_agent = FailingPlanningAgent()

    orchestrator = Orchestrator(
        product_manager=product_manager,
        planning_agent=planning_agent
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    try:
        asyncio.run(
            orchestrator.run_workflow(workflow)
        )
        assert False, "Expected RuntimeError was not raised."

    except RuntimeError as error:
        assert str(error) == "Planning service unavailable"

    assert workflow.status == WorkflowStatus.FAILED

    assert workflow.prd is not None

    assert workflow.prd.product_name == "Job Portal"

    assert workflow.development_plan is None

    assert workflow.error == "Planning service unavailable"




def test_orchestrator_rejects_completed_workflow():

    product_manager = FakeProductManagerAgent()
    planning_agent = FakePlanningAgent()

    orchestrator = Orchestrator(
        product_manager=product_manager,
        planning_agent=planning_agent
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    workflow.status = WorkflowStatus.COMPLETED

    try:
        asyncio.run(
            orchestrator.run_workflow(workflow)
        )
        assert False, "Expected ValueError was not raised."

    except ValueError as error:
        assert str(error) == "Only pending workflows can be executed."

    assert not hasattr(product_manager, "received_task")