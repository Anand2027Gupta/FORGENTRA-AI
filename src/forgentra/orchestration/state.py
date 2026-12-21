from enum import Enum


class WorkflowStatus(Enum):

    PENDING = "pending"

    RUNNING = "running"

    WAITING_FOR_APPROVAL = "waiting_for_approval"

    COMPLETED = "completed"

    FAILED = "failed"


ALLOWED_TRANSITIONS = {

    WorkflowStatus.PENDING: {
        WorkflowStatus.RUNNING
    },

    WorkflowStatus.RUNNING: {
        WorkflowStatus.WAITING_FOR_APPROVAL,
        WorkflowStatus.COMPLETED,
        WorkflowStatus.FAILED
    },

    WorkflowStatus.WAITING_FOR_APPROVAL: {
        WorkflowStatus.RUNNING,
        WorkflowStatus.FAILED
    },

    WorkflowStatus.COMPLETED: set(),

    WorkflowStatus.FAILED: set()
}



def transition_to(
    current_status: WorkflowStatus,
    new_status: WorkflowStatus
 ) -> WorkflowStatus:

    allowed_states = ALLOWED_TRANSITIONS[current_status]

    if new_status not in allowed_states:
        raise ValueError(
            f"Invalid workflow transition: "
            f"{current_status.name} -> {new_status.name}"
        )

    return new_status