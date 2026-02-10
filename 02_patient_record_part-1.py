from fastapi import FastAPI
import json

app=FastAPI()

def load_data():
    with open("patient_records.json","r") as f:
        data=json.load(f)
    
    return data

@app.get("/")
def hello():
    return {"messege":"Welcome to the digitalized patient records management system"}

@app.get("/about")
def about():
    return {"messege":"You are in the  digitalized patient records management system "
    ", where the work meets the ease and handy"}

@app.get("/records")
def records():
    data=load_data()
    return data

