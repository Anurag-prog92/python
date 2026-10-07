# Pydantic schema for validating the request body
from src.task.dtos import TaskSchema

# SQLAlchemy Session type
from sqlalchemy.orm import Session

# SQLAlchemy model representing the tasks table
from src.task.model import TaskModel

from fastapi import HTTPException
def create_task(body: TaskSchema, db: Session):

    # Convert Pydantic object into a Python dictionary
    data = body.model_dump()

    # Create a new SQLAlchemy TaskModel object
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"]
    )

    # Add the new task to the database session
    db.add(new_task)

    # Save/commit the changes to the database
    db.commit()

    # Refresh the object so generated values like `id`
    # are available in new_task
    db.refresh(new_task)

    # Return response
    return {
        "status": "Task Created Successfully",
        "data": new_task
    }
def get_task(db:Session):
    tasks=db.query(TaskModel).all()
    return {"status":"All Tasks", "data":tasks}

def get_one_task(task_id:int ,db:Session):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task Id is InCorrect")
             
    return{
        "status":"Task Fetched Successfully ", "data":one_task
    }

def update_task( body:TaskSchema,task_id:int, db:Session):
       one_task=db.query(TaskModel).get(task_id)
       if not one_task:
            raise HTTPException(404, detail="Task Id is InCorrect")
       
       body=body.model_dump()
       for field ,value, in body.items():
                 setattr(one_task,field ,value)
    #    one_task.title=body.title
    #    one_task.description=body.description
    #    one_task.is_completed=body.is_completed

       db.add(one_task)
       db.commit()
       db.refresh(one_task)
       return{"status":"Task Updated Successfully", "data":one_task}


def delete_task(task_id:int, db:Session):
     
          one_task=db.query(TaskModel).get(task_id)
          if not one_task:
                raise HTTPException(404,detail="Task Id  is Incorrect")

          db.delete(one_task)
          db.commit()
          return {"status":"Task Deleted Successfully "}
     