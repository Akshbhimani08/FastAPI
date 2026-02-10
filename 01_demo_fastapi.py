from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def hello():
    return {"messege":"Hello World"}

@app.get("/about")
def about():
    return {"messege":"CampusX is the best for AI"}