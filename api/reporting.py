from flask import request, jsonify
from db.database import get_last_n_metrics, get_last_n_alerts, get_all_alerts, insert_metric
from metrics.alerts import alert_counts_by_type, fetch_recent_alerts
from auth.user_auth import check_session

def register_reporting_routes(app):
                @app.route("/summary", methods=["GET"])
                def summary():
                    # support token via header or query param
                    auth_header = request.headers.get("Authorization", "")
                    session_id = None
                    if auth_header.startswith("Bearer "):
                        session_id = auth_header.split(" ", 1)[1].strip()
                    if not session_id:
                        session_id = request.args.get("session_id")

                    if not session_id or not check_session(session_id):
                        return jsonify({"error": "Unauthorized"}), 401

                    # totals
                    all_alerts = get_all_alerts()
                    total_alerts = len(all_alerts)
                    counts = alert_counts_by_type() or {}
                    recent_alerts = get_last_n_alerts(5)
                    # metrics averages for last 10 readings
                    metrics_10 = get_last_n_metrics(10)
                    avg_cpu = None
                    avg_mem = None
                    if metrics_10:
                        avg_cpu = sum(m["cpu"] for m in metrics_10)/len(metrics_10)
                        avg_mem = sum(m["memory"] for m in metrics_10)/len(metrics_10)

                    return jsonify({
                        "total_alerts": total_alerts,
                        "alerts_by_type": counts,
                        "recent_alerts": recent_alerts,
                        "avg_cpu_last10": avg_cpu,
                        "avg_memory_last10": avg_mem,
                        "last_metrics": metrics_10
                    })

                @app.route("/alerts", methods=["GET"])
                def alerts_list():
                    auth_header = request.headers.get("Authorization", "")
                    session_id = None
                    if auth_header.startswith("Bearer "):
                        session_id = auth_header.split(" ", 1)[1].strip()
                    if not session_id:
                        session_id = request.args.get("session_id")
                    if not session_id or not check_session(session_id):
                        return jsonify({"error": "Unauthorized"}), 401
                    return jsonify({"alerts": get_all_alerts()})

from metrics.collector import update_thresholds, THRESHOLDS

def register_reporting_routes(app):
    ...
    @app.route("/config-thresholds", methods=["POST"])
    def config_thresholds():
        auth_header = request.headers.get("Authorization", "")
        session_id = None
        if auth_header.startswith("Bearer "):
            session_id = auth_header.split(" ", 1)[1].strip()
        if not session_id or not check_session(session_id):
            return jsonify({"error": "Unauthorized"}), 401

        data = request.json or {}
        cpu = data.get("cpu")
        mem = data.get("memory")
        thresholds = update_thresholds(cpu, mem)
        return jsonify({"message": "Thresholds updated", "current": thresholds})

