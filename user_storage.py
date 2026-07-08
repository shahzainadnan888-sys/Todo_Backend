import hashlib
import json
import secrets
from pathlib import Path

USERS_FILE = Path(__file__).parent / "user.json"

_HASH_NAME = "sha256"
_ITERATIONS = 200_000


def _load_users() -> list[dict]:
    if not USERS_FILE.exists():
        return []
    with USERS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def _save_users(users: list[dict]) -> None:
    with USERS_FILE.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=2)


def _hash_password(password: str, salt: str) -> str:
    derived = hashlib.pbkdf2_hmac(
        _HASH_NAME, password.encode("utf-8"), bytes.fromhex(salt), _ITERATIONS
    )
    return derived.hex()


def get_user(username: str) -> dict | None:
    for user in _load_users():
        if user["username"] == username:
            return user
    return None


def create_user(username: str, password: str) -> dict | None:
    users = _load_users()
    if any(user["username"] == username for user in users):
        return None

    next_id = max((user["id"] for user in users), default=0) + 1
    salt = secrets.token_hex(16)
    user = {
        "id": next_id,
        "username": username,
        "salt": salt,
        "password_hash": _hash_password(password, salt),
        "token": secrets.token_hex(32),
    }
    users.append(user)
    _save_users(users)
    return user


def verify_credentials(username: str, password: str) -> dict | None:
    user = get_user(username)
    if user is None:
        return None
    expected = user["password_hash"]
    candidate = _hash_password(password, user["salt"])
    if not secrets.compare_digest(expected, candidate):
        return None
    return user


def get_user_by_token(token: str) -> dict | None:
    for user in _load_users():
        if secrets.compare_digest(user["token"], token):
            return user
    return None
