from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator 
from typing import List,Dict,Optional,Annotated

'''here pre-Field validator like the EmailStr and the AnyUrl we can make custom also so we see that part'''


class Patient(BaseModel): #use the base model to define the ideal schema
    name: Annotated[str,Field(max_length=50)] 
    age:int
    email:EmailStr 
    ayushman_card_url:AnyUrl
    weight:Annotated[float,Field(gt=0,)] 
    married:Annotated[bool,Field(default=None)] 
    allergies:Optional[List[str]] = Field(max_length=5) 
    contact_details:Dict[str,str] 

    '''let's say now the govt. of india has given the project for the medical
      relief on the bank employees of the icici and kotak so for that we make 
      the custom email validation field'''
    
    @field_validator("email") #custom field validator no which field : email
    @classmethod # we are making inside the class so we have to attach this decorator with it 
    def email_custom_validator(cls,value):#cls is the class(self like) value is passed to the field, 
        valid_domains=["icici.com","kotak.com"]
        domain_name=value.split("@")[-1] #extracting the domain name from the input value
        if domain_name not in valid_domains:
            raise ValueError("Not a valid domain")
        return value
    
    '''by using the same thing we can transform the field as per our use'''
    @field_validator("name")
    @classmethod
    def name_transform_in_capital(cls,value):
        return value.upper()
    
    '''here in case of the type coersion the custom field validator is take the value before 
    the type coersion and after the type coersion'''

    @field_validator("age",mode="after")
    @classmethod
    def validate_age(cls,value):
        if 0<value<100:
            return value
        else:
            raise ValueError("Age should be in between 0 and 100") 


def insert_patient_data(patient1:Patient):
    print(patient1.name)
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
              "email":"abc@icici.com",
              "ayushman_card_url":"https://www.google.com",
              "married":True,
              "allergies":["polen","dust"],
              "contact_details":{"phone":"23456667"}} #input from the patient
patient1=Patient(**patient_info) #object of the pydantic class , ** for unpack the dictionary
 
#call the function after the all pydantic validation
insert_patient_data(patient1)
