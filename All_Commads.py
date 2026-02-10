from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Pydantic model
class User(BaseModel):
    user_id: int
    name: str

users = [
    {"user_id": 1, "name": "Alice"},
    {"user_id": 2, "name": "Bob"}
]

#  GET 
@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "name": "Demo User"}

#  POST 
@app.post("/user")
def create_user(user: User):
    return {"message": f"User {user.name} created!"}

#  PUT 
@app.put("/user/{user_id}")
def update_user(user_id: int, user: User):
    return {"message": f"User {user_id} updated to {user.name}"}

#  PATCH 
@app.patch("/user/{user_id}")
def patch_user(user_id: int, user: User):
    return {"message": f"User {user_id} partially updated!"}

#  DELETE 
@app.delete("/user/{user_id}")
def delete_user(user_id: int):
    return {"message": f"User {user_id} deleted!"}
