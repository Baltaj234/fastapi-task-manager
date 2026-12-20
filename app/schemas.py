
from pydantic import BaseModel
from typing import Literal

TaskPriority = Literal["Low", "Medium", "High"]


# Information required when creating a task
class TaskCreate(BaseModel):
    title: str
    description: str = ""
    # Older browser tabs may still submit the pre-priority request shape.
    # The form itself requires an explicit selection; this keeps older clients
    # able to create tasks while assigning them a valid priority.
    priority: TaskPriority = "Medium"


# Information accepted when updating a task
class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
    priority: TaskPriority | None = None


# Information returned by our API
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    priority: TaskPriority

    class Config:
        from_attributes = True
