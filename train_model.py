import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# load data
df = pd.read_csv("data/network_logs.csv")

# feature engineering
df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour

features = df[["failed_logins", "request_count", "hour"]]

# train model
model = IsolationForest(contamination=0.1)
model.fit(features)

# save model
joblib.dump(model, "models/isolation_forest.pkl")

print("Model trained and saved!")