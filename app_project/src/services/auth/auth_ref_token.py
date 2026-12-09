from datetime import datetime, timedelta, timezone
from exceptions import InvalidTokenError, TokenExpiredError
import secrets
import hashlib
from src.data.auth_db import insert_token_db


ACCESS_TTL = timedelta(minutes=30)

async def create_ref_token(user_id: str) -> str:

    now = datetime.now(timezone.utc)
    exp = now + timedelta(days=7)  # Refresh token valid for 7 days

    refresh_token_raw = secrets.token_urlsafe(32)
    refresh_token_hash = hashlib.sha256(refresh_token_raw.encode()).hexdigest()

    await insert_token_db(user_id, refresh_token_hash, exp)

    return refresh_token_hash

