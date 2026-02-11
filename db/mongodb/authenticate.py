from sqlalchemy.ext.asyncio import AsyncSession
from models import User, AccessToken
from sqlalchemy import select
from db import get_session
from fastapi import Depends
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=['argon2'], deprecated='auto')

async def authenticate(email: str, password:str, session: AsyncSession):
  query = select(User).where(User.email == email)

  result = await session.execute(query)

  user: User | None = result.scalar_one_or_none()

  if user is None:
    return None
  
  if not pwd_context.verify(password, user.hashed_password ):
    return None
  return user


async def create_access_token(user: User, session: AsyncSession):
  access_token = AccessToken(user=user)

  session.add(access_token)

  await session.commit()

  return access_token