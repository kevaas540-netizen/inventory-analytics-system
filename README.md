# Inventory Analytics System

Sistema fullstack de gestion de inventario con dashboard de analytics y prediccion simple de demanda.

El proyecto usa FastAPI y SQLite en backend, React con Recharts en frontend, y un modulo ML con `LinearRegression` entrenado sobre movimientos historicos de stock.

## Funcionalidades

- CRUD de productos: nombre, categoria, stock actual, stock minimo, precio y proveedor.
- Alertas de stock bajo cuando `stock actual < stock minimo`.
- Historial de movimientos de stock: entradas y salidas con timestamps.
- Dashboard con ventas diarias de los ultimos 30 dias.
- Top 5 productos mas vendidos.
- Heatmap de horas pico por dia de la semana y hora.
- Prediccion de demanda para los proximos 7 dias.
- Boton para reentrenar el modelo con datos recientes.
- Seed con 6 meses de datos sinteticos realistas.

## Arquitectura

```text
inventory-analytics-system/
├── backend/
│   ├── app/
│   │   ├── routes/              # Endpoints FastAPI
│   │   ├── services/            # Modulo ML
│   │   ├── crud.py              # Operaciones de base de datos
│   │   ├── database.py          # Conexion SQLite
│   │   ├── main.py              # App principal
│   │   ├── models.py            # Modelos SQLAlchemy
│   │   └── schemas.py           # Esquemas Pydantic
│   ├── requirements.txt
│   └── seed.py                  # Datos sinteticos
│
├── frontend/
│   ├── src/
│   │   ├── components/          # Componentes React
│   │   ├── api.js               # Cliente HTTP
│   │   ├── App.jsx              # Vista principal
│   │   └── main.jsx
│   ├── package.json
│   └── tailwind.config.js
│
└── README.md
```

## Backend

Entrar a backend:

```powershell
cd backend
```

Crear ambiente virtual:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Crear datos sinteticos:

```powershell
python seed.py
```

Levantar API:

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Docs:

```text
http://127.0.0.1:8000/docs
```

## Frontend

En otra terminal:

```powershell
cd frontend
npm install
npm run dev
```

Abrir:

```text
http://127.0.0.1:5173
```

## Endpoints principales

```http
GET /products
POST /products
GET /products/{product_id}
PUT /products/{product_id}
DELETE /products/{product_id}
GET /products/alerts/low-stock
```

```http
GET /movements
POST /movements
```

```http
GET /analytics/summary
GET /analytics/sales/daily
GET /analytics/products/top-selling
GET /analytics/sales/heatmap
```

```http
GET /ml/forecast
POST /ml/retrain
```

## Ejemplos de requests

Crear producto:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/products" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"name":"Cafe Premium","category":"Bebidas","current_stock":80,"minimum_stock":20,"price":180,"supplier":"Cafe Norte"}'
```

Registrar salida:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/movements" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"product_id":1,"movement_type":"salida","quantity":5,"notes":"Venta mostrador"}'
```

Reentrenar modelo:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/ml/retrain" `
  -Method POST
```

## Como funciona el modulo ML

El modelo toma el historial de salidas de inventario y lo agrupa por dia. Luego crea variables simples:

- indice del dia
- dia de la semana
- si es fin de semana
- promedio movil de 7 dias

Con esas variables entrena una `LinearRegression`. La prediccion muestra 7 dias futuros y un intervalo aproximado usando la desviacion de los errores historicos.

## Screenshots

Agregar aqui capturas del dashboard:

```text
docs/screenshots/dashboard.png
docs/screenshots/products.png
```

## Notas

Este proyecto esta pensado para ser claro y facil de ejecutar. No usa autenticacion, colas, microservicios ni infraestructura compleja.
