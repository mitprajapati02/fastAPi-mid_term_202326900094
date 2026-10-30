from fastapi import FastAPI
from routers.studentRouter import student_router

app = FastAPI()

app.include_router(student_router)
