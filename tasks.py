from fastapi import APIRouter
from models import Task, TaskCreate, TaskUpdate

tasks_db = []
next_id = 1


router = APIRouter(prefix="/tasks", tags=["tasks"])
@router.get("/")
async def get_tasks():
    return tasks_db

@router.get("/{task_id}")
async def get_task(task_id: int):
    for task in tasks_db:
        if task.id == task_id:
            return task
    return {"error": "Task not found"}

@router.post("/")
async def create_task(task_data: TaskCreate):
    global next_id
    new_task = Task(
        id=next_id,
        title=task_data.title,
        description=task_data.description,
        completed=False
    )
    tasks_db.append(new_task)
    next_id += 1
    return new_task

@router.put("/{task_id}")
async def update_task(task_id: int, task_update: TaskUpdate):
    for task in tasks_db:
        if task.id == task_id:
            if task_update.title is not None:
                task.title = task_update.title
            if task_update.description is not None:
                task.description = task_update.description
            if task_update.completed is not None:
                task.completed = task_update.completed
            return task
    return {"error": "Task not found"}

@router.delete("/{task_id}")
async def delete_task(task_id: int):
    global tasks_db
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            del tasks_db[i]
            return {"message": f"Task {task_id} deleted"}
    return {"error": "Task not found"}