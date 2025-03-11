"""Authentication and session management."""
import hashlib
import secrets
from functools import wraps
from flask import session, redirect, url_for, request

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100000)
    return f"{salt}${hashed.hex()}"

def verify_password(password: str, stored_hash: str) -> bool:
    salt, hash_val = stored_hash.split("$")
    test_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100000)
    return test_hash.hex() == hash_val

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get("role") != "admin":
            return {"error": "Unauthorized"}, 403
        return f(*args, **kwargs)
    return decorated
