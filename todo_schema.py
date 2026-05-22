from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class Todo(BaseModel):

    task_name: str = Field(
        min_length=3,
        max_length=50)

    description: str

    status: Optional[bool] = False


class TodoResponse(Todo):

    task_id: int
    created_date: datetime
    class Config:
        from_attributes = True