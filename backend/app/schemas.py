from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    name: str
    category: str
    current_stock: int = Field(ge=0)
    minimum_stock: int = Field(ge=0)
    price: float = Field(gt=0)
    supplier: str


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    current_stock: Optional[int] = Field(default=None, ge=0)
    minimum_stock: Optional[int] = Field(default=None, ge=0)
    price: Optional[float] = Field(default=None, gt=0)
    supplier: Optional[str] = None


class ProductOut(ProductBase):
    id: int
    created_at: datetime
    is_low_stock: bool

    class Config:
        from_attributes = True


class MovementCreate(BaseModel):
    product_id: int
    movement_type: str
    quantity: int = Field(gt=0)
    unit_price: Optional[float] = None
    notes: str = ""


class MovementOut(BaseModel):
    id: int
    product_id: int
    product_name: str
    movement_type: str
    quantity: int
    unit_price: float
    notes: str
    created_at: datetime


class DemandForecastPoint(BaseModel):
    date: str
    predicted_units: float
    lower_bound: float
    upper_bound: float
