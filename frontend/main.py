from fastapi import FastAPI
from typing import List, Union
from models import Product
from database import session

app = FastAPI()

@app.get("/")
def greet() -> dict:
    return {"message": "Hello, welcome to our application!"}

products = [
    Product(id=1, name="phone", description="cheap one", price=2.0, quantity=1),
    Product(id=7, name="tv", description="expensive one", price=9.8, quantity=7)
]

@app.get("/products")
def get_all_products() -> List[Product]:
    db = session()
    db.query("")
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int) -> Union[Product, dict]:
    for product in products:
        if product.id == id:
            return product
    return {"error": "product not found"}

@app.post("/product")
def add_product(product: Product) -> Product:
    products.append(product)
    return product

@app.put("/product")
def update_product(product: Product, id: int) -> Product:
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return {"Product added succesfully"}
    return {"error": "product not found"}

@app.delete("/product")
def delete_product(id: int) -> Product:
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return {"Product deleted succesfully"}
    return {"error": "product not found"}