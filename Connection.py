from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# ----------------------------
# Database Connection
# ----------------------------

DATABASE_URL = "postgresql://postgres:localhost@localhost:5432/test_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

app = FastAPI()

# ----------------------------
# Table (Database Model)
# ----------------------------

class UserDB(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)

Base.metadata.create_all(bind=engine)

# ----------------------------
# Request Model
# ----------------------------

class User(BaseModel):
    name: str
    email: str

# ----------------------------
# Get Database Session
# ----------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ----------------------------
# GET - Read All Users
# ----------------------------

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(UserDB).all()

# ----------------------------
# POST - Add New User
# ----------------------------

@app.post("/users")
def add_user(user: User, db: Session = Depends(get_db)):
    new_user = UserDB(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# ----------------------------
# PUT - Update User
# ----------------------------

@app.put("/users/{id}")
def update_user(id: int, user: User, db: Session = Depends(get_db)):
    existing_user = db.query(UserDB).filter(UserDB.id == id).first()

    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")

    existing_user.name = user.name
    existing_user.email = user.email

    db.commit()
    db.refresh(existing_user)
    return existing_user

# ----------------------------
# DELETE - Remove User
# ----------------------------

@app.delete("/users/{id}")
def delete_user(id: int, db: Session = Depends(get_db)):
    user = db.query(UserDB).filter(UserDB.id == id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}
