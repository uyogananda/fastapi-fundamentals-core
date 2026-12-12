
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Student Management API")


#storing
students = {}


# Pydantic 
class Student(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(gt=0, le=100)
    course: str
    email: str


#CREATE 
@app.post(
    "/students/{student_id}",
    status_code=status.HTTP_201_CREATED
)
def create_student(student_id: int, student: Student):

    if student_id in students:
        raise HTTPException(
            status_code=400,
            detail="Student already exists"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student created successfully",
        "data": students[student_id]
    }


#READ all students
@app.get("/students")
def get_students():
    return {
        "total_students": len(students),
        "students": students
    }


#READ single student
@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


#UPDATE student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student updated successfully",
        "data": students[student_id]
    }


#DELETE student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    deleted = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "deleted_student": deleted
    }
