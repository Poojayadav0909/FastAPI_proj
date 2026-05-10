from pydantic import BaseModel
class Address(BaseModel):
    city:str
    state:str
    pin:int

class Patient(BaseModel):
    name:str
    age:int
    gender:str
    address:Address

address_dict={'city':'gurgaon','state':'haryana','pin':65265}
address1=Address(**address_dict)
patient_dict={'name':'aaditya','age':18,'gender':'male','address':address1}
patient1=Patient(**patient_dict)
temp=patient1.model_dump(include='name')
print(temp)
print(type(temp))



