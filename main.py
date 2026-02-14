from itertools import product
from fastapi import FastAPI
from pydantic import BaseModel
from models import Product
from database import session, engine
import database_models

app = FastAPI()

# conect to database and create tables
database_models.Base.metadata.create_all(bind=engine)

from database import session
import database_models

# defined list of products
products = [
    {"id": 1, "name": "Laptop", "description": "High performance laptop", "price": 999.99, "quantity": 5},
    {"id": 2, "name": "Mouse", "description": "Wireless mouse", "price": 29.99, "quantity": 20},
    {"id": 3, "name": "Keyboard", "description": "Mechanical keyboard", "price": 89.99, "quantity": 15},
    {"id": 4, "name": "Monitor", "description": "27 inch 4K monitor", "price": 399.99, "quantity": 8},
]

def upload():
    db = session()
    count = db.query(database_models.Product).count()
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product))
        db.commit()
upload()

#------------------- API Endpoints ------------------#

@app.get("/")
def welcome():
    return("welcome to python fastapi")

@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product["id"] == id:
            return product
    return("Product not found")

@app.get("/products")
def get_all_products():
    db = session()
    db.query(Product).all()
    return products

@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return(product)

    # add additional product /docs
    # {
    #   "id": 5,
    #   "name": "Mouse 5",
    #   "description": "Wireless mouse 5",
    #   "price": 25,
    #   "quantity": 25
    # }

@app.put("/product/{id}")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i]["id"] == id:
            products[i] = product 
            return products[i]            
    return {"detail": "Product not found"}


@app.delete("/product/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i]["id"] == id:
            deleted_product = products.pop(i)   # pop() method removes the item at the specified index and returns it
            return deleted_product
    return {"detail": "Product not found"}

