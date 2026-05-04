from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
from agents import run_agent_workflow

app = Flask(__name__)

model = joblib.load("models/isolation_forest.pkl")


@app.route("/")
def dashboard():
   df = pd.read_csv("data/network_logs.csv")
   df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour

   results = []

   for _, row in df.iterrows():
       features = pd.DataFrame([{
           "failed_logins": row["failed_logins"],
           "request_count": row["request_count"],
           "hour": row["hour"]
       }])

       agent_result = run_agent_workflow(
           model,
           features,
           row["failed_logins"],
           row["request_count"]
       )

       results.append(agent_result)

   df["result"] = [r["result"].capitalize() for r in results]
   df["anomaly_score"] = [r["anomaly_score"] for r in results]
   df["alert_message"] = [r["alert"]["message"] for r in results]
   df["threat_level"] = [r["alert"]["threat_level"] for r in results]

   total_logs = len(df)
   suspicious_count = (df["result"] == "Suspicious").sum()
   normal_count = (df["result"] == "Normal").sum()

   latest_logs = df.tail(30).to_dict(orient="records")

   return render_template(
       "dashboard.html",
       total_logs=total_logs,
       suspicious_count=suspicious_count,
       normal_count=normal_count,
       latest_logs=latest_logs
   )


@app.route("/detect", methods=["POST"])
def detect():
   data = request.get_json()

   failed_logins = data.get("failed_logins")
   request_count = data.get("request_count")
   hour = data.get("hour")

   features = pd.DataFrame([{
       "failed_logins": failed_logins,
       "request_count": request_count,
       "hour": hour
   }])

   result = run_agent_workflow(
       model,
       features,
       failed_logins,
       request_count
   )

   return jsonify(result)


if __name__ == "__main__":
   app.run(debug=True)