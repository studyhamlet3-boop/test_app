import jwt
import uuid
from datetime import datetime, timedelta, timezone
from typing import Sequence
from exceptions import InvalidTokenError, TokenExpiredError
import os
from src.data.auth_db import insert_token_db

SECRET_KEY = os.getenv("SECRET_KEY")


#?Old Token

ACCESS_TTL = timedelta(minutes=30)

def create_token(user_id: str, roles: Sequence[str]) -> str:
    now = datetime.now(timezone.utc)
    jti = str(uuid.uuid4())
    payload = {
        "sub": user_id,
        "roles": list(roles),
        "type": "access",   # stops refresh tokens being used as access tokens #? whats the difference?
        "iat": now,
        "exp": now + ACCESS_TTL,
        "iss": "Soma",
        "aud": "Soma Regist",
        "jti": jti   #! DB support required
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    if not token:
        raise Exception("Token gen failed")
    else:
        insert_token_db(user_id, jti, payload["exp"])  # Insert the token into the database
    return token


def decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"],
            issuer="Soma",
            audience="Soma Regist",
            options={"require": ["iat", "exp", "iss", "sub", "aud", "jti"]})
        return payload

    except jwt.ExpiredSignatureError:
        raise TokenExpiredError
    except jwt.InvalidTokenError:
        raise InvalidTokenError
    except jwt.MissingRequiredClaimError:
        raise InvalidTokenError