"""
Carga datos iniciales para Horno.
Sustituye la base de datos original en Tkinter (bakery.db, con productos tipo
heladería/tienda) por un catálogo realista de panadería mexicana, conservando
la estructura de sucursales/zonas/empleados/pedidos del proyecto original.

Uso:
    python seed.py
"""
import random
from datetime import datetime, timedelta

from app.database import SessionLocal, engine, Base
from app import models, auth

Base.metadata.create_all(bind=engine)
db = SessionLocal()

# ---------------- Limpieza ----------------
db.query(models.OrderItem).delete()
db.query(models.Order).delete()
db.query(models.Product).delete()
db.query(models.Customer).delete()
db.query(models.StaffUser).delete()
db.query(models.Branch).delete()
db.commit()

# ---------------- Sucursales ----------------
branches = [
    models.Branch(name="Horno Centro", address="Av. Juárez 145, Villahermosa", zone="Centro"),
    models.Branch(name="Horno Reforma", address="Blvd. Adolfo Ruiz Cortines 802", zone="Reforma"),
    models.Branch(name="Horno Huehuetoca", address="Av. Insurgentes 33, Huehuetoca", zone="Norte"),
]
db.add_all(branches)
db.commit()
for b in branches:
    db.refresh(b)

# ---------------- Personal ----------------
staff = [
    models.StaffUser(
        name="Eduardo Madrigal", email="admin@horno.mx", role="admin",
        phone="993 123 4567", branch_id=branches[0].id,
        password_hash=auth.hash_password("horno2026"),
    ),
    models.StaffUser(
        name="Renata Solís", email="renata@horno.mx", role="encargado",
        phone="993 234 5678", branch_id=branches[0].id,
        password_hash=auth.hash_password("horno2026"),
    ),
    models.StaffUser(
        name="Iker Gómez", email="iker@horno.mx", role="panadero",
        phone="993 345 6789", branch_id=branches[1].id,
        password_hash=auth.hash_password("horno2026"),
    ),
    models.StaffUser(
        name="Paola Cruz", email="paola@horno.mx", role="cajero",
        phone="993 456 7890", branch_id=branches[1].id,
        password_hash=auth.hash_password("horno2026"),
    ),
    models.StaffUser(
        name="Diego Herrera", email="diego@horno.mx", role="cajero",
        phone="55 567 8901", branch_id=branches[2].id,
        password_hash=auth.hash_password("horno2026"),
    ),
]
db.add_all(staff)
db.commit()
for s in staff:
    db.refresh(s)

# ---------------- Productos ----------------
products = [
    # Pan dulce
    ("PD-001", "Concha de vainilla", "Pan", "pieza", 180, 20, 14.0, 6.0),
    ("PD-002", "Concha de chocolate", "Pan", "pieza", 150, 20, 14.0, 6.0),
    ("PD-003", "Cuernito de mantequilla", "Pan", "pieza", 140, 25, 13.0, 5.5),
    ("PD-004", "Oreja de hojaldre", "Pan", "pieza", 90, 15, 12.0, 5.0),
    ("PD-005", "Cocol con ajonjolí", "Pan", "pieza", 60, 12, 12.0, 5.0),
    ("PD-006", "Bolillo", "Pan", "pieza", 320, 40, 3.5, 1.2),
    ("PD-007", "Telera", "Pan", "pieza", 210, 30, 4.0, 1.5),
    ("PD-008", "Pan de muerto", "Pan", "pieza", 40, 10, 35.0, 15.0),
    ("PD-009", "Dona glaseada", "Pan", "pieza", 130, 20, 16.0, 6.5),
    ("PD-010", "Polvorón de canela", "Pan", "pieza", 160, 25, 9.0, 3.5),
    # Pastelería
    ("PS-001", "Pastel de tres leches (rebanada)", "Pastelería", "rebanada", 45, 8, 42.0, 18.0),
    ("PS-002", "Pastel de chocolate (rebanada)", "Pastelería", "rebanada", 38, 8, 45.0, 19.0),
    ("PS-003", "Cheesecake de fresa (rebanada)", "Pastelería", "rebanada", 30, 6, 48.0, 21.0),
    ("PS-004", "Cupcake red velvet", "Pastelería", "pieza", 70, 12, 32.0, 14.0),
    ("PS-005", "Empanada de piña", "Pastelería", "pieza", 85, 15, 18.0, 7.5),
    ("PS-006", "Empanada de mole con queso", "Pastelería", "pieza", 60, 10, 22.0, 9.5),
    ("PS-007", "Galleta de nuez", "Pastelería", "pieza", 200, 30, 10.0, 4.0),
    ("PS-008", "Rol de canela", "Pastelería", "pieza", 75, 12, 28.0, 12.0),
    # Bebidas
    ("BE-001", "Café americano", "Bebidas", "taza", 999, 0, 28.0, 8.0),
    ("BE-002", "Café de olla", "Bebidas", "taza", 999, 0, 30.0, 9.0),
    ("BE-003", "Chocolate caliente", "Bebidas", "taza", 999, 0, 34.0, 12.0),
    ("BE-004", "Horchata (vaso)", "Bebidas", "vaso", 999, 0, 24.0, 8.0),
    ("BE-005", "Jugo de naranja natural", "Bebidas", "vaso", 999, 0, 26.0, 9.0),
    # Insumos (para control interno)
    ("IN-001", "Harina de trigo (kg)", "Insumos", "kg", 85, 20, 0, 18.0),
    ("IN-002", "Mantequilla (kg)", "Insumos", "kg", 40, 10, 0, 95.0),
    ("IN-003", "Azúcar refinada (kg)", "Insumos", "kg", 60, 15, 0, 22.0),
    ("IN-004", "Levadura fresca (kg)", "Insumos", "kg", 12, 5, 0, 140.0),
]

product_objs = []
for sku, name, category, unit, stock, reorder, price, cost in products:
    p = models.Product(
        sku=sku, name=name, category=category, unit=unit,
        stock_qty=stock, reorder_level=reorder,
        unit_price=price, cost_price=cost, active=True,
    )
    product_objs.append(p)
db.add_all(product_objs)
db.commit()
for p in product_objs:
    db.refresh(p)

sellable = [p for p in product_objs if p.category != "Insumos"]

# ---------------- Clientes ----------------
customer_names = [
    ("Gaurav Aditya", "gaurav@example.com", "993 111 2222"),
    ("Amaan Torres", "amaan@example.com", "993 222 3333"),
    ("Aditya Ramírez", "aditya@example.com", "993 333 4444"),
    ("Lucía Fernández", "lucia@example.com", "993 444 5555"),
    ("Mateo Sánchez", "mateo@example.com", "993 555 6666"),
    ("Valentina López", "valentina@example.com", "993 666 7777"),
    ("Sofía Reyes", "sofia@example.com", "993 777 8888"),
    ("Emiliano Torres", "emiliano@example.com", "993 888 9999"),
]
customers = [
    models.Customer(name=n, email=e, phone=ph, loyalty_points=random.randint(0, 400))
    for n, e, ph in customer_names
]
db.add_all(customers)
db.commit()
for c in customers:
    db.refresh(c)

# ---------------- Pedidos históricos (últimos 14 días) ----------------
now = datetime.utcnow()
for i in range(60):
    days_ago = random.randint(0, 13)
    order_dt = now - timedelta(days=days_ago, hours=random.randint(0, 10), minutes=random.randint(0, 59))
    branch = random.choice(branches)
    branch_staff = [s for s in staff if s.branch_id == branch.id] or staff
    chosen_staff = random.choice(branch_staff)
    customer = random.choice(customers) if random.random() > 0.15 else None

    order = models.Order(
        order_no=f"H{random.randint(10000, 99999)}",
        customer_id=customer.id if customer else None,
        staff_id=chosen_staff.id,
        branch_id=branch.id,
        order_date=order_dt,
        status="completado",
        payment_method=random.choice(["efectivo", "tarjeta", "transferencia"]),
    )
    db.add(order)
    db.flush()

    n_items = random.randint(1, 5)
    chosen_products = random.sample(sellable, n_items)
    subtotal = 0.0
    for prod in chosen_products:
        qty = random.randint(1, 4)
        line_subtotal = round(prod.unit_price * qty, 2)
        subtotal += line_subtotal
        db.add(models.OrderItem(
            order_id=order.id, product_id=prod.id, qty=qty,
            unit_price=prod.unit_price, subtotal=line_subtotal,
        ))
    discount = round(subtotal * random.choice([0, 0, 0, 0.05, 0.1]), 2)
    order.subtotal = round(subtotal, 2)
    order.discount = discount
    order.total = round(subtotal - discount, 2)

db.commit()
db.close()

print("Datos cargados: sucursales, personal, productos, clientes y pedidos de ejemplo.")
print("Usuario admin: admin@horno.mx / horno2026")
