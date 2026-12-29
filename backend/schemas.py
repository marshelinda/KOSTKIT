from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field 

class CategoryCreate(BaseModel):
    name: str

class CategoryOut(CategoryCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int = 0
    image_url: Optional[str] = None
    category_id: Optional[int] = None
    condition: str = "New"

class ProductOut(ProductCreate):
    id: int
    category: Optional[CategoryOut] = None
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=100
    )
    password: str = Field(min_length=8, max_length=72)

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class OrderItemIn(BaseModel):
    product_id: int
    quantity: int

class OrderCreate(BaseModel):
    address: str
    items: List[OrderItemIn]

class OrderItemOut(BaseModel):
    product_id: int
    quantity: int
    price: float
    model_config = ConfigDict(from_attributes=True)

class OrderOut(BaseModel):
    id: int
    user_id: int
    address: str
    total: float
    status: str
    payment_status: str
    created_at: datetime
    items: List[OrderItemOut]
    model_config = ConfigDict(from_attributes=True)

class AdminOrderOut(OrderOut):
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None

class StatusUpdate(BaseModel):
    status: str