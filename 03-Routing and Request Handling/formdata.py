# Objective: Accept HTML form data and validate mandatory, optional and numeric fields.


from fastapi import FastAPI, Form, HTTPException

app = FastAPI(title="Course Enrollment API")


@app.get("/")
def home():
    return {"message": "Welcome to Course Enrollment API"}


@app.post("/enrollments", status_code=201)
def enroll_student(
    student_name: str = Form(..., min_length=2),
    email: str = Form(...),
    course_name: str = Form(...),
    duration: int = Form(..., gt=0),
    phone: str | None = Form(default=None)
):
    # Basic email validation
    if "@" not in email or "." not in email:
        raise HTTPException(
            status_code=422,
            detail="Invalid email address"
        )

    return {
        "message": "Enrollment successful",
        "enrollment": {
            "student_name": student_name,
            "email": email,
            "course_name": course_name,
            "duration": duration,
            "phone": phone,
            "status": "Confirmed"
        }
    }

