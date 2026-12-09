from exceptions import invalidCredentials
from src.data.auth_db import get_token_info_by_jti
from .gen_token import create_token
from .gen_ref_token import create_ref_token

async def refresh_token(token_raw):
    token_info = await get_token_info_by_jti(token_raw)
    if token_info is None:
        raise invalidCredentials()
    else:
        user_id = token_info['user_id']
        token = await create_token(user_id, [])
        ref_token = await create_ref_token(user_id)
        if not token or not ref_token:
            raise Exception("Token generation failed")

    return token, ref_token