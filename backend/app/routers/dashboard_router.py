from datetime import datetime, timedelta
from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]


@router.get("/summary", response_model=schemas.DashboardSummary)
def summary(
    db: Session = Depends(get_db),
    _staff: models.StaffUser = Depends(auth.get_current_staff),
):
    now = datetime.utcnow()
    today_start = datetime(now.year, now.month, now.day)

    today_orders_q = db.query(models.Order).filter(models.Order.order_date >= today_start)
    today_sales = sum(o.total for o in today_orders_q.all())
    today_orders = today_orders_q.count()

    week_start = today_start - timedelta(days=6)
    week_sales = []
    week_labels = []
    for i in range(7):
        day = week_start + timedelta(days=i)
        next_day = day + timedelta(days=1)
        day_total = (
            db.query(func.coalesce(func.sum(models.Order.total), 0.0))
            .filter(models.Order.order_date >= day, models.Order.order_date < next_day)
            .scalar()
        )
        week_sales.append(round(day_total or 0, 2))
        week_labels.append(DIAS[day.weekday()])

    low_stock = (
        db.query(models.Product)
        .filter(models.Product.stock_qty <= models.Product.reorder_level)
        .order_by(models.Product.stock_qty)
        .limit(6)
        .all()
    )

    top_rows = (
        db.query(
            models.Product.name,
            func.sum(models.OrderItem.qty).label("total_qty"),
        )
        .join(models.OrderItem, models.OrderItem.product_id == models.Product.id)
        .group_by(models.Product.id)
        .order_by(func.sum(models.OrderItem.qty).desc())
        .limit(5)
        .all()
    )
    top_products = [{"name": r[0], "qty": float(r[1])} for r in top_rows]

    total_customers = db.query(models.Customer).count()
    total_products = db.query(models.Product).count()

    return schemas.DashboardSummary(
        today_sales=round(today_sales, 2),
        today_orders=today_orders,
        week_sales=week_sales,
        week_labels=week_labels,
        low_stock=low_stock,
        top_products=top_products,
        total_customers=total_customers,
        total_products=total_products,
    )
