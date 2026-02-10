from fastapi import FastAPI,HTTPException,Path,Query
import json

app=FastAPI()

def load_data():
    with open("patient_records.json","r") as f:
        data=json.load(f)
    
    return data

@app.get("/")
def hello():
    return {"message":"Welcome to the digitalized patient records management system"}

@app.get("/about")
def about():
    return {"message":"You are in the  digitalized patient records management system "
    ", where the work meets the ease and handy"}

@app.get("/records")
def records():
    data=load_data()
    return data

@app.get("/patient/{patient_id}") # ... means it's a required field
def view_patients(patient_id:str = Path(...,description="here give the patient id : ",example="P001 to P005")):
    data=load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail="patient not found !")

@app.get("/sort")
def sort_patients(sort_by:str = Query(...,description="sort on the basis of the height,weight or bmi"),
order:str = Query("asc",description="the order takes value asc or desc")): #Query("asc") means it is the by-default value 
    valid_fields=["height","weight","bmi"]

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"the invalid sort_by value select it from {valid_fields}")
    
    if order not in ["asc","desc"]:
        raise HTTPException(status_code=400,detail="order is not from the asc or desc")
    
    data=load_data()
    
    data_sorted=sorted(data.values(),key=lambda x : x.get(sort_by,0),reverse=False if order=="asc" else True) 
    #x.get(sort_by, 0)
    #“Give me the value for sort_by if it exists, otherwise use 0.”

    return data_sorted