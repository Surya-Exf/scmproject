# backend/routes/auth.py
from fastapi import APIRouter, HTTPException, status
from models.user_model import UserCreate
from utils.auth_helper import hash_password, verify_password
from utils.jwt_handler import create_access_token
from database.connection import db

router = APIRouter()

@router.post("/signup")
async def signup(user: UserCreate):
    existing = await db.users.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email exists")
    hashed = hash_password(user.password)
    doc = {"email": user.email, "hashed_password": hashed, "role": user.role}
    res = await db.users.insert_one(doc)
    return {"id": str(res.inserted_id), "email": user.email}

@router.post("/login")
async def login(user: UserCreate):
    found = await db.users.find_one({"email": user.email})
    if not found:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    if not verify_password(user.password, found["hashed_password"]):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = create_access_token({"sub": str(found["_id"]), "role": found.get("role", "user")})
    return {"access_token": token, "token_type": "bearer"}
