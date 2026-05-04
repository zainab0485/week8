from alerts import generate_alert


class DetectorAgent:
   def detect(self, model, features):
       prediction = model.predict(features)[0]
       result = "suspicious" if prediction == -1 else "normal"
       score = model.decision_function(features)[0]

       return {
           "prediction": int(prediction),
           "result": result,
           "anomaly_score": round(float(score), 4)
       }


class AnalyzerAgent:
   def analyze(self, detection_result, failed_logins, request_count):
       if detection_result["result"] == "suspicious":
           reasons = []

           if failed_logins >= 5:
               reasons.append("high failed login attempts")

           if request_count >= 50:
               reasons.append("high request frequency")

           if not reasons:
               reasons.append("unusual pattern compared to normal logs")

           explanation = "Suspicious activity detected due to " + ", ".join(reasons) + "."
       else:
           explanation = "The activity looks normal based on the learned behavior patterns."

       return explanation


class ReporterAgent:
   def report(self, result, failed_logins, request_count):
       return generate_alert(result, failed_logins, request_count)


def run_agent_workflow(model, features, failed_logins, request_count):
   detector = DetectorAgent()
   analyzer = AnalyzerAgent()
   reporter = ReporterAgent()

   detection = detector.detect(model, features)
   explanation = analyzer.analyze(detection, failed_logins, request_count)
   alert = reporter.report(detection["result"], failed_logins, request_count)

   return {
       "result": detection["result"],
       "prediction": detection["prediction"],
       "anomaly_score": detection["anomaly_score"],
       "explanation": explanation,
       "alert": alert
   }