from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
from app.config import load_settings
from app.repository import TaskRepository
from app.service import TaskService

settings = load_settings()
repository = TaskRepository(settings.database_path)
service = TaskService(repository)
app = FastAPI(title="Intermediate Week 11 Task Service")

class TaskInput(BaseModel):
    title: str = Field(min_length=1, max_length=120)

def require_api_key(x_api_key):
    if not settings.api_key or x_api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")

@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.environment}

@app.post("/tasks", status_code=201)
def create_task(payload: TaskInput, x_api_key: str = Header(default="")):
    require_api_key(x_api_key)
    try:
        return service.create_task(payload.title)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))

@app.get("/tasks")
def list_tasks(x_api_key: str = Header(default="")):
    require_api_key(x_api_key)
    return repository.list_all()

@app.get("/tasks/{task_id}")
def get_task(task_id: int, x_api_key: str = Header(default="")):
    require_api_key(x_api_key)
    task = service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks/{task_id}/complete")
def complete_task(task_id: int, x_api_key: str = Header(default="")):
    require_api_key(x_api_key)
    if not service.complete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return service.get_task(task_id)
