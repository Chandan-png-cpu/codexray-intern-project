\
            # metrics/alerts.py
from db.database import insert_alert, get_all_alerts, get_last_n_alerts, count_alerts_by_type

def create_alert(type_, value, message):
    insert_alert(type_, value, message)

def fetch_all_alerts():
    return get_all_alerts()

def fetch_recent_alerts(n=5):
    return get_last_n_alerts(n)

def alert_counts_by_type():
    return count_alerts_by_type()
