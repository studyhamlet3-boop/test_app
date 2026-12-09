from exceptions import invalidCredentials
from src.data.auth_db import get_user_info_by_email
from .gen_token import create_token
from .auth_ref_token import create_ref_token

async def login_user(email, password):
    user = await get_user_info_by_email(email)
    if user is None:
        print("user not found")
        raise invalidCredentials()
    if user['password'] != password:
        print("password is wrong")
        raise invalidCredentials()

    token = await create_token(user['id'], [])
    ref_token = await create_ref_token(user['id'])

    if not token or not ref_token:
        raise Exception("Token generation failed")

    return token, ref_token