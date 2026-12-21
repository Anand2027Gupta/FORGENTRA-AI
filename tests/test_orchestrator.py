
import asyncio
import json

from forgentra.orchestration.orchestrator import Orchestrator
from forgentra.orchestration.state import WorkflowStatus

from forgentra.schemas.prd import PRD
from forgentra.schemas.plan import DevelopmentPlan
from forgentra.schemas.architecture import Architecture


class FakeProductManagerAgent:

    async def run(self, task: str) -> PRD:

        self.received_task = task

        return PRD(
            product_name="Job Portal",
            product_overview=(
                "A platform connecting employers and job seekers."
            ),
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


class FakeArchitectAgent:

    async def run(
        self,
        prd: str,
        development_plan: str
    ) -> Architecture:

        self.received_prd = prd
        self.received_plan = development_plan

        return Architecture(
            project_name="Job Portal",
            architecture_overview=(
                "A web-based job portal with frontend "
                "and backend components."
            )
        )


class FailingProductManagerAgent:

    async def run(self, task: str) -> PRD:

        raise RuntimeError("LLM service unavailable")


class FailingPlanningAgent:

    async def run(self, task: str) -> DevelopmentPlan:

        raise RuntimeError("Planning service unavailable")


class FailingArchitectAgent:

    async def run(
        self,
        prd: str,
        development_plan: str
    ) -> Architecture:

        raise RuntimeError("Architecture service unavailable")


def create_orchestrator(
    product_manager=None,
    planning_agent=None,
    architect_agent=None
):

    return Orchestrator(
        product_manager=(
            product_manager or FakeProductManagerAgent()
        ),
        planning_agent=(
            planning_agent or FakePlanningAgent()
        ),
        architect_agent=(
            architect_agent or FakeArchitectAgent()
        )
    )


def test_orchestrator_completes_workflow():

    product_manager = FakeProductManagerAgent()
    planning_agent = FakePlanningAgent()
    architect_agent = FakeArchitectAgent()

    orchestrator = create_orchestrator(
        product_manager,
        planning_agent,
        architect_agent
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
    assert result.architecture is not None

    assert result.error is None

    assert product_manager.received_task == "Build a job portal"

    received_prd = json.loads(planning_agent.received_prd)

    assert received_prd["product_name"] == "Job Portal"

    architect_prd = json.loads(architect_agent.received_prd)
    architect_plan = json.loads(architect_agent.received_plan)

    assert architect_prd["product_name"] == "Job Portal"
    assert architect_plan["project_name"] == "Job Portal"


def test_orchestrator_marks_workflow_failed_when_pm_fails():

    orchestrator = create_orchestrator(
        product_manager=FailingProductManagerAgent()
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    try:
        asyncio.run(orchestrator.run_workflow(workflow))
        assert False, "Expected RuntimeError was not raised."

    except RuntimeError as error:
        assert str(error) == "LLM service unavailable"

    assert workflow.status == WorkflowStatus.FAILED
    assert workflow.error == "LLM service unavailable"

    assert workflow.prd is None
    assert workflow.development_plan is None
    assert workflow.architecture is None


def test_orchestrator_preserves_prd_when_planning_fails():

    orchestrator = create_orchestrator(
        planning_agent=FailingPlanningAgent()
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    try:
        asyncio.run(orchestrator.run_workflow(workflow))
        assert False, "Expected RuntimeError was not raised."

    except RuntimeError as error:
        assert str(error) == "Planning service unavailable"

    assert workflow.status == WorkflowStatus.FAILED

    assert workflow.prd is not None
    assert workflow.prd.product_name == "Job Portal"

    assert workflow.development_plan is None
    assert workflow.architecture is None

    assert workflow.error == "Planning service unavailable"


def test_orchestrator_preserves_previous_outputs_when_architect_fails():

    orchestrator = create_orchestrator(
        architect_agent=FailingArchitectAgent()
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    try:
        asyncio.run(orchestrator.run_workflow(workflow))
        assert False, "Expected RuntimeError was not raised."

    except RuntimeError as error:
        assert str(error) == "Architecture service unavailable"

    assert workflow.status == WorkflowStatus.FAILED

    assert workflow.prd is not None
    assert workflow.development_plan is not None

    assert workflow.architecture is None

    assert workflow.error == "Architecture service unavailable"


def test_orchestrator_rejects_completed_workflow():

    product_manager = FakeProductManagerAgent()

    orchestrator = create_orchestrator(
        product_manager=product_manager
    )

    workflow = orchestrator.create_workflow(
        "Build a job portal"
    )

    workflow.status = WorkflowStatus.COMPLETED

    try:
        asyncio.run(orchestrator.run_workflow(workflow))
        assert False, "Expected ValueError was not raised."

    except ValueError as error:
        assert str(error) == "Only pending workflows can be executed."

    assert not hasattr(product_manager, "received_task")


def test_orchestrator_creates_unique_workflow_ids():

    orchestrator = create_orchestrator()

    workflow_one = orchestrator.create_workflow(
        "Build a job portal"
    )

    workflow_two = orchestrator.create_workflow(
        "Build an ecommerce application"
    )

    assert workflow_one.workflow_id != workflow_two.workflow_id


def test_orchestrator_rejects_empty_user_request():

    orchestrator = create_orchestrator()

    try:
        orchestrator.create_workflow("   ")
        assert False, "Expected ValueError was not raised."

    except ValueError as error:
        assert str(error) == "User request cannot be empty."
