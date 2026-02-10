# think about the get & post request here some data is coming from the user or the devloper
#  and they wanted to insert in the database and the as per
#  requirement it is inserted into the databases we just see the high-level 
# example of it so we perform the data validation and the type validation 
# of the data is to be done

'''without any type/data validation'''
# def insert_patient_data(name,age):
#     print(name)
#     print(age)
#     print("inserted into the database")

# insert_patient_data("alex","20") #here the "20" is not acceptable as the field


# '''with the python simple type/data validation'''
# def insert_patient_data(name:str,age:int):
#     print(name)
#     print(age)
#     print("inserted into the database")

# insert_patient_data("alex","20") #here the "20" is not acceptable as the field
# #here the simple python type hunting is also cannot be used for the type/data validation 



'''now the pydantic framework for the type/data validation is comes into the picture'''




