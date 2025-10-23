import bcrypt
from db.database import insert_user, get_user
from auth.session_manager import create_session, validate_session

def register_user(username, password):
    existing = get_user(username)
    if existing:
        return False, "User exists"
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    insert_user(username, hashed)
    return True, "Registered"


def login_user(username, password):
    row = get_user(username)
    if not row:
        return False, "Invalid credentials"
    stored = row["password_hash"]
    # stored is bytes in sqlite, ensure correct type
    if isinstance(stored, str):
        stored = stored.encode("utf-8")
    if bcrypt.checkpw(password.encode("utf-8"), stored):
        session_id = create_session(username)
        return True, session_id
    return False, "Invalid credentials"


def check_session(session_id):
    return validate_session(session_id)
