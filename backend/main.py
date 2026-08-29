from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from database import Base, engine, SessionLocal
from models.user import User
from schemas import UserCreate


app = FastAPI()

Base.metadata.create_all(bind=engine)


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "AutoSeat backend is running 🚖"}


@app.get("/db-test")
def database_test():
    try:
        with engine.connect() as connection:
            return {"message": "Database connected successfully 🚖"}
    except Exception as e:
        return {"error": str(e)}


@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    if user.role not in ["student", "driver"]:
        raise HTTPException(
            status_code=400,
            detail="Role must be student or driver"
        )

    existing_user = db.query(User).filter(User.phone == user.phone).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Phone number already registered"
        )

    hashed_password = pwd_context.hash(user.password)

    new_user = User(
        name=user.name,
        phone=user.phone,
        password_hash=hashed_password,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "Registration successful",
        "user_id": new_user.id,
        "name": new_user.name,
        "role": new_user.role
    }