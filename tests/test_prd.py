from forgentra.schemas.prd import PRD

import pytest
from pydantic import ValidationError
def test_valid_prd_can_be_created():

    prd = PRD(
        product_name="Task Manager",
        product_overview="A platform to manage daily tasks.",
        target_users=["Students", "Professionals"],
        functional_requirements=[
            "Users can create tasks.",
            "Users can delete tasks."
        ],
        non_functional_requirements=[
            "The application must be secure."
        ],
        acceptance_criteria=[
            "Users can successfully create a task."
        ]
    )

    assert prd.product_name == "Task Manager"
    assert len(prd.functional_requirements) == 2




def test_prd_rejects_missing_required_field():

    with pytest.raises(ValidationError):
        PRD(
            product_overview="A platform to manage daily tasks.",
            target_users=[],
            functional_requirements=[],
            non_functional_requirements=[],
            acceptance_criteria=[]
        )



def test_prd_allows_empty_functional_requirements():

    prd = PRD(
        product_name="Task Manager",
        product_overview="A platform to manage daily tasks.",
        target_users=[],
        functional_requirements=[],
        non_functional_requirements=[],
        acceptance_criteria=[]
    )

    assert prd.functional_requirements == []

def test_prd_optional_lists_have_empty_defaults():

    prd = PRD(
        product_name="Task Manager",
        product_overview="A platform to manage daily tasks.",
        target_users=["Students"],
        functional_requirements=["Create tasks"],
        non_functional_requirements=["Secure application"],
        acceptance_criteria=["Users can create tasks."]
    )

    assert prd.assumptions == []
    assert prd.open_questions == []




def test_prd_rejects_short_product_overview():

    with pytest.raises(ValidationError):
        PRD(
            product_name="Task Manager",
            product_overview="Short",
            target_users=["Students"],
            functional_requirements=["Create tasks"],
            non_functional_requirements=["Secure application"],
            acceptance_criteria=["Users can create tasks."]
        )