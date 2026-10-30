from fastapi import APIRouter, Query, status

from controllers.studentController import (
    create_student_controller,
    delete_student_controller,
    get_student_by_id_controller,
    get_students_controller,
    update_student_controller,
)
from models.studentModel import Student


student_router = APIRouter(prefix="/students", tags=["students"])


@student_router.post("", response_model=Student, status_code=status.HTTP_201_CREATED)
def create_student(student: Student) -> Student:
    return create_student_controller(student)


@student_router.get("", response_model=list[Student])
def get_students(course: str | None = Query(default=None)) -> list[Student]:
    return get_students_controller(course)


@student_router.get("/{student_id}", response_model=Student)
def get_student(student_id: int) -> Student:
    return get_student_by_id_controller(student_id)


@student_router.put("/{student_id}", response_model=Student)
def update_student(student_id: int, student: Student) -> Student:
    return update_student_controller(student_id, student)


@student_router.delete("/{student_id}", response_model=Student)
def delete_student(student_id: int) -> Student:
    return delete_student_controller(student_id)
