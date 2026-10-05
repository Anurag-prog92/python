from fastapi import FastAPI
from src.task.model import TaskModel
from src.utils.db import Base, engine

Base.metadata.create_all(engine)

app = FastAPI(
    title="This is my task management Application"
)
