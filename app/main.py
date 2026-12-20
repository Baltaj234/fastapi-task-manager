
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from sqlalchemy import or_
from sqlalchemy.orm import Session

from . import models, schemas
from .database import engine, get_db


# Create database tables
models.Base.metadata.create_all(bind=engine)

# Add the priority column to databases created by older versions of TaskFlow.
with engine.begin() as connection:
    columns = connection.exec_driver_sql("PRAGMA table_info(tasks)").fetchall()
    if columns and not any(column[1] == "priority" for column in columns):
        connection.exec_driver_sql(
            "ALTER TABLE tasks ADD COLUMN priority VARCHAR NOT NULL DEFAULT 'Medium'"
        )


# Create the FastAPI application
app = FastAPI(
    title="Task Manager API",
    description="A beginner-friendly task management API",
    version="1.0.0"
)


# -------------------------
# API ROUTES
# -------------------------


# GET: Retrieve all tasks
@app.get("/api/tasks", response_model=list[schemas.TaskResponse])
def get_tasks(
    completed: bool | None = None,
    search: str | None = Query(default=None, max_length=200),
    db: Session = Depends(get_db)
):

    query = db.query(models.Task)

    # Filter tasks if a completion status was provided
    if completed is not None:
        query = query.filter(models.Task.completed == completed)

    # Search on the database side so the browser only receives matching tasks.
    # Escape LIKE wildcards so user input is treated as literal text.
    search_term = (search or "").strip()
    if search_term:
        escaped_term = (
            search_term.replace("\\", "\\\\")
            .replace("%", "\\%")
            .replace("_", "\\_")
        )
        pattern = f"%{escaped_term}%"
        query = query.filter(or_(
            models.Task.title.ilike(pattern, escape="\\"),
            models.Task.description.ilike(pattern, escape="\\")
        ))

    return query.order_by(models.Task.id.desc()).all()


# GET: Retrieve one task
@app.get("/api/tasks/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


# POST: Create a task
@app.post(
    "/api/tasks",
    response_model=schemas.TaskResponse,
    status_code=201
)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):

    new_task = models.Task(
        title=task.title,
        description=task.description,
        priority=task.priority
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# PUT: Update an existing task
@app.put("/api/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task_data: schemas.TaskUpdate,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    # Get only the fields the user actually supplied
    update_data = task_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task


# DELETE: Delete a task
@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}


# -------------------------
# FRONTEND
# -------------------------

# Serve our frontend files
app.mount("/", StaticFiles(directory="static", html=True), name="static")
