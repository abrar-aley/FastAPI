from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI() 

class product(BaseModel):
    name: str
    price:float
    category:str
    stock:int


@app.get("/")
def home():
    return{"messege":"Welcome to our clothing store"}

@app.post("/products")
def create_product(product:product):
    return{
        "messege":"product created successfully!",
        "product":product
    }