
from pydantic import BaseModel


# Information required when creating a task
class TaskCreate(BaseModel):
    title: str
    description: str = ""


# Information accepted when updating a task
class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None


# Information returned by our API
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool

    class Config:
        from_attributes = True
