from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.models import User, AccessToken
from security.tokens import generate_token, get_expiration_date

from security.passwords import verify_password

async def authenticate(email: str, password: str, session: AsyncSession):
    stmt = select(User).where(User.email == email)
    result = await session.execute(stmt)
    user = result.scalar_one_or_none()

    if not user or verify_password(password, user.hashed_password) == False:
        return None

    return user


async def create_access_token(user: User, session: AsyncSession):
    token = AccessToken(
        access_token=generate_token(),
        user_id=user.id,
        expiration_date=get_expiration_date(),
    )
    session.add(token)
    await session.commit()
    return token
