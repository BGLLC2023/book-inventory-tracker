import secrets
from datetime import datetime, timedelta
from sqlalchemy import select
from models.models import AccessToken
from fastapi import HTTPException, status

def generate_token():
    return secrets.token_urlsafe(32)

def get_expiration_date():
    return datetime.utcnow() + timedelta(hours=24)


async def get_user_token(session, token):
    query = select(AccessToken).where(
        AccessToken.access_token == token
    )
    result = await session.execute(query)
    access_token: AccessToken | None = result.scalar_one_or_none()

    if access_token is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    user_id = access_token.user_id

    return user_id

