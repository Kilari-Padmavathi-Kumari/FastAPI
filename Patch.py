from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class Item(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int


class ItemPatch(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None


product = [
    Item(id=2, name="Laptop", description="Vivo", price=70000, quantity=3),
    Item(id=1, name="Phone", description="Smart phone", price=50000, quantity=2)
]

@app.get("/get")
def get_data():
    return product
@app.patch("/iteam/{iteam_id}")
def patch_user(iteam_id: int, iteam: ItemPatch):
    return {
        "id": iteam_id,
        "updated_fields": iteam
    }
