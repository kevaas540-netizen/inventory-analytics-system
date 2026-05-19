from datetime import datetime, timedelta
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

from app.models import StockMovement


MODEL_PATH = Path("demand_model.joblib")


def _build_daily_sales_frame(db) -> pd.DataFrame:
    movements = (
        db.query(StockMovement)
        .filter(StockMovement.movement_type == "salida")
        .order_by(StockMovement.created_at)
        .all()
    )

    if not movements:
        return pd.DataFrame(columns=["date", "units"])

    rows = [{"date": movement.created_at.date(), "units": movement.quantity} for movement in movements]
    df = pd.DataFrame(rows)
    daily = df.groupby("date", as_index=False)["units"].sum()
    daily["date"] = pd.to_datetime(daily["date"])

    full_dates = pd.date_range(daily["date"].min(), daily["date"].max(), freq="D")
    daily = daily.set_index("date").reindex(full_dates, fill_value=0).rename_axis("date").reset_index()
    return daily


def _add_features(df: pd.DataFrame) -> pd.DataFrame:
    featured = df.copy()
    featured["day_index"] = (featured["date"] - featured["date"].min()).dt.days
    featured["day_of_week"] = featured["date"].dt.dayofweek
    featured["is_weekend"] = featured["day_of_week"].isin([5, 6]).astype(int)
    featured["rolling_7"] = featured["units"].rolling(7, min_periods=1).mean()
    return featured


def train_demand_model(db) -> dict:
    daily = _build_daily_sales_frame(db)
    if len(daily) < 14:
        raise ValueError("Se necesitan al menos 14 dias de historial para entrenar el modelo.")

    featured = _add_features(daily)
    X = featured[["day_index", "day_of_week", "is_weekend", "rolling_7"]]
    y = featured["units"]

    model = LinearRegression()
    model.fit(X, y)
    predictions = model.predict(X)
    residual_std = float(np.std(y - predictions)) or 1.0

    artifact = {
        "model": model,
        "last_date": featured["date"].max(),
        "start_date": featured["date"].min(),
        "last_rolling_7": float(featured["rolling_7"].iloc[-1]),
        "residual_std": residual_std,
        "trained_at": datetime.utcnow().isoformat(),
        "history_days": len(featured),
    }
    joblib.dump(artifact, MODEL_PATH)
    return {"message": "Modelo entrenado", "trained_at": artifact["trained_at"], "history_days": len(featured)}


def forecast_next_7_days(db) -> dict:
    if not MODEL_PATH.exists():
        train_demand_model(db)

    artifact = joblib.load(MODEL_PATH)
    model = artifact["model"]
    last_date = pd.to_datetime(artifact["last_date"])
    start_date = pd.to_datetime(artifact["start_date"])
    residual_std = artifact["residual_std"]
    rolling_7 = artifact["last_rolling_7"]

    future_rows = []
    for offset in range(1, 8):
        date_value = last_date + timedelta(days=offset)
        day_index = (date_value - start_date).days
        day_of_week = date_value.dayofweek
        is_weekend = 1 if day_of_week in [5, 6] else 0
        X_future = pd.DataFrame(
            [[day_index, day_of_week, is_weekend, rolling_7]],
            columns=["day_index", "day_of_week", "is_weekend", "rolling_7"],
        )
        predicted_units = max(0.0, float(model.predict(X_future)[0]))

        # Intervalo sencillo, suficiente para explicar incertidumbre en el dashboard.
        lower = max(0.0, predicted_units - 1.96 * residual_std)
        upper = predicted_units + 1.96 * residual_std

        future_rows.append(
            {
                "date": date_value.date().isoformat(),
                "predicted_units": round(predicted_units, 2),
                "lower_bound": round(lower, 2),
                "upper_bound": round(upper, 2),
            }
        )

    return {
        "model": "LinearRegression",
        "trained_at": artifact["trained_at"],
        "forecast": future_rows,
    }
