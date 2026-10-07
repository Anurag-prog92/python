# APIRouter is used to create a group of related API routes.
# Depends is used for FastAPI Dependency Injection.
from fastapi import APIRouter, Depends

# Import your controller where the business logic is written.
from src.task import controller

# Import the Pydantic schema used to validate the request body.
from src.task.dtos import TaskSchema

# Import the database dependency/function.
from src.utils.db import get_db


# Create a router for Task-related APIs.
# prefix="/tasks" means every route in this router starts with /tasks.
task_routes = APIRouter(prefix="/tasks")


# POST API
# Complete URL will be:
# POST /tasks/create
@task_routes.post("/create")
def create_task(
    body: TaskSchema,          # Request JSON is automatically converted to TaskSchema
    db = Depends(get_db)      # FastAPI automatically gets a DB session from get_db()
):
    
    # Send both the request data and database session
    # to the controller.
    return controller.create_task(body, db)

@task_routes.get("/all_tasks")
def get_all_task(db = Depends(get_db)):
  
    return controller.get_task(db)

@task_routes.get("/get_one_task/{task_id}")
def get_one_task(task_id:int , db=Depends(get_db)):
    return controller.get_one_task(task_id, db)

@task_routes.put("/update_task/{task_id}")
def update_task(body:TaskSchema, task_id:int, db=Depends(get_db) ):
    return controller.update_task(body,task_id, db)

@task_routes.delete("/delete_task/{task_id}")
def delete_task(task_id:int, db=Depends(get_db)):
    return controller.delete_task(task_id, db)