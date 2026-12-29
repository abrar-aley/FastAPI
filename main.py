from fastapi import FastAPI

app= FastAPI()

@app.get("/")
def home():
    return{"messege":"Welcome to our clothing store"}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    return{
        "product_id": product_id,
        "name":"Black T-Shirt",
        "price":1500
    }

@app.get("/products")
def get_products(category: str, limit: int=10):
    return{
        "category":category,
        "limit": limit,
        "messege": "Products retrived successfully"
    }