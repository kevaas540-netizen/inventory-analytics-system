from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routes import analytics, movements, products
from app.routes import ml as ml_routes


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventory Analytics API",
    description="Sistema de gestion de inventario con analytics y prediccion de demanda.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
app.include_router(movements.router)
app.include_router(analytics.router)
app.include_router(ml_routes.router)


@app.get("/")
def root():
    return {"message": "Inventory Analytics API running"}


@app.get("/health")
def health():
    return {"status": "ok"}
