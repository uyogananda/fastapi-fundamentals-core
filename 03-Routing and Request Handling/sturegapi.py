
#Objective: Retrieve student information using path parameters, query parameters, mandatory parameters and optional parameters.


from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(title="Student Information API")

# Sample student database
students = {
    101: {
        "student_id": 101,
        "name": "Ravi",
        "branch": "CSM",
        "year": 3,
        "email": "ravi@example.com"
    },
    102: {
        "student_id": 102,
        "name": "Priya",
        "branch": "CSE",
        "year": 2,
        "email": "priya@example.com"
    },
    103: {
        "student_id": 103,
        "name": "Arjun",
        "branch": "ECE",
        "year": 4,
        "email": "arjun@example.com"
    }
}


@app.get("/")
def home():
    return {"message": "Welcome to Student API"}


@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    branch: str | None = Query(default=None),
    year: int | None = Query(default=None, ge=1, le=4)
):
    # Check whether student exists
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student = students[student_id]

    # Apply optional filters
    if branch and student["branch"].lower() != branch.lower():
        raise HTTPException(
            status_code=404,
            detail="Student does not belong to this branch"
        )

    if year is not None and student["year"] != year:
        raise HTTPException(
            status_code=404,
            detail="Student does not belong to this year"
        )

    return {
        "message": "Student found successfully",
        "student": student
    }
