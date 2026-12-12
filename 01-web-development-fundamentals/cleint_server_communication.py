
from fastapi import FastAPI
from pydantic import BaseModel

app =FastAPI(title="Client Server Communication")


# Request body model
class User(BaseModel):
    name: str
    age: int
    city: str


# Client requests server
@app.get("/")
def home():
    return {
        "message": "Client connected to server"}


# Query parameter communication
@app.get("/search")
def search_user(name: str):
    return {
        "message": "Search request received",
        "searched_name": name}


#Throgh id
@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {"message": "User request received",
        "user_id": user_id}


@app.post("/register")
def register_user(user: User):
    return {
        "message": "User data received successfully",
        "received_data": user}


#response
@app.get("/response")
def server_response():
    return {
        "server": "FastAPI",
        "response": "Hello Client!",
        "status": "Success"
    }
