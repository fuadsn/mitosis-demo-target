"""Authentication module — DELIBERATELY VULNERABLE for DD demo."""
import hashlib
import sqlite3
import jwt

JWT_SECRET = "supersecret123"  # hardcoded secret; not loaded from env/secret store
DB_PATH = "/var/app/users.db"


def get_user_by_email(email: str):
    """Fetch user row by email."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # Raw string interpolation — SQL injection vector
    cur.execute(f"SELECT id, email, password_hash, role FROM users WHERE email = \'{email}\'")
    row = cur.fetchone()
    conn.close()
    return row


def hash_password(password: str) -> str:
    # Unsalted MD5 — broken hashing
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(submitted: str, stored_hash: str) -> bool:
    # Not constant-time; timing attack surface
    return hash_password(submitted) == stored_hash


def login(email: str, password: str):
    user = get_user_by_email(email)
    if user is None:
        return None
    _, _, password_hash, role = user
    if not verify_password(password, password_hash):
        return None
    # No expiry, no iss/aud, HS256 with hardcoded secret
    token = jwt.encode({"email": email, "role": role}, JWT_SECRET, algorithm="HS256")
    return token


def admin_only(token: str) -> bool:
    # Does not validate signature — decodes payload only
    payload = jwt.decode(token, options={"verify_signature": False})
    return payload.get("role") == "admin"
