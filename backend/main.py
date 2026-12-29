import os
from typing import List, Optional

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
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
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://kostkit.vercel.app",
    ],
    allow_origin_regex=r"https://kostkit[a-z0-9-]*\.vercel\.app",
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
    return query.order_by(models.Product.id).all()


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
    try:
        db.delete(p)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            400, "Produk sudah ada di pesanan, jadi tidak bisa dihapus. "
                 "Ubah stoknya jadi 0 saja."
        )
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


# ---------- Orders ----------
@app.post("/orders", response_model=schemas.OrderOut)
def create_order(data: schemas.OrderCreate, db: Session = Depends(get_db),
                 user=Depends(get_current_user)):
    if not data.items:
        raise HTTPException(400, "Keranjang kosong")
    order = models.Order(user_id=user.id, address=data.address, total=0)
    total = 0
    for it in data.items:
        if it.quantity < 1:
            raise HTTPException(400, "Jumlah minimal 1")
        p = db.get(models.Product, it.product_id)
        if not p:
            raise HTTPException(404, f"Produk {it.product_id} tidak ditemukan")
        if p.stock < it.quantity:
            raise HTTPException(400, f"Stok {p.name} tidak cukup")
        p.stock -= it.quantity
        total += p.price * it.quantity
        order.items.append(models.OrderItem(
            product_id=p.id, quantity=it.quantity, price=p.price))
    order.total = total
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


@app.get("/orders/me", response_model=List[schemas.OrderOut])
def my_orders(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return (db.query(models.Order)
            .filter(models.Order.user_id == user.id)
            .order_by(models.Order.created_at.desc()).all())


@app.get("/orders", response_model=List[schemas.AdminOrderOut],
         dependencies=[Depends(require_admin)])
def all_orders(db: Session = Depends(get_db)):
    orders = db.query(models.Order).order_by(models.Order.created_at.desc()).all()
    users = {u.id: u for u in db.query(models.User).all()}
    result = []
    for o in orders:
        data = schemas.OrderOut.model_validate(o).model_dump()
        u = users.get(o.user_id)
        data["customer_name"] = u.name if u else None
        data["customer_email"] = u.email if u else None
        result.append(data)
    return result


@app.post("/orders/{order_id}/pay", response_model=schemas.OrderOut)
def pay_order(order_id: int, db: Session = Depends(get_db),
              user=Depends(get_current_user)):
    order = db.get(models.Order, order_id)
    if not order or order.user_id != user.id:
        raise HTTPException(404, "Pesanan tidak ditemukan")
    order.payment_status = "paid"
    db.commit()
    db.refresh(order)
    return order


@app.put("/orders/{order_id}/status", response_model=schemas.OrderOut,
         dependencies=[Depends(require_admin)])
def update_order_status(order_id: int, data: schemas.StatusUpdate,
                        db: Session = Depends(get_db)):
    if data.status not in ["pending", "processing", "shipped", "completed", "cancelled"]:
        raise HTTPException(400, "Status tidak valid")
    order = db.get(models.Order, order_id)
    if not order:
        raise HTTPException(404, "Pesanan tidak ditemukan")
    order.status = data.status
    db.commit()
    db.refresh(order)
    return order


# ---------- Admin ----------
@app.get("/admin/summary", dependencies=[Depends(require_admin)])
def sales_summary(db: Session = Depends(get_db)):
    day = func.date(models.Order.created_at)
    rows = (db.query(day, func.count(models.Order.id),
                     func.coalesce(func.sum(models.Order.total), 0))
            .filter(models.Order.payment_status == "paid")
            .group_by(day).order_by(day).all())
    return [{"date": str(d), "orders": c, "revenue": float(t)} for d, c, t in rows]


@app.get("/admin/stats", dependencies=[Depends(require_admin)])
def admin_stats(db: Session = Depends(get_db)):
    paid = (models.Order.payment_status == "paid",
            models.Order.status != "cancelled")
    revenue = (db.query(func.coalesce(func.sum(models.Order.total), 0))
               .filter(*paid).scalar())
    total_orders = db.query(func.count(models.Order.id)).scalar()
    total_products = db.query(func.count(models.Product.id)).scalar()
    total_customers = (db.query(func.count(models.User.id))
                       .filter(models.User.role == "customer").scalar())
    month = func.to_char(models.Order.created_at, "YYYY-MM")
    rows = (db.query(month, func.coalesce(func.sum(models.Order.total), 0))
            .filter(*paid).group_by(month).order_by(month).all())
    return {
        "revenue": float(revenue),
        "total_orders": total_orders,
        "total_products": total_products,
        "total_customers": total_customers,
        "monthly": [{"month": m, "revenue": float(t)} for m, t in rows],
    }