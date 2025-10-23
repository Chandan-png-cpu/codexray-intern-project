# CodeXray Intern Evaluation Project

## Overview
A small observability & security microservice that:
- Parses logs (Phase 1)
- Handles secure register/login & session (Phase 2)
- Collects CPU and memory, generates alerts (Phase 3)
- Exposes secured /summary API for reports (Phase 4)
- Simple web dashboard (bonus)

## Requirements
- Python 3.10+
- Virtualenv recommended

## Setup
```bash
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python app.py
```

## Endpoints
- `POST /register` JSON `{ "username": "...", "password": "..." }`
- `POST /login` JSON `{ "username": "...", "password": "..." }` -> returns session_id
- `GET /validate-session?session_id=...`
- `GET /summary` (requires Authorization: Bearer <session_id>) or `?session_id=...`

## Sample usage
1. Register:
```bash
curl -X POST http://127.0.0.1:5000/register -H "Content-Type: application/json" -d '{"username":"alice","password":"pass123"}'
```
2. Login:
```bash
curl -X POST http://127.0.0.1:5000/login -H "Content-Type: application/json" -d '{"username":"alice","password":"pass123"}'
# returns {"session_id":"..."}
```
3. Summary:
```bash
curl -H "Authorization: Bearer <session_id>" http://127.0.0.1:5000/summary
```

## Notes & Improvements
- Data persisted in `codexray.db` (SQLite) created automatically.
- Collector runs in background and records CPU/memory every 5s by default.
- Thresholds are in `metrics/collector.py` (change THRESHOLDS).
"# codexray-intern-project" 
