# Horno — Sistema de Gestión de Panadería

Migración completa del proyecto original **Bakery Management System** (Python + Tkinter,
escritorio) a una aplicación web moderna:

- **Backend:** FastAPI + SQLAlchemy + SQLite, autenticación JWT
- **Frontend:** Vue 3 + TypeScript + Vite + Pinia, identidad visual propia "Horno"

## Qué cambió respecto al proyecto original

| Original (Tkinter) | Horno (web) |
|---|---|
| Ventanas de escritorio (`.py` por pantalla) | SPA responsiva con Vue Router |
| Sin API, todo acoplado a la UI | API REST documentada (`/docs`) |
| Contraseñas y datos en texto plano en SQLite | Contraseñas con hash bcrypt + JWT |
| Catálogo genérico (helados, refrescos importados) | Catálogo de panadería mexicana real |
| Sin gráficas | Panel con gráficas (Chart.js): ventas semanales, top productos |
| Sin control de bajo stock visual | Alertas de reabasto automáticas |
| Recibos en archivos `.txt` sueltos (carpeta `Bills/`) | Ticket de venta como componente visual (`ReceiptTicket`) |

## Estructura

```
panaderia-web/
├── backend/
│   ├── app/
│   │   ├── main.py          # App FastAPI + CORS
│   │   ├── database.py      # Conexión SQLAlchemy
│   │   ├── models.py        # Branch, StaffUser, Customer, Product, Order, OrderItem
│   │   ├── schemas.py       # Esquemas Pydantic
│   │   ├── auth.py          # JWT + bcrypt
│   │   └── routers/         # auth, products, customers, staff, branches, orders, dashboard
│   ├── seed.py               # Carga datos de ejemplo
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── views/            # Login, Dashboard, Pedidos (POS), Inventario, Clientes, Personal, Sucursales
    │   ├── components/       # Icon, Modal, StatCard, ReceiptTicket (elemento insignia)
    │   ├── stores/auth.ts     # Pinia
    │   ├── api/               # cliente axios + tipos TS
    │   └── style.css          # sistema de diseño "Horno" (tokens de color/tipografía)
    └── package.json
```

## Cómo correrlo

### 1. Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows (PowerShell: venv\Scripts\Activate.ps1)
pip install -r requirements.txt
python seed.py                 # carga datos de ejemplo (una sola vez)
uvicorn app.main:app --reload --port 8000
```

La API queda en `http://localhost:8000` y la documentación interactiva en
`http://localhost:8000/docs`.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

La app queda en `http://localhost:5173` (ya tiene un proxy configurado hacia el backend en
el puerto 8000, ver `vite.config.ts`).

### 3. Acceso de prueba

```
Correo:     admin@horno.mx
Contraseña: horno2026
```

También hay cuentas de encargado, cajero y panadero (ver `backend/seed.py`), todas con la
misma contraseña `horno2026`.

## Identidad visual "Horno"

- **Paleta:** costra (`#2A1810`), masa (`#FBF3E7`), brasa/ember (`#BF4E30`), miel (`#E3A23C`)
- **Tipografía:** Fraunces (display), Public Sans (cuerpo), IBM Plex Mono (tickets y cifras)
- **Elemento distintivo:** el ticket de venta (`ReceiptTicket.vue`) con borde perforado estilo
  impresora térmica, usado al cerrar cada pedido en el punto de venta

## Siguientes pasos sugeridos

- Agregar reportes exportables (PDF/Excel) de ventas por rango de fechas
- Roles y permisos más finos (por ejemplo, que "cajero" no pueda editar precios)
- Notificaciones de stock bajo por correo
- Despliegue: backend en un servicio como Render/Railway, frontend en Vercel/Netlify,
  usando PostgreSQL en vez de SQLite para producción
