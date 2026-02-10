from pydantic import BaseModel

'''here we can export the model that can use later on'''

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

temp=patient1.model_dump()
print(temp)
print(type(temp)) #it will be exported as the dictionary

temp2=patient1.model_dump_json()
print(temp2)
print(type(temp2)) #it will be exported as the json(python receives as the string)

temp3=patient1.model_dump(include=["name"]) #we can export the seperate field
print(temp3)
print(type(temp3))

temp4=patient1.model_dump(exclude=["name"]) #we can export the seperate field
print(temp4)
print(type(temp4))

temp5=patient1.model_dump(exclude_unset=True) #je default values lidhi hoy e j field 
#nahi ave baki badhi field avse