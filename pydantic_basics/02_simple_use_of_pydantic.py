from pydantic import BaseModel

class Patient(BaseModel): #use the base model to define the ideal schema
    name:str
    age:int


def insert_patient_data(patient1:Patient):
    print(patient1.name)
    print(patient1.age)
    #data insertion method 
    print("name & age is added to the database")

'''can use the same schema for every function that you want'''

def update_patient_data(patient1:Patient):
    print(patient1.name)
    print(patient1.age)
    #data insertion method 
    print("name & age is updated to the database")


patient_info={"name":"nitish","age":"ten"} #input from the patient
patient1=Patient(**patient_info) #object of the pydantic class , ** for unpack the dictionary
 
#call the function after the all pydantic validation
insert_patient_data(patient1)
update_patient_data(patient1)
