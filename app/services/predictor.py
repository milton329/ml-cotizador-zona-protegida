from pathlib import Path

import joblib
import pandas as pd


class PredictorService:
    def __init__(self) -> None:
        self._model = None
        self._metadata: dict = {}

    def load(self, models_dir: str = "models") -> None:
        base = Path(models_dir)
        self._model = joblib.load(base / "model.pkl")
        self._metadata = joblib.load(base / "metadata.pkl")

    def predict(self, features: dict) -> float:
        df = pd.DataFrame([features])
        df["total_personal"] = (
            df["personal_administrativo"]
            + df["personal_flotante"]
            + df["personal_operativo"]
        )
        X = df[self._metadata["feature_cols"]]
        value = float(self._model.predict(X)[0])
        return max(0.0, value)

    def get_options(self) -> dict:
        return self._metadata.get("options", {})


predictor_service = PredictorService()
