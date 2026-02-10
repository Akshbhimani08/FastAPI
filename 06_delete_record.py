from fastapi import FastAPI,HTTPException,Path,Query
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional
from fastapi.responses import JSONResponse

import json

app=FastAPI()

def load_data():
    with open("patient_records.json","r") as f:
        data=json.load(f)
        return data
    
def save_data(data):
    with open("patient_records.json","w") as f:
        json.dump(data,f)

class Patient(BaseModel):
    pid:Annotated[str,Field(...,description="the pid is for the patient id",examples=["P001"])]
    name:Annotated[str,Field(...,description="names is refering for a perticulat patient name",examples=["Rahul"])]
    city:Annotated[str,Field(...,description="city is reffering from which city the patient belongs")]
    age:Annotated[int,Field(...,gt=0,lt=125,description="age refferes the age of the patient")]
    gender:Annotated[Literal["male","female","others"],Field(...,description="gender of the patient")]
    height:Annotated[float,Field(...,gt=0,description="height of the patient in mts")]
    weight:Annotated[float,Field(...,gt=0,description="the weight of the patient in kgs")]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 20:
            return "Underfit"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Normal"
        else:
            return "Obese"
        

class Patient2(BaseModel):
    pid:Annotated[Optional[str],Field(default=None)]
    name:Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None)]
    gender:Annotated[Optional[Literal["male","female","others"]],Field(default=None)]
    height:Annotated[Optional[float],Field(default=None,gt=0)]
    weight:Annotated[Optional[float],Field(default=None,gt=0)]

    #here we not add the bmi and the verdict computed fields because our all parameters 
    #are optional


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

@app.post("/create")
def create_patient(patient:Patient): #here in the patient will store the all data in the formate of json
    #load the existing data
    data=load_data()

    #check patient is already exist
    if patient.pid in data:
        raise HTTPException(status_code=400,detail="the given patient is already exist")
    

    #adding the fetched data
    data[patient.pid]=patient.model_dump(exclude=["pid"]) #it is a dictionary

    #now add into the data file
    save_data(data)
    
    return JSONResponse(status_code=201,content={"messege":"patient created successfully !!!"})

@app.put("/edit/{patient_id}")
def edit_data(patient_id:str,patient_data:Patient2):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail="pid does not exist")

    existing_patient_info=data[patient_id] #patient data to be updated
    requested_data_to_be_updated = patient_data.model_dump(exclude_unset=True)

    for key, value in requested_data_to_be_updated.items():
        existing_patient_info[key]=value

    #here the big question after the updation of the weight or the height the
    #bmi and verdict should be recalculated
    existing_patient_info["pid"]=patient_id
    '''here the one catch that the Patient have the pid 
    required field so we have to assign it first'''
    existing_patient_info=Patient(**existing_patient_info).model_dump(exclude="pid")
    #recalling the pydantic model if do validation 
    #and also do the recalculates computed_fields

    data[patient_id]=existing_patient_info #now we can overwrite this fields

    save_data(data)
    return JSONResponse(status_code=200,content={"Message":"The Updation is done successfully!!!"})


@app.delete("/delete/{patient_id}")
def delete_record(patient_id:str):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail="patient is not found for given pid")
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200,content={"Message":f"the patient data is removed for {patient_id}"})