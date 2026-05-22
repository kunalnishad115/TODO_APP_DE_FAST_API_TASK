from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime

from database import Base

class TodoModel(Base):

    __tablename__ = "todos"

    task_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    task_name = Column(
        String,
        nullable=False
    )

    description = Column(
        String,
        nullable=False
    )

    status = Column(
        Boolean,
        default=False
    )

    created_date = Column(
        DateTime,
        default=datetime.utcnow
    )