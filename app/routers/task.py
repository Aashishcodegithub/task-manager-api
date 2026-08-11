# pyrefly: ignore [missing-import]
from fastapi import APIRouter       # A mini-app that groups related routes together (like all task routes)
# pyrefly: ignore [missing-import]
from fastapi import Depends          # Tells FastAPI to "inject" something (like DB session) into your function automatically
# pyrefly: ignore [missing-import]
from fastapi import HTTPException    # Lets you return HTTP errors (like 404 Not Found) to the client
# pyrefly: ignore [missing-import]
from fastapi import status           # Gives you named HTTP status codes (e.g., status.HTTP_201_CREATED instead of magic number 201)

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session   # Type hint that says "this parameter is a database session"
from ..database import get_db        # Your function that creates and safely closes database connections
from ..model import Task             # Your SQLAlchemy model — represents the "tasks" table in the database
from ..schemas import TaskCreate, TaskResponse  # Pydantic schemas — define what data goes in (TaskCreate) and out (TaskResponse) of the API

router = APIRouter(prefix="/tasks", tags=["tasks"])  # All routes here will start with /tasks and be grouped under "tasks" in the docs
@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new task for the authenticated user.
    
    - **Task**: The task to create
    - **DB**: Database session (provided by FastAPI)
    
    Returns the created task with its ID and default status
    """
    # 1. Create a new Task instance from the input data
    db_task = Task(
        title=task.title,            # Required field from input
        description=task.description,  # Required field from input
        status="pending",              # Default value set here
        user_id=1                      # Hardcoded for now (will be replaced with actual user ID from auth)
    )
    
    # 2. Add the new task to the database session
    db.add(db_task)
    
    # 3. Commit the transaction to save the task permanently
    db.commit()
    
    # 4. Refresh the task object to get its generated ID and other defaults
    db.refresh(db_task)
    
    # 5. Return the created task (FastAPI will automatically convert it to JSON)
    return db_task