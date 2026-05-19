from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app import crud, models
from app.database import get_db


router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary")
def inventory_summary(db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    total_products = len(products)
    inventory_value = sum(product.current_stock * product.price for product in products)
    low_stock_products = [product for product in products if product.current_stock < product.minimum_stock]

    return {
        "total_products": total_products,
        "inventory_value": round(inventory_value, 2),
        "low_stock_count": len(low_stock_products),
        "total_stock_units": sum(product.current_stock for product in products),
        "low_stock_products": [crud.serialize_product(product) for product in low_stock_products],
    }


@router.get("/sales/daily")
def daily_sales(db: Session = Depends(get_db)):
    start_date = datetime.utcnow() - timedelta(days=30)
    rows = (
        db.query(
            func.date(models.StockMovement.created_at).label("sale_date"),
            func.sum(models.StockMovement.quantity).label("units"),
            func.sum(models.StockMovement.quantity * models.StockMovement.unit_price).label("revenue"),
        )
        .filter(models.StockMovement.movement_type == "salida")
        .filter(models.StockMovement.created_at >= start_date)
        .group_by(func.date(models.StockMovement.created_at))
        .order_by(func.date(models.StockMovement.created_at))
        .all()
    )

    sales_by_date = {row.sale_date: row for row in rows}
    result = []
    for day_offset in range(30):
        date_value = (start_date + timedelta(days=day_offset + 1)).date().isoformat()
        row = sales_by_date.get(date_value)
        result.append(
            {
                "date": date_value,
                "units": int(row.units) if row and row.units else 0,
                "revenue": round(float(row.revenue), 2) if row and row.revenue else 0,
            }
        )
    return result


@router.get("/products/top-selling")
def top_selling_products(db: Session = Depends(get_db)):
    rows = (
        db.query(
            models.Product.name,
            func.sum(models.StockMovement.quantity).label("units_sold"),
            func.sum(models.StockMovement.quantity * models.StockMovement.unit_price).label("revenue"),
        )
        .join(models.StockMovement, models.StockMovement.product_id == models.Product.id)
        .filter(models.StockMovement.movement_type == "salida")
        .group_by(models.Product.id)
        .order_by(func.sum(models.StockMovement.quantity).desc())
        .limit(5)
        .all()
    )
    return [
        {
            "name": row.name,
            "units_sold": int(row.units_sold),
            "revenue": round(float(row.revenue), 2),
        }
        for row in rows
    ]


@router.get("/sales/heatmap")
def sales_heatmap(db: Session = Depends(get_db)):
    movements = (
        db.query(models.StockMovement)
        .filter(models.StockMovement.movement_type == "salida")
        .all()
    )

    heatmap = {}
    day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    for movement in movements:
        day = day_names[movement.created_at.weekday()]
        hour = movement.created_at.hour
        key = (day, hour)
        heatmap[key] = heatmap.get(key, 0) + movement.quantity

    return [
        {"day": day, "hour": hour, "units": heatmap.get((day, hour), 0)}
        for day in day_names
        for hour in range(24)
    ]
