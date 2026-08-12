from sqlalchemy import (
    Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text
)
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class Branch(Base):
    __tablename__ = "branches"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    address = Column(String, nullable=True)
    zone = Column(String, nullable=True)

    staff = relationship("StaffUser", back_populates="branch")
    orders = relationship("Order", back_populates="branch")


class StaffUser(Base):
    """Personal de la panadería: administradores, encargados, cajeros y panaderos."""
    __tablename__ = "staff_users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String, nullable=True)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="cajero")  # admin | encargado | cajero | panadero
    branch_id = Column(Integer, ForeignKey("branches.id"), nullable=True)
    active = Column(Boolean, default=True)
    hired_on = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime, nullable=True)

    branch = relationship("Branch", back_populates="staff")
    orders = relationship("Order", back_populates="staff")


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=True)
    phone = Column(String, nullable=True)
    loyalty_points = Column(Integer, default=0)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    orders = relationship("Order", back_populates="customer")


class Product(Base):
    """Productos horneados e insumos de inventario (Stock)."""
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    category = Column(String, default="Pan")  # Pan | Pasteleria | Bebidas | Insumos
    unit = Column(String, default="pieza")
    stock_qty = Column(Float, default=0)
    reorder_level = Column(Float, default=10)
    unit_price = Column(Float, default=0)
    cost_price = Column(Float, default=0)
    image_seed = Column(String, nullable=True)
    active = Column(Boolean, default=True)

    order_items = relationship("OrderItem", back_populates="product")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_no = Column(String, unique=True, index=True, nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=True)
    staff_id = Column(Integer, ForeignKey("staff_users.id"), nullable=True)
    branch_id = Column(Integer, ForeignKey("branches.id"), nullable=True)
    order_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="completado")  # pendiente | en_horno | completado | cancelado
    payment_method = Column(String, default="efectivo")
    subtotal = Column(Float, default=0)
    discount = Column(Float, default=0)
    total = Column(Float, default=0)

    customer = relationship("Customer", back_populates="orders")
    staff = relationship("StaffUser", back_populates="orders")
    branch = relationship("Branch", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    qty = Column(Float, default=1)
    unit_price = Column(Float, default=0)
    subtotal = Column(Float, default=0)

    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")
