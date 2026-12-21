import pytest
from forgentra.schemas.architecture import Architecture
from pydantic import ValidationError

from forgentra.orchestration.workflow import WorkflowState
from forgentra.orchestration.state import WorkflowStatus


def test_workflow_state_creation():

    workflow = WorkflowState(
        workflow_id="wf-001",
        user_request="Build a job portal"
    )

    assert workflow.workflow_id == "wf-001"
    assert workflow.status == WorkflowStatus.PENDING
    assert workflow.prd is None
    assert workflow.development_plan is None
    assert workflow.error is None


def test_workflow_id_cannot_be_empty():

    with pytest.raises(ValidationError):

        WorkflowState(
            workflow_id="",
            user_request="Build a job portal"
        )


def test_user_request_cannot_be_empty():

    with pytest.raises(ValidationError):

        WorkflowState(
            workflow_id="wf-001",
            user_request=""
        )


def test_invalid_workflow_status_rejected():

    with pytest.raises(ValidationError):

        WorkflowState(
            workflow_id="wf-001",
            user_request="Build a job portal",
            status="INVALID"
        )


def test_workflow_timestamp_is_timezone_aware():

    workflow = WorkflowState(
        workflow_id="wf-001",
        user_request="Build a job portal"
    )

    assert workflow.created_at.tzinfo is not None


def test_workflow_can_store_prd_and_development_plan():

    from forgentra.schemas.prd import PRD
    from forgentra.schemas.plan import DevelopmentPlan

    prd = PRD(
        product_name="Job Portal",
        product_overview="A platform connecting employers and candidates."
    )

    plan = DevelopmentPlan(
        project_name="Job Portal",
        summary="Build a job portal platform for employers and candidates."
    )

    workflow = WorkflowState(
        workflow_id="wf-001",
        user_request="Build a job portal",
        prd=prd,
        development_plan=plan
    )

    assert workflow.prd == prd
    assert workflow.development_plan == plan



def test_workflow_can_store_architecture():

    architecture = Architecture(
        project_name="Job Portal",
        architecture_overview=(
            "A web-based job portal with frontend "
            "and backend components."
        )
    )

    workflow = WorkflowState(
        workflow_id="wf-001",
        user_request="Build a job portal",
        architecture=architecture
    )

    assert workflow.architecture == architecture
    assert isinstance(workflow.architecture, Architecture)


def test_workflow_architecture_defaults_to_none():

    workflow = WorkflowState(
        workflow_id="wf-001",
        user_request="Build a job portal"
    )

    assert workflow.architecture is None
