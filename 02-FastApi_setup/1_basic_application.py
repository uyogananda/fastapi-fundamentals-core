
from fastapi import FastAPI

app = FastAPI(
    title="Basic FastAPI Application",
    description="Learning basic FastAPI operations",
    version="1.0.0"
)


#home
@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI",
        "framework": "FastAPI"
    }


#about
@app.get("/about")
def about():
    return {
        "application": "Student Management System",
        "language": "Python",
        "framework": "FastAPI"
    }


# Contact 
@app.get("/contact")
def contact():
    return {
        "email": "admin@example.com",
        "phone": "9876543210"
    }


# Service route
@app.get("/services")
def services():
    return {
        "services": [
            "Web Development",
            "API Development",
            "Backend Development"
        ]
    }


# Welcome Path
@app.get("/welcome/{name}")
def welcome(name: str):
    return {
        "message": f"Welcome, {name}!"
    }
