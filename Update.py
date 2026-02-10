from fastapi import FastAPI
from Models import Product

app = FastAPI()

products = [
    Product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="laptop", description="hp", price=9999, quantity=120),
    Product(id=5, name="watch", description="titan watch", price=800, quantity=50)
]

@app.get("/")
def greet():
    return "hello padma"

@app.get("/products")
def get_all_product():
    return products

@app.put("/product")
def update_product(id:int, product:Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product added successfully"
    return "No product found"


