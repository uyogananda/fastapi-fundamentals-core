
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="HTTP Methods and CRUD Operations")

#storing
students = {}


#Student model
class Student(BaseModel):
    name: str
    age: int
    course: str


# CREATE - POST
@app.post("/students/{student_id}")
def create_student(student_id: int, student: Student):

    if student_id in students:
        raise HTTPException(
            status_code=400,
            detail="Student already exists"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student created successfully",
        "student": students[student_id]
    }


#READ ALL - GET
@app.get("/students")
def get_students():
    return students


#READ ONE - GET
@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


#UPDATE - PUT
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
        "student": students[student_id]}


#DELETE - DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found")

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "deleted_student": deleted_student}
