import pytest

from forgentra.orchestration.state import (
    WorkflowStatus,
    transition_to
)


def test_pending_can_transition_to_running():

    result = transition_to(
        WorkflowStatus.PENDING,
        WorkflowStatus.RUNNING
    )

    assert result == WorkflowStatus.RUNNING


def test_running_can_transition_to_completed():

    result = transition_to(
        WorkflowStatus.RUNNING,
        WorkflowStatus.COMPLETED
    )

    assert result == WorkflowStatus.COMPLETED


def test_running_can_transition_to_failed():

    result = transition_to(
        WorkflowStatus.RUNNING,
        WorkflowStatus.FAILED
    )

    assert result == WorkflowStatus.FAILED


def test_running_can_transition_to_waiting_for_approval():

    result = transition_to(
        WorkflowStatus.RUNNING,
        WorkflowStatus.WAITING_FOR_APPROVAL
    )

    assert result == WorkflowStatus.WAITING_FOR_APPROVAL


def test_completed_cannot_transition_to_running():

    with pytest.raises(ValueError):

        transition_to(
            WorkflowStatus.COMPLETED,
            WorkflowStatus.RUNNING
        )


def test_failed_cannot_transition_to_running():

    with pytest.raises(ValueError):

        transition_to(
            WorkflowStatus.FAILED,
            WorkflowStatus.RUNNING
        )


def test_waiting_for_approval_can_resume_running():

    result = transition_to(
        WorkflowStatus.WAITING_FOR_APPROVAL,
        WorkflowStatus.RUNNING
    )

    assert result == WorkflowStatus.RUNNING