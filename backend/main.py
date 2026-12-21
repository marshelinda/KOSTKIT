import os
from typing import List, Optional

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import models, schemas
from database import SessionLocal
from auth import (
    hash_password,
    verify_password,
    create_token,
    require_admin,
    get_current_user,
)

app = FastAPI(title="KOSTKIT API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://kostkit.vercel.app"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------- Categories ----------
@app.get("/categories", response_model=List[schemas.CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return db.query(models.Category).all()


@app.post("/categories", response_model=schemas.CategoryOut,
          dependencies=[Depends(require_admin)])
def create_category(data: schemas.CategoryCreate, db: Session = Depends(get_db)):
    cat = models.Category(**data.model_dump())
    db.add(cat)
    db.commit()
    db.refresh(cat)
    return cat


# ---------- Products ----------
@app.get("/products", response_model=List[schemas.ProductOut])
def list_products(q: Optional[str] = None, category_id: Optional[int] = None,
                  db: Session = Depends(get_db)):
    query = db.query(models.Product)
    if q:
        query = query.filter(models.Product.name.ilike(f"%{q}%"))
    if category_id:
        query = query.filter(models.Product.category_id == category_id)
    return query.all()


@app.get("/products/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    p = db.get(models.Product, product_id)
    if not p:
        raise HTTPException(404, "Produk tidak ditemukan")
    return p


@app.post("/products", response_model=schemas.ProductOut,
          dependencies=[Depends(require_admin)])
def create_product(data: schemas.ProductCreate, db: Session = Depends(get_db)):
    p = models.Product(**data.model_dump())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p


@app.put("/products/{product_id}", response_model=schemas.ProductOut,
         dependencies=[Depends(require_admin)])
def update_product(product_id: int, data: schemas.ProductCreate,
                   db: Session = Depends(get_db)):
    p = db.get(models.Product, product_id)
    if not p:
        raise HTTPException(404, "Produk tidak ditemukan")
    for k, v in data.model_dump().items():
        setattr(p, k, v)
    db.commit()
    db.refresh(p)
    return p


@app.delete("/products/{product_id}", dependencies=[Depends(require_admin)])
def delete_product(product_id: int, db: Session = Depends(get_db)):
    p = db.get(models.Product, product_id)
    if not p:
        raise HTTPException(404, "Produk tidak ditemukan")
    db.delete(p)
    db.commit()
    return {"detail": "Produk dihapus"}


# ---------- Auth ----------
@app.post("/register", response_model=schemas.UserOut)
def register(data: schemas.UserCreate, db: Session = Depends(get_db)):
    if db.query(models.User).filter(models.User.email == data.email).first():
        raise HTTPException(400, "Email sudah terdaftar")
    role = "admin" if data.email == os.getenv("ADMIN_EMAIL") else "customer"
    user = models.User(name=data.name, email=data.email,
                       password_hash=hash_password(data.password), role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/login", response_model=schemas.Token)
def login(form: OAuth2PasswordRequestForm = Depends(),
          db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form.username).first()
    if not user or not verify_password(form.password, user.password_hash):
        raise HTTPException(401, "Email atau password salah")
    return {"access_token": create_token(user), "token_type": "bearer"}


@app.get("/me", response_model=schemas.UserOut)
def me(user=Depends(get_current_user)):
    return user