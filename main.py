from fastapi.middleware.cors import CORSMiddleware
from fastapi import Depends, FastAPI
from typing import List, Union
from models import Product
from database import session
from sqlalchemy.orm import Session
import database_models
from database import engine
app = FastAPI()
database_models.Base.metadata.create_all(bind=engine)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],



)
products = [
    Product(id=1, name="phone", description="cheap one", price=2.0, quantity=1),
    Product(id=7, name="tv", description="expensive one", price=9.8, quantity=7),
    Product(id=10, name="laptop", description="lightweight laptop", price=499.99, quantity=5),
    Product(id=11, name="headphones", description="noise-cancelling", price=199.99, quantity=15),
    Product(id=12, name="smartwatch", description="waterproof smartwatch", price=149.99, quantity=20),
]


def init_db():
    db = session()
    count = db.query(database_models.Product)
    if(count==0):
            for product in products:
                db.add(database_models.Product(**product.model_dump()))
            db.commit()

init_db()

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def greet() -> dict:
    return {"message": "Hello, welcome to our application!"}


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()

    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int,db: Session = Depends(get_db)) -> Union[Product, dict]:
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return {"error": "product not found"}

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)) -> Product:
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products")
def update_product(product: Product, id: int, db: Session = Depends(get_db)) -> Product:
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return db_product
    else: 
        return "No product found"


@app.delete("/products")
def delete_product(id: int, db: Session = Depends(get_db)) -> Product:
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return db_product
    else:  
        return {"error": "product not found"}