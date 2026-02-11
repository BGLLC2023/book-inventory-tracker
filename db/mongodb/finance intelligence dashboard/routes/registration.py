from fastapi import APIRouter, Depends, HTTPException, status
from database.db import get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from security.passwords import get_password_hash
from models.models import User
from schemas.user_schemas import UserBase,UserRead, UserCreate
from sqlalchemy import exc



router = APIRouter()


@router.post('/sign-up', response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def sign_up(user_create: UserCreate, session: AsyncSession = Depends(get_async_session)):

  hashed_password = get_password_hash(user_create.password)
  user = User(**user_create.model_dump(exclude={'password'}), hashed_password=hashed_password)
  

  try:
    session.add(user)
    await session.commit()
    await session.refresh(user)
  except exc.IntegrityError:
    #attempted to insert something into the database that goes against its rules
    await session.rollback()
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
  
  return user





