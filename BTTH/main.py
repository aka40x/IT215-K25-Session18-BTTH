from fastapi import FastAPI

from database import Base, engine
from models import department, student, course, enrollment
from routers import student as student_router
from routers import enrollment as enrollment_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(student_router.router)
app.include_router(enrollment_router.router)
