from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base
from .routers import (
    auth_router,
    products_router,
    customers_router,
    staff_router,
    branches_router,
    orders_router,
    dashboard_router,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Horno API",
    description="API del sistema de gestión de panadería Horno",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)
app.include_router(products_router.router)
app.include_router(customers_router.router)
app.include_router(staff_router.router)
app.include_router(branches_router.router)
app.include_router(orders_router.router)
app.include_router(dashboard_router.router)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "horno-api"}
