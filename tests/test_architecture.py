
import pytest
from pydantic import ValidationError

from forgentra.schemas.architecture import Architecture


def test_architecture_creation():
    architecture = Architecture(
        project_name="Job Portal",
        architecture_overview=(
            "A web-based job portal with separate "
            "frontend and backend components."
        )
    )

    assert architecture.project_name == "Job Portal"
    assert architecture.components == []
    assert architecture.technology_stack == []
    assert architecture.api_contracts == []


def test_empty_project_name_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="",
            architecture_overview="A complete job portal architecture."
        )


def test_short_overview_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="Job Portal",
            architecture_overview="Too short"
        )


def test_missing_optional_lists_use_empty_lists():
    architecture = Architecture(
        project_name="Job Portal",
        architecture_overview=(
            "A web-based job portal architecture."
        )
    )

    assert architecture.technology_stack == []
    assert architecture.components == []
    assert architecture.api_contracts == []
    assert architecture.data_models == []
    assert architecture.architecture_decisions == []
    assert architecture.assumptions == []
    assert architecture.open_questions == []


def test_nested_objects_are_validated():
    architecture = Architecture(
        project_name="Job Portal",
        architecture_overview=(
            "A web-based job portal architecture."
        ),
        technology_stack=[
            {
                "name": "FastAPI",
                "category": "backend",
                "reason": "Provides asynchronous API development."
            }
        ]
    )

    assert architecture.technology_stack[0].name == "FastAPI"


def test_invalid_http_method_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="Job Portal",
            architecture_overview=(
                "A web-based job portal architecture."
            ),
            api_contracts=[
                {
                    "endpoint": "/api/users",
                    "method": "HELLO",
                    "purpose": "Retrieve registered users."
                }
            ]
        )


def test_endpoint_without_leading_slash_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="Job Portal",
            architecture_overview="A web-based job portal architecture.",
            api_contracts=[
                {
                    "endpoint": "api/users",
                    "method": "GET",
                    "purpose": "Retrieve registered users."
                }
            ]
        )


def test_endpoint_with_spaces_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="Job Portal",
            architecture_overview="A web-based job portal architecture.",
            api_contracts=[
                {
                    "endpoint": "/api user",
                    "method": "GET",
                    "purpose": "Retrieve registered users."
                }
            ]
        )


def test_duplicate_api_contracts_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="Job Portal",
            architecture_overview="A web-based job portal architecture.",
            api_contracts=[
                {
                    "endpoint": "/api/users",
                    "method": "GET",
                    "purpose": "Retrieve registered users."
                },
                {
                    "endpoint": "/api/users",
                    "method": "GET",
                    "purpose": "Retrieve all registered users."
                }
            ]
        )


def test_same_endpoint_different_methods_allowed():
    architecture = Architecture(
        project_name="Job Portal",
        architecture_overview="A web-based job portal architecture.",
        api_contracts=[
            {
                "endpoint": "/api/users",
                "method": "GET",
                "purpose": "Retrieve registered users."
            },
            {
                "endpoint": "/api/users",
                "method": "POST",
                "purpose": "Create a new registered user."
            }
        ]
    )

    assert len(architecture.api_contracts) == 2


def test_duplicate_component_names_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="Job Portal",
            architecture_overview="A web-based job portal architecture.",
            components=[
                {
                    "name": "Backend",
                    "responsibility": "Handles application business logic."
                },
                {
                    "name": "backend",
                    "responsibility": "Handles user authentication."
                }
            ]
        )


def test_duplicate_technology_names_rejected():
    with pytest.raises(ValidationError):
        Architecture(
            project_name="Job Portal",
            architecture_overview="A web-based job portal architecture.",
            technology_stack=[
                {
                    "name": "FastAPI",
                    "category": "backend",
                    "reason": "Provides asynchronous API development."
                },
                {
                    "name": "fastapi",
                    "category": "framework",
                    "reason": "Provides another backend API framework."
                }
            ]
        )
