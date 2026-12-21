
from datetime import datetime, timezone

from pydantic import BaseModel, Field

from forgentra.schemas.prd import PRD
from forgentra.schemas.plan import DevelopmentPlan
from forgentra.schemas.architecture import Architecture
from forgentra.orchestration.state import WorkflowStatus


class WorkflowState(BaseModel):
    """Stores the complete execution state of a workflow."""

    workflow_id: str = Field(min_length=1)

    user_request: str = Field(min_length=1)

    status: WorkflowStatus = WorkflowStatus.PENDING

    prd: PRD | None = None

    development_plan: DevelopmentPlan | None = None

    architecture: Architecture | None = None

    error: str | None = None

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
