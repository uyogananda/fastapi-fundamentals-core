# Objective: Accept JSON request bodies, read custom headers and manage cookies.


from fastapi import FastAPI, HTTPException, Header, Cookie, Response
from pydantic import BaseModel, EmailStr
from uuid import uuid4

app = FastAPI(title="Employee Registration API")

# Temporary in-memory databases
employees = {}
sessions = {}


# Pydantic request model
class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    department: str


# Response model
class EmployeeResponse(BaseModel):
    name: str
    email: EmailStr
    department: str
    header_department: str | None = None


# 1. Register employee
@app.post("/employees", response_model=EmployeeResponse, status_code=201)
def register_employee(
    employee: EmployeeCreate,
    x_department: str | None = Header(default=None)
):
    if employee.email in employees:
        raise HTTPException(
            status_code=409,
            detail="Employee already registered"
        )

    employees[employee.email] = employee.model_dump()

    return {
        **employee.model_dump(),
        "header_department": x_department
    }


# 2. Login and set cookie
@app.post("/login")
def login(email: EmailStr, response: Response):
    if str(email) not in employees:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    token = str(uuid4())
    sessions[token] = str(email)

    response.set_cookie(
        key="session_token",
        value=token,
        httponly=True,
        samesite="lax"
    )

    return {"message": "Login successful"}


# 3. Read cookie and display profile
@app.get("/profile")
def get_profile(
    session_token: str | None = Cookie(default=None)
):
    if not session_token or session_token not in sessions:
        raise HTTPException(
            status_code=401,
            detail="Please login first"
        )

    email = sessions[session_token]

    return {
        "message": "Profile retrieved successfully",
        "employee": employees[email]
    }


# 4. Logout and delete cookie
@app.post("/logout")
def logout(
    response: Response,
    session_token: str | None = Cookie(default=None)
):
    if session_token:
        sessions.pop(session_token, None)

    response.delete_cookie("session_token")

    return {"message": "Logout successful"}
