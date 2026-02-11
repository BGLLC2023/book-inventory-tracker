from fastapi import APIRouter, Depends, status,HTTPException
from models.models import User
from schemas.user_schemas import UserRead, UserUpdate
from database.db import get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import select
from models.models import AccessToken
from datetime import datetime, timezone
from security.tokens import get_user_token


from routes.auth_handler import oauth2_scheme


router = APIRouter()



@router.get('/profile', response_model=UserRead)
async def get_profile(token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_async_session)):
  query = select(AccessToken).where(
    AccessToken.access_token == token,
    AccessToken.expiration_date >= datetime.now(tz=timezone.utc)
  )

  result =  await session.execute(query)
  access_token:AccessToken | None = result.scalar_one_or_none()


 


  if access_token == None:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
  return access_token.user






@router.patch('/profile', response_model=UserRead)
async def update_profile(user_update: UserUpdate, token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_async_session)):
  
  user_id = await get_user_token(session, token)
  
  user = await session.get(User, user_id)

  if user == None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
  
  for field, value in user_update.model_dump(exclude_unset=True).items():
    setattr(user, field, value)
  await session.commit()
  await session.refresh(user)
  return user

  




