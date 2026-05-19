from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import get_db


router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products(db: Session = Depends(get_db)):
    products = db.query(models.Product).order_by(models.Product.name).all()
    return [crud.serialize_product(product) for product in products]


@router.post("", status_code=201)
def create_product(product_data: schemas.ProductCreate, db: Session = Depends(get_db)):
    product = crud.create_product(db, product_data)
    return crud.serialize_product(product)


@router.get("/alerts/low-stock")
def low_stock_alerts(db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    low_stock = [product for product in products if product.current_stock < product.minimum_stock]
    return [crud.serialize_product(product) for product in low_stock]


@router.get("/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product_or_404(db, product_id)
    return crud.serialize_product(product)


@router.put("/{product_id}")
def update_product(product_id: int, product_data: schemas.ProductUpdate, db: Session = Depends(get_db)):
    product = crud.update_product(db, product_id, product_data)
    return crud.serialize_product(product)


@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    crud.delete_product(db, product_id)
    return None
