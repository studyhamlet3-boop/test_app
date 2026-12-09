from src.data.auth_db import insert_user_db
from src.data.auth_db import get_user_info_by_email
from .gen_token import create_token
from .auth_ref_token import create_ref_token

async def register_user(email: str, password: str): # returns token, raises UserAlreadyExistsError
    await insert_user_db(email, password) # can rise an exception

    user = await get_user_info_by_email(email)
    if user:
        user_id = user['id']
    else: raise Exception("The db has issues with finding the id")

    token = await create_token(user_id, [])
    ref_token = await create_ref_token(user['id'])

    if not token and not ref_token:
        raise Exception("Token generation failed")
    return token, ref_token