from fastapi import HTTPException, status

from models.studentModel import Student


students: list[Student] = []


def create_student_controller(student: Student) -> Student:
    students.append(student)
    return student



def get_student_by_id_controller(student_id: int) -> Student:
    for student in students:
        if student.id == student_id:
            return student

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found",
    )




def update_student_controller(student_id: int, updated_student: Student) -> Student:
    for index, student in enumerate(students):
        if student.id == student_id:
            students[index] = updated_student
            return updated_student

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found",
    )


def delete_student_controller(student_id: int) -> Student:
    for index, student in enumerate(students):
        if student.id == student_id:
            return students.pop(index)

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found",
    )



def get_students_controller(course: str | None = None) -> list[Student]:
    if course is None:
        return students
    return [student for student in students if student.course == course]