from fastapi import HTTPException
from sqlalchemy.orm import Session

from app import models, schemas


def serialize_product(product: models.Product) -> dict:
    return {
        "id": product.id,
        "name": product.name,
        "category": product.category,
        "current_stock": product.current_stock,
        "minimum_stock": product.minimum_stock,
        "price": product.price,
        "supplier": product.supplier,
        "created_at": product.created_at,
        "is_low_stock": product.current_stock < product.minimum_stock,
    }


def get_product_or_404(db: Session, product_id: int) -> models.Product:
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product


def create_product(db: Session, product_data: schemas.ProductCreate) -> models.Product:
    product = models.Product(**product_data.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def update_product(db: Session, product_id: int, product_data: schemas.ProductUpdate) -> models.Product:
    product = get_product_or_404(db, product_id)
    for key, value in product_data.model_dump(exclude_unset=True).items():
        setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, product_id: int) -> None:
    product = get_product_or_404(db, product_id)
    db.delete(product)
    db.commit()


def create_movement(db: Session, movement_data: schemas.MovementCreate) -> models.StockMovement:
    product = get_product_or_404(db, movement_data.product_id)
    unit_price = movement_data.unit_price if movement_data.unit_price is not None else product.price

    if movement_data.movement_type not in {"entrada", "salida"}:
        raise HTTPException(status_code=400, detail="movement_type debe ser entrada o salida")

    if movement_data.movement_type == "salida" and product.current_stock < movement_data.quantity:
        raise HTTPException(status_code=400, detail="Stock insuficiente para esta salida")

    if movement_data.movement_type == "entrada":
        product.current_stock += movement_data.quantity
    else:
        product.current_stock -= movement_data.quantity

    movement = models.StockMovement(
        product_id=movement_data.product_id,
        movement_type=movement_data.movement_type,
        quantity=movement_data.quantity,
        unit_price=unit_price,
        notes=movement_data.notes,
    )
    db.add(movement)
    db.commit()
    db.refresh(movement)
    return movement
