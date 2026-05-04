def generate_alert(result, failed_logins, request_count):
   if result == "suspicious":
       if failed_logins >= 5 and request_count >= 50:
           level = "High"
           message = "High number of failed logins and requests detected."
           action = "Block IP and investigate user activity."
       elif failed_logins >= 5:
           level = "Medium"
           message = "Multiple failed login attempts detected."
           action = "Monitor user and reset credentials if needed."
       else:
           level = "Medium"
           message = "Unusual request activity detected."
           action = "Review network traffic."

   else:
       level = "Low"
       message = "Normal activity detected."
       action = "No action required."

   return {
       "threat_level": level,
       "message": message,
       "recommended_action": action
   }