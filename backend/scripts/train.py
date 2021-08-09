from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from xgboost import XGBClassifier


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "crm_synthetic.csv"
    if not data_path.exists():
        raise FileNotFoundError("Run scripts/generate_data.py first")

    df = pd.read_csv(data_path)
    target = "closed_won"
    features = [
        "lead_score",
        "engagement_level",
        "deal_size",
        "touchpoints_last_30d",
        "response_time_hours",
        "meetings_booked",
    ]

    X_train, X_test, y_train, y_test = train_test_split(df[features], df[target], test_size=0.2, random_state=42)

    model = XGBClassifier(max_depth=4, n_estimators=200, learning_rate=0.06, eval_metric="logloss")
    pipe = Pipeline([("model", model)])
    pipe.fit(X_train, y_train)

    auc = roc_auc_score(y_test, pipe.predict_proba(X_test)[:, 1])
    print({"roc_auc": auc})

    models_dir = root / "models"
    models_dir.mkdir(exist_ok=True)
    joblib.dump({"model": pipe, "features": features}, models_dir / "revenue_model.pkl")
    joblib.dump(X_train.sample(n=min(len(X_train), 64), random_state=42).values, models_dir / "shap_background.pkl")


if __name__ == "__main__":
    main()
