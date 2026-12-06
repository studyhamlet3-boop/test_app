from exceptions import invalidCredentials
from src.data.auth_db import get_user_info_by_email
from .gen_token import create_token

async def login_user(email, password):
    user = await get_user_info_by_email(email)
    print("milestone")
    if user is None:
        print("user not found")
        raise invalidCredentials()
    if user['password'] != password:
        print("password is wrong")
        raise invalidCredentials()
    # if not user['verified']:
    #     print("not verified")
    #     raise invalidCredentials()
    
    token = await create_token(user['id'], [])
    return token