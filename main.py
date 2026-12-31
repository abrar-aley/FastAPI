from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app= FastAPI() 

products= {
    1:{"name":"black T shirt", "price":1500},
    2:{"name":"Baggy jeans", "price":2000},
    3:{"name":"White sweater","price":3000}
    
}

@app.get("/products/{product_id}")
def get_product(product_id:int):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="product not found"
        )
    return products[product_id]