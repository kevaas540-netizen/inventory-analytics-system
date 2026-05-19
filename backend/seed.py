from datetime import datetime, timedelta
import random

from app.database import Base, SessionLocal, engine
from app.models import Product, StockMovement


PRODUCTS = [
    {"name": "Cafe Organico 1kg", "category": "Bebidas", "minimum_stock": 25, "price": 220.0, "supplier": "Cafe Norte"},
    {"name": "Leche Almendra 1L", "category": "Bebidas", "minimum_stock": 30, "price": 48.5, "supplier": "NutriMarket"},
    {"name": "Barra Proteina", "category": "Snacks", "minimum_stock": 40, "price": 32.0, "supplier": "FitSupply"},
    {"name": "Arroz Integral 1kg", "category": "Despensa", "minimum_stock": 35, "price": 55.0, "supplier": "Granero Central"},
    {"name": "Shampoo Natural", "category": "Cuidado personal", "minimum_stock": 20, "price": 95.0, "supplier": "EcoCare"},
    {"name": "Detergente Eco 2L", "category": "Limpieza", "minimum_stock": 18, "price": 120.0, "supplier": "Casa Limpia"},
    {"name": "Galletas Avena", "category": "Snacks", "minimum_stock": 45, "price": 28.0, "supplier": "Dulce Campo"},
    {"name": "Aceite Oliva 750ml", "category": "Despensa", "minimum_stock": 22, "price": 175.0, "supplier": "Mediterraneo"},
]


def seed_database() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    random.seed(42)

    products = []
    for item in PRODUCTS:
        product = Product(
            name=item["name"],
            category=item["category"],
            current_stock=random.randint(80, 180),
            minimum_stock=item["minimum_stock"],
            price=item["price"],
            supplier=item["supplier"],
        )
        db.add(product)
        products.append(product)

    db.commit()
    for product in products:
        db.refresh(product)

    start_date = datetime.utcnow() - timedelta(days=180)
    for day in range(181):
        current_date = start_date + timedelta(days=day)
        weekday = current_date.weekday()
        weekend_boost = 1.25 if weekday in [5, 6] else 1.0

        for product in products:
            if random.random() < 0.62:
                sale_hour = random.choices(
                    population=list(range(9, 22)),
                    weights=[2, 2, 3, 4, 5, 7, 8, 8, 7, 6, 5, 4, 3],
                    k=1,
                )[0]
                quantity = max(1, int(random.gauss(5, 2) * weekend_boost))
                sale_time = current_date.replace(hour=sale_hour, minute=random.randint(0, 59), second=0)
                db.add(
                    StockMovement(
                        product_id=product.id,
                        movement_type="salida",
                        quantity=quantity,
                        unit_price=product.price,
                        notes="Venta sintetica",
                        created_at=sale_time,
                    )
                )
                product.current_stock = max(0, product.current_stock - quantity)

            if day % 14 == 0 and random.random() < 0.9:
                restock_qty = random.randint(45, 110)
                restock_time = current_date.replace(hour=8, minute=random.randint(0, 45), second=0)
                db.add(
                    StockMovement(
                        product_id=product.id,
                        movement_type="entrada",
                        quantity=restock_qty,
                        unit_price=product.price * 0.65,
                        notes="Reposicion sintetica",
                        created_at=restock_time,
                    )
                )
                product.current_stock += restock_qty

    # Bajamos algunos stocks para que el dashboard tenga alertas visibles.
    products[1].current_stock = 12
    products[4].current_stock = 8
    db.commit()
    db.close()
    print("Base de datos sembrada con productos y 6 meses de movimientos.")


if __name__ == "__main__":
    seed_database()
