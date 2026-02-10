from pydantic import BaseModel,EmailStr,AnyUrl,Field #field for the data validation
from typing import List,Dict,Optional,Annotated
#by using the annotated we can attech the meta-data(title,description,examples) in the filed 

class Patient(BaseModel): #use the base model to define the ideal schema
    name: Annotated[str,Field(max_length=50,title="Name of the patient1",
                        description="give the name of the patient in less than the 50 characters",
                        examples=["Nitish","Amit"])] #maximum character bound
    age:int
    email:EmailStr #pydantic inbuilt data validator
    ayushman_card_url:AnyUrl
    weight:Annotated[float,Field(gt=0,lt=120,strict=True)] #+ve value only
    '''here the pydantic is "75.5" can convert 75.5(this process is type coersion) so for to not use this type of shit 
    here one parameter is there called the strict'''
    married:Annotated[bool,Field(default=None)] #default value inside the Field
    allergies:Optional[List[str]] = Field(max_length=5) #can give upto the 5 element in the list
   
    contact_details:Dict[str,str] 

def insert_patient_data(patient1:Patient):
    print(patient1.name,patient1.name.title)
    print(patient1.age)
    print(patient1.email)
    print(patient1.ayushman_card_url)
    print(patient1.weight)
    print(patient1.married)
    print(patient1.allergies)
    print(patient1.contact_details)
    #data insertion method 
    print("\nSucceded! things added to the database")


patient_info={"name":"nitish",
              "age":10,
              "weight":75.2,
              "email":"abc@gmail.com",
              "ayushman_card_url":"https://www.google.com",
              "married":True,
              "allergies":["polen","dust"],
              "contact_details":{"phone":"23456667"}} #input from the patient
patient1=Patient(**patient_info) #object of the pydantic class , ** for unpack the dictionary
 
#call the function after the all pydantic validation
insert_patient_data(patient1)
