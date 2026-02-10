'''from fastapi import FastAPI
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

@app.get("/product/{id}")
def get_product_by_id(id: int):
    return products[id-1]'''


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

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
           return product
    
    return "Product not found"

