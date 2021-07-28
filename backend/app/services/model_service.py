import logging
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import shap

logger = logging.getLogger(__name__)


class ModelService:
    def __init__(self, model_path: str, shap_background_path: str):
        self.model_path = Path(model_path)
        self.shap_background_path = Path(shap_background_path)
        self.model = None
        self.explainer = None

    def load(self) -> None:
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model not found: {self.model_path}")
        self.model = joblib.load(self.model_path)
        background = joblib.load(self.shap_background_path) if self.shap_background_path.exists() else np.zeros((10, 6))
        self.explainer = shap.Explainer(self.model["model"], background)
        logger.info("model_loaded", extra={"path": str(self.model_path)})

    def predict(self, payload: dict) -> dict:
        if self.model is None:
            self.load()
        feature_cols = self.model["features"]
        row = pd.DataFrame([payload])[feature_cols]
        close_probability = float(self.model["model"].predict_proba(row)[0][1])
        churn_risk = float(1.0 - close_probability * 0.8)

        shap_result = self.explainer(row)
        shap_vals = {c: float(v) for c, v in zip(feature_cols, shap_result.values[0])}

        if close_probability < 0.35:
            action = "Escalate with executive sponsor and schedule deep-dive discovery call"
        elif churn_risk > 0.65:
            action = "Launch retention playbook with success manager intervention"
        else:
            action = "Push procurement package and close plan this week"

        return {
            "close_probability": close_probability,
            "churn_risk": churn_risk,
            "next_best_action": action,
            "shap_values": shap_vals,
        }
