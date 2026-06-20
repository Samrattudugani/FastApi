from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

products = []

class Product(BaseModel):
    id: int
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)

@app.get("/")
def home():
    return {"message": "Product API is running"}

@app.get("/products")
def get_products():
    return products

@app.post("/products", status_code=status.HTTP_201_CREATED)
def add_product(product: Product):
    products.append(product)
    return {"message": "Product added successfully", "product": product}

@app.put("/products/{id}")
def update_product(id: int, updated_product: Product):
    for index, product in enumerate(products):
        if product.id == id:
            products[index] = updated_product
            return {"message": "Product updated successfully", "product": updated_product}
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{id}")
def delete_product(id: int):
    for product in products:
        if product.id == id:
            products.remove(product)
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")