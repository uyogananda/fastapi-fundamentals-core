
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Student API Documentation",
    description="API documentation using Swagger and ReDoc",
    version="1.0.0",
    docs_url="/swagger",
    redoc_url="/redoc"
)


class Student(BaseModel):
    id: int
    name: str
    course: str


students = [
    {
        "id": 101,
        "name": "Arun",
        "course": "Python"
    },
    {
        "id": 102,
        "name": "Rahul",
        "course": "Java"
    }
]

#GET
@app.get(
    "/",
    tags=["Home"],
    summary="Home Page",
    description="Returns welcome message"
)
def home():
    return {
        "message": "Welcome to API Documentation"
    }


@app.get(
    "/students",
    tags=["Students"],
    summary="Get All Students",
    response_model=list[Student]
)
def get_students():
    return students


@app.get(
    "/students/{student_id}",
    tags=["Students"],
    summary="Get Student By ID"
)
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    return {
        "message": "Student not found"
    }

#POST
@app.post(
    "/students",
    tags=["Students"],
    summary="Create New Student"
)
def create_student(student: Student):
    students.append(student.model_dump())

    return {
        "message": "Student added successfully",
        "student": student
    }
