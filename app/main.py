
from fastapi import FastAPI

from app.database import engine, Base
from app.models import user, task

from app.routers.user import router as user_router
from app.routers.task import router as task_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="To-Do Management API",
    description="A To-Do API using FastAPI and SQLAlchemy Relationships",
    version="1.0.0"
)

app.include_router(user_router)
app.include_router(task_router)


@app.get("/")
def home():
    return {"message": "To-Do Management API is running"}
