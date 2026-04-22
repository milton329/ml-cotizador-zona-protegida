from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


FEATURE_COLS = [
    "departamento", "municipio", "barrio", "area_sede",
    "actividad_economica", "categoria_economica",
    "personal_administrativo", "personal_flotante", "personal_operativo",
    "turnos", "nivel_riesgo_arl", "pct_cumplimiento_sst",
    "tiene_brigada", "tipo_cotizacion", "tiene_sedes",
    "num_sedes", "numero_sede", "total_personal",
]

OPTION_COLS = [
    "departamento", "municipio", "barrio", "area_sede",
    "actividad_economica", "categoria_economica",
    "tipo_cotizacion", "tiene_brigada", "tiene_sedes",
    "turnos", "nivel_riesgo_arl",
]


def train_and_save(dataset_path: str, models_dir: str) -> dict:
    df = pd.read_csv(dataset_path)
    df["total_personal"] = (
        df["personal_administrativo"]
        + df["personal_flotante"]
        + df["personal_operativo"]
    )

    X = df[FEATURE_COLS]
    y = df["valor_cotizado"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = GradientBoostingRegressor(
        n_estimators=300,
        max_depth=4,
        learning_rate=0.05,
        subsample=0.8,
        random_state=42,
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    metrics = {
        "r2": r2_score(y_test, y_pred),
        "mae": mean_absolute_error(y_test, y_pred),
        "rmse": float(np.sqrt(mean_squared_error(y_test, y_pred))),
    }

    options = {col: sorted(df[col].unique().tolist()) for col in OPTION_COLS}
    metadata = {"feature_cols": FEATURE_COLS, "options": options}

    out = Path(models_dir)
    out.mkdir(exist_ok=True)
    joblib.dump(model, out / "model.pkl")
    joblib.dump(metadata, out / "metadata.pkl")

    return metrics
