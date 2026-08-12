import random
from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/api/orders", tags=["orders"])


def _generate_order_no(db: Session) -> str:
    while True:
        candidate = f"H{random.randint(10000, 99999)}"
        exists = db.query(models.Order).filter(models.Order.order_no == candidate).first()
        if not exists:
            return candidate


@router.get("", response_model=List[schemas.OrderOut])
def list_orders(
    status_filter: Optional[str] = None,
    limit: int = 100,
    db: Session = Depends(get_db),
    _staff: models.StaffUser = Depends(auth.get_current_staff),
):
    query = db.query(models.Order)
    if status_filter:
        query = query.filter(models.Order.status == status_filter)
    return query.order_by(models.Order.order_date.desc()).limit(limit).all()


@router.get("/{order_id}", response_model=schemas.OrderOut)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    _staff: models.StaffUser = Depends(auth.get_current_staff),
):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return order


@router.post("", response_model=schemas.OrderOut)
def create_order(
    payload: schemas.OrderCreate,
    db: Session = Depends(get_db),
    staff: models.StaffUser = Depends(auth.get_current_staff),
):
    if not payload.items:
        raise HTTPException(status_code=400, detail="El pedido necesita al menos un producto")

    order = models.Order(
        order_no=_generate_order_no(db),
        customer_id=payload.customer_id,
        staff_id=staff.id,
        branch_id=payload.branch_id or staff.branch_id,
        order_date=datetime.utcnow(),
        status="completado",
        payment_method=payload.payment_method,
        discount=payload.discount,
    )
    db.add(order)
    db.flush()

    subtotal = 0.0
    for item in payload.items:
        product = db.query(models.Product).filter(models.Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Producto {item.product_id} no encontrado")
        if product.stock_qty < item.qty:
            raise HTTPException(
                status_code=400,
                detail=f"No hay suficiente inventario de {product.name} (disponible: {product.stock_qty})",
            )
        line_subtotal = round(product.unit_price * item.qty, 2)
        subtotal += line_subtotal
        product.stock_qty -= item.qty

        order_item = models.OrderItem(
            order_id=order.id,
            product_id=product.id,
            qty=item.qty,
            unit_price=product.unit_price,
            subtotal=line_subtotal,
        )
        db.add(order_item)

    order.subtotal = round(subtotal, 2)
    order.total = round(max(subtotal - payload.discount, 0), 2)

    db.commit()
    db.refresh(order)
    return order


@router.patch("/{order_id}/status", response_model=schemas.OrderOut)
def update_order_status(
    order_id: int,
    payload: schemas.OrderStatusUpdate,
    db: Session = Depends(get_db),
    _staff: models.StaffUser = Depends(auth.get_current_staff),
):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    valid = {"pendiente", "en_horno", "completado", "cancelado"}
    if payload.status not in valid:
        raise HTTPException(status_code=400, detail="Estado inválido")
    order.status = payload.status
    db.commit()
    db.refresh(order)
    return order
