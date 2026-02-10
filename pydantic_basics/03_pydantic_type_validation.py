from pydantic import BaseModel
from typing import List,Dict,Optional

class Patient(BaseModel): #use the base model to define the ideal schema
    name:str
    age:int
    weight:float = 50.0 #can give the by-default value
    married:bool 
    allergies:Optional[List[str]] = None
    #by default every field is the required for optional field we have to write the above syntax
    #and also optional field have the by-default value None
    contact_details:Dict[str,str] 

def insert_patient_data(patient1:Patient):
    print(patient1.name)
    print(patient1.age)
    print(patient1.weight)
    print(patient1.married)
    print(patient1.allergies)
    print(patient1.contact_details)
    #data insertion method 
    print("\nSucceded! things added to the database")


patient_info={"name":"nitish","age":10,"weight":75.2,"married":True,"allergies":["polen","dust"],
              "contact_details":{"email":"abc@gmail.com","phone":"23456667"}} #input from the patient
patient1=Patient(**patient_info) #object of the pydantic class , ** for unpack the dictionary
 
#call the function after the all pydantic validation
insert_patient_data(patient1)
