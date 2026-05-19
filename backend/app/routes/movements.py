from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import get_db


router = APIRouter(prefix="/movements", tags=["movements"])


def serialize_movement(movement: models.StockMovement) -> dict:
    return {
        "id": movement.id,
        "product_id": movement.product_id,
        "product_name": movement.product.name,
        "movement_type": movement.movement_type,
        "quantity": movement.quantity,
        "unit_price": movement.unit_price,
        "notes": movement.notes,
        "created_at": movement.created_at,
    }


@router.get("")
def list_movements(limit: int = 100, db: Session = Depends(get_db)):
    movements = (
        db.query(models.StockMovement)
        .order_by(models.StockMovement.created_at.desc())
        .limit(limit)
        .all()
    )
    return [serialize_movement(movement) for movement in movements]


@router.post("", status_code=201)
def create_movement(movement_data: schemas.MovementCreate, db: Session = Depends(get_db)):
    movement = crud.create_movement(db, movement_data)
    return serialize_movement(movement)
