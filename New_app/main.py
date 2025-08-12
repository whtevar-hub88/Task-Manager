from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from pydantic import BaseModel, validator
import uvicorn

# Create FastAPI app
app = FastAPI(title="Task Manager API", description="A simple task management API")

# Add CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./tasks.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database model
class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(Boolean, default=False)

# Create database tables
Base.metadata.create_all(bind=engine)

# Pydantic models for request/response
class TaskCreate(BaseModel):
    title: str
    
    @validator('title')
    def title_must_be_at_least_3_characters(cls, v):
        if len(v) < 3:
            raise ValueError('Task title must be at least 3 characters long')
        return v

class TaskUpdate(BaseModel):
    title: str
    
    @validator('title')
    def title_must_be_at_least_3_characters(cls, v):
        if len(v) < 3:
            raise ValueError('Task title must be at least 3 characters long')
        return v

class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool
    
    class Config:
        from_attributes = True

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# API endpoints

@app.get("/tasks", response_model=list[TaskResponse], tags=["tasks"])
def get_tasks():
    """Get all tasks"""
    db = SessionLocal()
    tasks = db.query(Task).all()
    db.close()
    return tasks

@app.post("/tasks", response_model=TaskResponse, tags=["tasks"])
def create_task(task: TaskCreate):
    """Create a new task"""
    db = SessionLocal()
    db_task = Task(title=task.title)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    db.close()
    return db_task

@app.delete("/tasks/{task_id}", tags=["tasks"])
def delete_task(task_id: int):
    """Delete a task by ID"""
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        db.close()
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(task)
    db.commit()
    db.close()
    return {"message": "Task deleted successfully"}

@app.put("/tasks/{task_id}", response_model=TaskResponse, tags=["tasks"])
def update_task(task_id: int, task_update: TaskUpdate):
    """Update a task title"""
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        db.close()
        raise HTTPException(status_code=404, detail="Task not found")
    
    task.title = task_update.title
    db.commit()
    db.refresh(task)
    db.close()
    return task

@app.get("/", tags=["root"])
def read_root():
    """Welcome message"""
    return {"message": "Welcome to Task Manager API! Go to /docs for Swagger UI"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
