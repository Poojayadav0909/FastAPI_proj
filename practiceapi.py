from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field,computed_field
import json
from typing import Annotated, Literal
app=FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(..., description='id of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='name of the patient')]
    city: Annotated[str, Field(..., description='city where patient  is living')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='age of the patient')]
    gender: Annotated[Literal['male', 'female', 'others'],Field(...,description='gender of the patient')]
    height: Annotated[float,Field(...,gt=0,description='height of the patients in meter')]
    weight: Annotated[float,Field(...,gt=0,description='weight of the patients in kg')]

    @computed_field
    @property
    def bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi<18.5:
            return'underweight'
        elif self.bmi<25:
            return'normal'
        elif self.bmi<30:
            return'normal'
        else:
            return'obese'
    
def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
        return data
    
def save_data(data):
    with open('patients.json','w')as f:
        json.dump(data,f)

@app.get('/')
def hello():
    return {'message':'Patient Management System API'}
@app.get('/about')
def about():
    return{'messge':'A fully functional API to manage patients record'}
@app.get("/view")
def view():
    data=load_data()
    return data

@app.get("/patients/{patient_id}")
def view_patient(patient_id:str= Path(...,description='enter patient id in the db',examples=['P001'])):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail='patient not found')

@app.get('/sort')
def sort_patients(sort_by:str=Query(...,description='sort on the basis of weight,height or bmi'),order:str= Query('asc',description='sort in asc or desc order')):
    valid_fields=['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'invalid field select from{valid_fields}')
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail='invalid order between asc and desc')
    data=load_data()
    sorted_order=True if order=='desc' else False
    sorted_data=sorted(data.values(),key=lambda x: x.get(sort_by,0),reverse=sorted_order)
    return sorted_data

@app.post('/create')
def create_patient(patient:Patient):
    data=load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail='patient already exists')
    data[patient.id]=patient.model_dump(exclude=['id'])

    save_data(data)
    return JSONResponse(status_code=201,content={'message':'patient created succesfully'})


