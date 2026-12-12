
from fastapi import FastAPI

app=FastAPI(title="Web Architecture Simulation")


database ={
    "name": "Python Web Development",
    "version": "1.0",
    "status": "Running"}


@app.get("/")
def home():
    return{
        "message": "Welcome to Web Architecture",
        "client": "Browser",
        "server": "FastAPI Server"}


@app.get("/server")
def server_info():
    return{
        "server_name": "FastAPI",
        "server_status": "Active",
        "port": 8000}


@app.get("/database")
def get_database():
    return {
        "message": "Data retrieved from server",
        "data": database
    }

#Flow
@app.get("/architecture")
def architecture():
    return {
        "step_1": "Client sends HTTP request",
        "step_2": "Server receives request",
        "step_3": "Server processes request",
        "step_4": "Server accesses database",
        "step_5": "Server sends HTTP response"}
