from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


# ---------- Auth ----------
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    staff: "StaffOut"


# ---------- Branch ----------
class BranchBase(BaseModel):
    name: str
    address: Optional[str] = None
    zone: Optional[str] = None


class BranchCreate(BranchBase):
    pass


class BranchOut(BranchBase):
    id: int
    model_config = {"from_attributes": True}


# ---------- Staff ----------
class StaffBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    role: str = "cajero"
    branch_id: Optional[int] = None
    active: bool = True


class StaffCreate(StaffBase):
    password: str


class StaffUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None
    branch_id: Optional[int] = None
    active: Optional[bool] = None
    password: Optional[str] = None


class StaffOut(StaffBase):
    id: int
    hired_on: datetime
    branch: Optional[BranchOut] = None
    model_config = {"from_attributes": True}


# ---------- Customer ----------
class CustomerBase(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    notes: Optional[str] = None


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    notes: Optional[str] = None
    loyalty_points: Optional[int] = None


class CustomerOut(CustomerBase):
    id: int
    loyalty_points: int
    created_at: datetime
    model_config = {"from_attributes": True}


# ---------- Product ----------
class ProductBase(BaseModel):
    sku: str
    name: str
    category: str = "Pan"
    unit: str = "pieza"
    stock_qty: float = 0
    reorder_level: float = 10
    unit_price: float = 0
    cost_price: float = 0
    image_seed: Optional[str] = None
    active: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    unit: Optional[str] = None
    stock_qty: Optional[float] = None
    reorder_level: Optional[float] = None
    unit_price: Optional[float] = None
    cost_price: Optional[float] = None
    active: Optional[bool] = None


class ProductOut(ProductBase):
    id: int
    model_config = {"from_attributes": True}


# ---------- Order ----------
class OrderItemCreate(BaseModel):
    product_id: int
    qty: float


class OrderItemOut(BaseModel):
    id: int
    product_id: int
    qty: float
    unit_price: float
    subtotal: float
    product: Optional[ProductOut] = None
    model_config = {"from_attributes": True}


class OrderCreate(BaseModel):
    customer_id: Optional[int] = None
    branch_id: Optional[int] = None
    payment_method: str = "efectivo"
    discount: float = 0
    items: List[OrderItemCreate]


class OrderOut(BaseModel):
    id: int
    order_no: str
    customer_id: Optional[int]
    staff_id: Optional[int]
    branch_id: Optional[int]
    order_date: datetime
    status: str
    payment_method: str
    subtotal: float
    discount: float
    total: float
    items: List[OrderItemOut] = []
    customer: Optional[CustomerOut] = None
    staff: Optional[StaffOut] = None
    branch: Optional[BranchOut] = None
    model_config = {"from_attributes": True}


class OrderStatusUpdate(BaseModel):
    status: str


# ---------- Dashboard ----------
class DashboardSummary(BaseModel):
    today_sales: float
    today_orders: int
    week_sales: List[float]
    week_labels: List[str]
    low_stock: List[ProductOut]
    top_products: List[dict]
    total_customers: int
    total_products: int
