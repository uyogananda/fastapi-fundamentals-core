
from fastapi import FastAPI

app = FastAPI(title="Path Operations and Parameters")


#path parameter
@app.get("/student/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id
    }


#multiple path parameters
@app.get("/student/{student_id}/course/{course}")
def student_course(student_id: int, course: str):
    return {
        "student_id": student_id,
        "course": course
    }


#query parameter
@app.get("/search")
def search_student(name: str):
    return {
        "search_name": name
    }


#multiple query parameters
@app.get("/filter")
def filter_students(
    department: str,
    year: int
):
    return {
        "department": department,
        "year": year
    }


#both path and query
@app.get("/employee/{employee_id}")
def get_employee(
    employee_id: int,
    department: str
):
    return {
        "employee_id": employee_id,
        "department": department
    }
