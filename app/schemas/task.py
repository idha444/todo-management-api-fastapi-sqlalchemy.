
from pydantic import BaseModel, ConfigDict


class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: str = "Pending"
    user_id: int


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)
