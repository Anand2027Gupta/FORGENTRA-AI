
from typing import Literal

from pydantic import BaseModel, Field, model_validator


def _has_cycle(graph: dict[str, list[str]]) -> bool:
    """Detect circular dependencies using DFS."""

    # 0 = Unvisited, 1 = Visiting, 2 = Visited
    state = {task: 0 for task in graph}

    def dfs(task: str) -> bool:

        state[task] = 1

        for dependency in graph[task]:

            if state[dependency] == 1:
                return True

            if state[dependency] == 0:
                if dfs(dependency):
                    return True

        state[task] = 2

        return False

    for task in graph:

        if state[task] == 0:
            if dfs(task):
                return True

    return False


class DevelopmentTask(BaseModel):
    """Represents one development task."""

    task_id: str = Field(min_length=1)

    title: str = Field(min_length=1)

    description: str = Field(min_length=10)

    priority: Literal["low", "medium", "high"]

    dependencies: list[str] = Field(default_factory=list)

    expected_output: str = Field(min_length=1)


class DevelopmentPlan(BaseModel):
    """Represents the complete software development plan."""

    project_name: str = Field(min_length=1)

    summary: str = Field(min_length=10)

    tasks: list[DevelopmentTask] = Field(default_factory=list)

    open_questions: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_unique_task_ids(self):

        task_ids = [task.task_id for task in self.tasks]

        if len(task_ids) != len(set(task_ids)):
            raise ValueError("Task IDs must be unique.")

        return self

    @model_validator(mode="after")
    def validate_dependencies(self):

        task_ids = {task.task_id for task in self.tasks}

        for task in self.tasks:
            for dependency in task.dependencies:

                if dependency not in task_ids:
                    raise ValueError(
                        f"Task {task.task_id} depends on "
                        f"unknown task {dependency}."
                    )

        return self

    @model_validator(mode="after")
    def validate_no_cycles(self):

        graph = {
            task.task_id: task.dependencies
            for task in self.tasks
        }

        if _has_cycle(graph):
            raise ValueError(
                "Circular dependency detected in development plan."
            )

        return self
