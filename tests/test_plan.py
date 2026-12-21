import pytest

from pydantic import ValidationError
from forgentra.schemas.plan import DevelopmentTask, DevelopmentPlan


def test_valid_development_task():

    task = DevelopmentTask(
        task_id="T1",
        title="Database Setup",
        description="Configure the project database.",
        priority="high",
        expected_output="Database schema"
    )

    assert task.task_id == "T1"
    assert task.priority == "high"
    assert task.dependencies == []


def test_invalid_task_priority():

    with pytest.raises(ValidationError):

        DevelopmentTask(
            task_id="T1",
            title="Database Setup",
            description="Configure the project database.",
            priority="urgent",
            expected_output="Database schema"
        )

def test_valid_development_plan():

    plan = DevelopmentPlan(
        project_name="E-Commerce Platform",
        summary="An online platform for buying and selling products.",
        tasks=[
            DevelopmentTask(
                task_id="T1",
                title="Database Setup",
                description="Configure the project database.",
                priority="high",
                expected_output="Database schema"
            ),
            DevelopmentTask(
                task_id="T2",
                title="Authentication",
                description="Implement user authentication.",
                priority="medium",
                dependencies=["T1"],
                expected_output="Authentication module"
            )
        ]
    )

    assert plan.project_name == "E-Commerce Platform"
    assert len(plan.tasks) == 2
    assert plan.tasks[1].dependencies == ["T1"]
    assert plan.open_questions == []



def test_duplicate_task_ids():

    with pytest.raises(ValidationError):

        DevelopmentPlan(
            project_name="E-Commerce Platform",
            summary="An online platform for buying and selling products.",
            tasks=[
                DevelopmentTask(
                    task_id="T1",
                    title="Database Setup",
                    description="Configure the project database.",
                    priority="high",
                    expected_output="Database schema"
                ),
                DevelopmentTask(
                    task_id="T1",
                    title="Authentication",
                    description="Implement user authentication.",
                    priority="medium",
                    expected_output="Authentication module"
                )
            ]
        )

def test_unknown_dependency():

    with pytest.raises(ValidationError):

        DevelopmentPlan(
            project_name="E-Commerce Platform",
            summary="An online platform for buying and selling products.",
            tasks=[
                DevelopmentTask(
                    task_id="T1",
                    title="Database Setup",
                    description="Configure the project database.",
                    priority="high",
                    expected_output="Database schema"
                ),
                DevelopmentTask(
                    task_id="T2",
                    title="Authentication",
                    description="Implement user authentication.",
                    priority="medium",
                    dependencies=["T99"],
                    expected_output="Authentication module"
                )
            ]
        )

def test_circular_dependencies():

    with pytest.raises(ValidationError):

        DevelopmentPlan(
            project_name="E-Commerce Platform",
            summary="An online platform for buying and selling products.",
            tasks=[
                DevelopmentTask(
                    task_id="T1",
                    title="Database Setup",
                    description="Configure the project database.",
                    priority="high",
                    dependencies=["T2"],
                    expected_output="Database schema"
                ),
                DevelopmentTask(
                    task_id="T2",
                    title="Authentication",
                    description="Implement user authentication.",
                    priority="medium",
                    dependencies=["T3"],
                    expected_output="Authentication module"
                ),
                DevelopmentTask(
                    task_id="T3",
                    title="User Dashboard",
                    description="Create the user dashboard.",
                    priority="low",
                    dependencies=["T1"],
                    expected_output="Dashboard interface"
                )
            ]
        )

def test_self_dependency():

    with pytest.raises(ValidationError):

        DevelopmentPlan(
            project_name="E-Commerce Platform",
            summary="An online platform for buying and selling products.",
            tasks=[
                DevelopmentTask(
                    task_id="T1",
                    title="Database Setup",
                    description="Configure the project database.",
                    priority="high",
                    dependencies=["T1"],
                    expected_output="Database schema"
                )
            ]
        )

def test_empty_development_plan():

    plan = DevelopmentPlan(
        project_name="New Software Project",
        summary="A software project awaiting detailed requirements."
    )

    assert plan.tasks == []
    assert plan.open_questions == []