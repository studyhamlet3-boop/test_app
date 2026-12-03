from src.data.auth_db import revoke_token_by_user_id
from src.data.auth_db import token_cleanup

async def revoke_user(id: str): # returns token, raises UserAlreadyExistsError
    await revoke_token_by_user_id(id, True)
    await token_cleanup()