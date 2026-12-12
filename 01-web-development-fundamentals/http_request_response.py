
from fastapi import FastAPI, Response

app=FastAPI(title="HTTP Request Response Simulator")


# Basic HTTP request and response
@app.get("/")
def home():
    return{
        "request": "GET /",
        "response": "Welcome to HTTP Simulation",
        "status_code": 200}


# Success response
@app.get("/success")
def success():
    return Response(
        content="Request Successful",
        status_code=200,
        media_type="text/plain")


# Create response
@app.post("/created")
def created():
    return Response(
        content="Resource Created Successfully",
        status_code=201,
        media_type="text/plain")


# Notfound response
@app.get("/not-found")
def not_found():
    return Response(
        content="Resource Not Found",
        status_code=404,
        media_type="text/plain")


#status codes
@app.get("/status-codes")
def status_codes():
    return{
        "200": "OK",
        "201": "Created",
        "400": "Bad Request",
        "401": "Unauthorized",
        "403": "Forbidden",
        "404": "Not Found",
        "500": "Internal Server Error"}
