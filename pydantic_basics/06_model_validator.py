from pydantic import BaseModel,model_validator
from typing import List,Dict,Optional

'''model validator is use where the multiple field validation like if the age is above 70 then his 
contact details should contains the emergency contact number'''

class Patient(BaseModel): #use the base model to define the ideal schema
    name:str
    age:int
    weight:float = 50.0 #can give the by-default value
    married:bool 
    allergies:Optional[List[str]] = None
    #by default every field is the required for optional field we have to write the above syntax
    #and also optional field have the by-default value None
    contact_details:Dict[str,str] 

    @model_validator(mode="after") 
    #here we does't give the field names because we are working on whole pydantic model
    @classmethod
    def validate_emergency_contact(cls,model):
        if model.age > 70 and "emergency" not in model.contact_details:
            raise ValueError("patient should have the emergency contact for age is above the 70")
        return model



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
