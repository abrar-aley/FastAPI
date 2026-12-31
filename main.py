from fastapi import FastAPI,status
from pydantic import BaseModel

app= FastAPI() 

class Students(BaseModel):
    name: str
    age:int
    department:str
    cgpa:float
    semester:int
    email:str | None=None

class Students_response(BaseModel):
    name:str
    department:str
    cgpa:float

@app.post("/students",response_model=Students_response,status_code=status.HTTP_100_CONTINUE)
def create_product(student:Students):
    return student