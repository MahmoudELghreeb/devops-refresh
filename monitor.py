import os 
from datetime import datetime

log_file = "log.txt"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

if os.path.exists(log_file):
    with open(log_file, "a") as f:
        f.write (f"[{timestamp}]System check passed. File size: {os.path.getsize(log_file)} bytes/n")
    print("Log updated successfully.")
else:
    print("log.txt not found!")

