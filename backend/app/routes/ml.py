from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.ml_module import forecast_next_7_days, train_demand_model


router = APIRouter(prefix="/ml", tags=["ml"])


@router.get("/forecast")
def get_forecast(db: Session = Depends(get_db)):
    try:
        return forecast_next_7_days(db)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.post("/retrain")
def retrain_model(db: Session = Depends(get_db)):
    try:
        return train_demand_model(db)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
