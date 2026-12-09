from src.data.main_db import Database
from exceptions import UserAlreadyExistsError
from datetime import datetime
import hashlib

async def insert_user_db(email: str, password: str): #! <-----------problems: password hashing, race conditions, email validation, error handling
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
        return {'id': str(user['id']), 'email': user['email'], 'password': user['password_hash'], 'verified': user['is_verified']} if user else None
    


async def insert_token_db(user_id: str, jti: str, exp: datetime) -> None:
    """Insert a new token record into the tokens table.

    Args:
        user_id: UUID of the user the token belongs to.
        jti: Unique token identifier, stored in the tokens table.
        exp: Expiry time of the token.

    Raises:
        asyncpg.PostgresError: If the insert fails.
        Exception: Pool errors and timeouts propagate unchanged.
    """
    async with Database.pool.acquire() as conn:
        await conn.execute(
            """
            INSERT INTO tokens (user_id, jti, exp)
            VALUES ($1, $2, $3)
            """,
            user_id,
            jti,
            exp,
        )

async def revoke_token_by_id(jti: str):
    async with Database.pool.acquire() as conn:
        await conn.execute("DELETE FROM tokens WHERE jti = $1", jti)

async def revoke_token_by_user_id(user_id: str):
    async with Database.pool.acquire() as conn:
        await conn.execute("DELETE FROM tokens WHERE user_id = $1", user_id)

async def get_token_info_by_jti(raw_ref_token: str):
    async with Database.pool.acquire() as conn:
        hashed_token = hashlib.sha256(raw_ref_token.encode()).hexdigest()
        token = await conn.fetchrow('SELECT * FROM tokens WHERE jti = $1', hashed_token)
        return {'jti': str(token['jti']), 'user_id': str(token['user_id']), 'exp': token['exp']} if token else None

async def token_cleanup():
    async with Database.pool.acquire() as conn:
        await conn.execute('DELETE FROM tokens WHERE exp < NOW();')