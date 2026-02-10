from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str
    pin:str    

class  Patient(BaseModel):
    name:str
    gender:str
    age:int
    address: Address
    #here the field is "house no. 2 , sec 66 , gurugaon , haryana , 122002 "
    #because of the many different fields in the adderess so we have to make another pydantic
    #model to use with this address so this combine structure is acting like the nested models


def insert_patient_data(patient1:Patient):
    print(patient1.name)
    print(patient1.age)
    #data insertion method 
    print("Successful ! added to the database")
    


address_dict={"city":"gurugaon","state":"haryana","pin":"122001"}
address1=Address(**address_dict)

patient_dict={"name":"nitish","gender":"male","age":35,"address":address1}
patient1=Patient(**patient_dict)

print(patient1)
insert_patient_data(patient1)
print(patient1.address.city)
print(patient1.address.state)
print(patient1.address.pin)

'''what is the benifits of doing this : '''
# Better organization of related data (e.g., vitals, address, insurance)
# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)
# Readability: Easier for developers and API consumers to understand
# Validation: Nested models are validated automatically-no extra work needed