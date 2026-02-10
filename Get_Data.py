from fastapi import FastAPI
from Models import Product

app = FastAPI()

products = [
    Product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="laptop", description="hp", price=9999, quantity=120)
]

@app.get("/")
def greet():
    return "hello padma"

@app.get("/products")
def get_all_product():
    return products

@app.get("/product")
def get_product_by_id():
    return products[0]
