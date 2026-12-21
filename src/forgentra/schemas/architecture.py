

from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator
class TechnologyChoice(BaseModel):
    """Represents one technology used in the architecture."""

    name: str = Field(min_length=1)

    category: str = Field(min_length=1)

    reason: str = Field(min_length=10)


class ArchitectureComponent(BaseModel):
    """Represents one architectural component."""

    name: str = Field(min_length=1)

    responsibility: str = Field(min_length=10)


class APIContract(BaseModel):
    """Represents an API endpoint contract."""

    endpoint: str = Field(min_length=1)

    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"]

    purpose: str = Field(min_length=10)

    request_fields: list[str] = Field(default_factory=list)

    response_fields: list[str] = Field(default_factory=list)



    @field_validator("endpoint")
    @classmethod
    def validate_endpoint(cls, value: str) -> str:

     if not value.startswith("/"):
        raise ValueError("Endpoint must start with '/'.")

     if " " in value:
        raise ValueError("Endpoint cannot contain spaces.")

     return value

class DataModel(BaseModel):
    """Represents a data entity."""

    name: str = Field(min_length=1)

    fields: list[str] = Field(default_factory=list)


class ArchitectureDecision(BaseModel):
    """Represents a technical architecture decision."""

    decision: str = Field(min_length=1)

    reason: str = Field(min_length=10)


class Architecture(BaseModel):
    """Complete technical architecture specification."""

    project_name: str = Field(min_length=1)

    architecture_overview: str = Field(min_length=10)

    technology_stack: list[TechnologyChoice] = Field(
        default_factory=list
    )

    components: list[ArchitectureComponent] = Field(
        default_factory=list
    )

    api_contracts: list[APIContract] = Field(
        default_factory=list
    )

    data_models: list[DataModel] = Field(
        default_factory=list
    )

    architecture_decisions: list[ArchitectureDecision] = Field(
        default_factory=list
    )

    assumptions: list[str] = Field(default_factory=list)

    open_questions: list[str] = Field(default_factory=list)




    @model_validator(mode="after")
    def validate_unique_api_contracts(self):

     api_signatures = [
        (api.method, api.endpoint)
        for api in self.api_contracts
     ]

     if len(api_signatures) != len(set(api_signatures)):
        raise ValueError(
            "Duplicate API contracts are not allowed."
        )

    
     return self


    @model_validator(mode="after")
    def validate_unique_names(self):

     component_names = [
        component.name.lower()
        for component in self.components
     ]

     if len(component_names) != len(set(component_names)):
        raise ValueError("Component names must be unique.")

     technology_names = [
        technology.name.lower()
        for technology in self.technology_stack
     ]

     if len(technology_names) != len(set(technology_names)):
        raise ValueError("Technology names must be unique.")

     return self