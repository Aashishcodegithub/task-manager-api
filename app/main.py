# pyrefly: ignore [missing-import]
from fastapi import FastAPI
from .routers.task import router as task_router

app = FastAPI()

app.include_router(task_router)

@app.get("/")
def read_root():
    return {"message": "Task Manager API running"}
