import os

import pandas as pd,joblib
from sklearn.ensemble import RandomForestClassifier

DATASET_PATH = "dataset/soc_logs.csv"
MODEL_DIR = "ml_model"
MODEL_PATH = os.path.join(MODEL_DIR, "incident_model.pkl")
FEATURE_COLUMNS = ["failed_attempts", "port", "traffic"]

df=pd.read_csv(DATASET_PATH)
m=RandomForestClassifier(n_estimators=150, random_state=42).fit(df[FEATURE_COLUMNS],df["incident"])
os.makedirs(MODEL_DIR, exist_ok=True)
joblib.dump(m,MODEL_PATH)
print(f"trained model saved to {MODEL_PATH}")
