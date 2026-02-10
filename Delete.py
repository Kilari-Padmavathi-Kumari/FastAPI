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

@app.delete("/product")
def delete_product():
    for i in reange(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product Delete"
    return "Product not found"


