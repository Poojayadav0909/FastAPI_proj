from pydantic import BaseModel

class Address(BaseModel):
 city:str
 state:str
 pin: int

class Patient(BaseModel):
    name:str
    age:int
    gender:str
    address:Address

address_dict={'city':'gurgaon','state':'haryana','pin':7623761}
address1=Address(**address_dict)
patient_dict={'name':'aaditya','age':18, 'gender':'male','address':address1}
patient1=Patient(**patient_dict)
print(patient1)
print(patient1.name)
print(patient1.address.city)












