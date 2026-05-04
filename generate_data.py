import pandas as pd
import random
from datetime import datetime, timedelta

rows = []

for i in range(500):
   timestamp = datetime.now() - timedelta(minutes=random.randint(0, 10000))
   ip = f"192.168.1.{random.randint(1, 255)}"
   user = f"user{random.randint(1,10)}"

   # normal vs suspicious
   if random.random() < 0.8:
       status = "success"
       failed_logins = random.randint(0, 1)
       request_count = random.randint(1, 10)
   else:
       status = "failed"
       failed_logins = random.randint(3, 10)
       request_count = random.randint(20, 100)

   rows.append([
       timestamp,
       ip,
       user,
       status,
       failed_logins,
       request_count
   ])

df = pd.DataFrame(rows, columns=[
   "timestamp",
   "ip",
   "user",
   "status",
   "failed_logins",
   "request_count"
])

df.to_csv("data/network_logs.csv", index=False)

print("Dataset generated successfully!")