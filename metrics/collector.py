
import psutil
import time
import threading
from db.database import insert_metric
from metrics.alerts import create_alert
from datetime import datetime

# Default thresholds - adjust as needed
THRESHOLDS = {
    "cpu": 80.0,    # percent
    "memory": 75.0  # percent
            }

            # collector configuration
SAMPLE_INTERVAL_SECONDS = 5

def check_thresholds_and_alert(cpu, memory):
    if cpu is not None and cpu > THRESHOLDS["cpu"]:
        create_alert("CPU", cpu, f"CPU usage {cpu:.1f}% > {THRESHOLDS['cpu']}%")
    if memory is not None and memory > THRESHOLDS["memory"]:
        create_alert("Memory", memory, f"Memory usage {memory:.1f}% > {THRESHOLDS['memory']}%")

def collect_once():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    # store
    insert_metric(cpu, mem)
    # check thresholds
    check_thresholds_and_alert(cpu, mem)
    return {"timestamp": datetime.utcnow().isoformat(), "cpu": cpu, "memory": mem}

def collect_loop():
    while True:
        try:
            collect_once()
        except Exception as e:
            # avoid crashing the thread; in production, log this properly
            print("Collector exception:", e)
        time.sleep(max(0, SAMPLE_INTERVAL_SECONDS - 1))  # we already did 1s in cpu_percent

def start_collector(background=True):
    t = threading.Thread(target=collect_loop, daemon=True)
    t.start()
    return t

def update_thresholds(cpu=None, memory=None):
    if cpu is not None:
        THRESHOLDS["cpu"] = float(cpu)
    if memory is not None:
        THRESHOLDS["memory"] = float(memory)
    return THRESHOLDS
