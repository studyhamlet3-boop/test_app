from src.data.main_db import Database
from exceptions import UserAlreadyExistsError

async def insert_user_db(email: str, password: str): # Inserts a new user record into the users table: returns None: raises UserAlreadyExistsError
    async with Database.pool.acquire() as conn:
        # Pass the record_id variable into the query
        async with conn.transaction(): # Start a transaction
            existing_user = await conn.fetchrow('SELECT email FROM users WHERE email = $1', email) # Check if the email already exists
            if existing_user:
                # Handle the case where the user already exists
                raise UserAlreadyExistsError()
            
            await conn.execute(
                '''
                INSERT INTO users (email, password_hash)
                VALUES ($1, $2)
                ''',
                email,
                password
            )
async def get_user_info_by_email(email: str): #Returns users everything by email: returns dict or None
    async with Database.pool.acquire() as conn:
        user = await conn.fetchrow('SELECT * FROM users WHERE email = $1', email)
        user_id = str(user['id'])#?<------------ Needs Research
        return {'id': user_id, 'email': user['email'], 'password': user['password_hash'], 'verified': user['is_verified']} if user else None
    



async def revoke_token_by_id(id: str, status: bool): #! UUID, Attention to the naming
     async with Database.pool.acquire() as conn:
        await conn.execute('UPDATE tokens SET verified = $2 WHERE id = $1;', id, not status) #?<------------ Pattern

async def revoke_token_by_user_id(id: str, status: bool): #! UUID, Attention to the naming
     async with Database.pool.acquire() as conn:
        await conn.execute('UPDATE tokens SET verified = $2 WHERE user_id = $1;', id, not status) #?<------------ Pattern

async def get_token_info_by_id(id: str): #! UUID
    async with Database.pool.acquire() as conn:
        token = await conn.fetchrow('SELECT * FROM tokens WHERE id = $1', id)
        return {'id': str(token['id']), 'user_id': str(token['user_id']), 'verified': token['verified'], 'exp': token['exp']} if token else None

async def token_cleanup(): #! UUID
    async with Database.pool.acquire() as conn:
        await conn.execute('DELETE FROM tokens WHERE exp < NOW();')