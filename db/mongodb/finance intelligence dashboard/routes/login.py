from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from database.db import get_async_session
from security.auth import authenticate, create_access_token
from fastapi import HTTPException, status


router = APIRouter()

@router.post('/login')
async def create_token(
  form_data: OAuth2PasswordRequestForm = Depends(OAuth2PasswordRequestForm),
  session: AsyncSession = Depends(get_async_session)


):
  email = form_data.username
  password = form_data.password
  user = await authenticate(email, password=password, session=session)

  if not user:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
  token = await create_access_token(user, session)

  return {
        "access_token": token.access_token,
        "token_type": "bearer",
    }