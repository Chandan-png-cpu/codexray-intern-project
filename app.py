from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from db.database import init_db
from auth.user_auth import register_user, login_user, check_session
from auth.session_manager import invalidate_session
from api.reporting import register_reporting_routes
from metrics.collector import start_collector
import os

# Initialize the database
init_db()

app = Flask(__name__)
CORS(app)

# ---------------------------
# User Authentication Routes
# ---------------------------

@app.route("/register", methods=["POST"])
def register():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return jsonify({"error": "username and password required"}), 400
    ok, msg = register_user(username, password)
    if ok:
        return jsonify({"message": msg})
    return jsonify({"error": msg}), 400


@app.route("/login", methods=["POST"])
def login():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return jsonify({"error": "username and password required"}), 400
    ok, resp = login_user(username, password)
    if ok:
        return jsonify({"session_id": resp})
    return jsonify({"error": resp}), 401


@app.route("/validate-session", methods=["GET"])
def validate_session():
    session_id = request.args.get("session_id") or request.headers.get("Authorization", "").replace("Bearer ", "")
    user = check_session(session_id)
    return jsonify({"valid": bool(user), "user": user})


@app.route("/logout", methods=["POST"])
def logout():
    session_id = request.json.get("session_id") if request.json else None
    if not session_id:
        session_id = request.headers.get("Authorization", "").replace("Bearer ", "")
    if not session_id:
        return jsonify({"error": "session_id required"}), 400
    invalidate_session(session_id)
    return jsonify({"message": "logged out"})


# ---------------------------
# Serve the Dashboard (Bonus)
# ---------------------------

@app.route("/dashboard/<path:filename>")
def dashboard_files(filename):
    return send_from_directory("dashboard", filename)


# ---------------------------
# Register Reporting Routes
# ---------------------------

register_reporting_routes(app)

# ---------------------------
# Main Entry
# ---------------------------

if __name__ == "__main__":
    # Start background metric collector thread
    start_collector()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
