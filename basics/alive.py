import time
import subprocess
from datetime import datetime

def get_temp():
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            temp_raw = int(f.read())
            return f"{temp_raw / 1000:.1f}'C"
    except:
        return "temp unavailable"

while True:
    now = datetime.now().strftime("%H:%M:%S")
    print(f"[{now}] Pi is alive | {get_temp()}")
    time.sleep(1)
