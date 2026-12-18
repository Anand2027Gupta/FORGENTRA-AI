
from pydantic import BaseModel, Field


class PRD(BaseModel):
    """Structured Product Requirements Document."""

    product_name: str = Field(
        min_length=1,
        description="Name of the software product."
    )

    product_overview: str = Field(
        min_length=10,
        description="Brief explanation of the product and its purpose."
    )

    target_users: list[str] = Field(
        default_factory=list,
        description="People who will use the product."
    )

    functional_requirements: list[str] = Field(
        default_factory=list,
        description="Features and actions the system must support."
    )

    non_functional_requirements: list[str] = Field(
        default_factory=list,
        description="Quality, security, performance and reliability requirements."
    )

    acceptance_criteria: list[str] = Field(
        default_factory=list,
        description="Conditions that must be satisfied to accept the product."
    )

    assumptions: list[str] = Field(
        default_factory=list,
        description="Assumptions made while analyzing requirements."
    )

    open_questions: list[str] = Field(
        default_factory=list,
        description="Unresolved questions requiring user clarification."
    )
