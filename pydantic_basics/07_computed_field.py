from pydantic import BaseModel,computed_field
from typing import List,Dict,Optional

'''computed field is that uses the multple fields and after certain operation like sum,ratio,average
it will generat the other field in the run-time without explicitly giving the that field'''


class Patient(BaseModel): #use the base model to define the ideal schema
    name:str
    age:int
    weight:float #kgs 
    height:float #meters
    married:bool 
    allergies:Optional[List[str]] = None
    #by default every field is the required for optional field we have to write the above syntax
    #and also optional field have the by-default value None
    contact_details:Dict[str,str] 

    @computed_field
    @property
    # it will takes the whole pydantic model as the input #and -> describes the output datatype
    def calculated_bmi(self) -> float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi



def insert_patient_data(patient1:Patient):
    print(patient1.name)
    print(patient1.age)
    print(patient1.weight)
    print(patient1.height)
    print("BMI computed : ",patient1.calculated_bmi)
    print(patient1.married)
    print(patient1.allergies)
    print(patient1.contact_details)
    #data insertion method 
    print("\nSucceded! things added to the database")


patient_info={"name":"nitish","age":10,"weight":75.2,"height":1.7,"married":True,"allergies":["polen","dust"],
              "contact_details":{"email":"abc@gmail.com","phone":"23456667"}} #input from the patient
patient1=Patient(**patient_info) #object of the pydantic class , ** for unpack the dictionary
 
#call the function after the all pydantic validation
insert_patient_data(patient1)
