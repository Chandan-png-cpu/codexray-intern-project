import uuid
from db.database import insert_session, get_session, delete_session

def create_session(username):
    session_id = str(uuid.uuid4())
    insert_session(session_id, username)
    return session_id

def validate_session(session_id):
    row = get_session(session_id)
    if row:
        return row["username"]
    return None

def invalidate_session(session_id):
    delete_session(session_id)
