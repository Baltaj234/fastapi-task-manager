
from sqlalchemy import Column, Integer, String, Boolean
from .database import Base


class Task(Base):

    # Name of the database table
    __tablename__ = "tasks"

    # Unique ID for every task
    id = Column(Integer, primary_key=True, index=True)

    # Task title
    title = Column(String, nullable=False)

    # Optional description
    description = Column(String, nullable=True)

    # Priority chosen when the task is created
    priority = Column(String, nullable=False, default="Medium", server_default="Medium")

    # Whether the task is completed
    completed = Column(Boolean, default=False)
