from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import APIKeyHeader
from contextlib import asynccontextmanager
from db import get_session, engine
from models import Base
from password import get_password_hash
from schema import UserRead, UserCreate
from sqlalchemy.ext.asyncio import AsyncSession
from models import User, AccessToken
from sqlalchemy import exc, select
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timezone
from authenticate import authenticate, create_access_token



@asynccontextmanager


async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
      await conn.run_sync(Base.metadata.create_all)
      yield
  


API_TOKEN = "SECRET_API_KEY"

app = FastAPI(lifespan=lifespan)

api_key_header = APIKeyHeader(name='token')


async def api_token(token: str = Depends(APIKeyHeader(name='token'))):
   if token != API_TOKEN:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
  

@app.get('/protected_route', dependencies=[Depends(api_token)])
async def protected_route(token: str = Depends(api_key_header)):
  return {'hello':'world'}


@app.post('/register', status_code=status.HTTP_201_CREATED, response_model=UserRead)
async def register(user_create: UserCreate, session: AsyncSession = Depends(get_session)):
   hashed_password = get_password_hash(user_create.password)
   user = User(**user_create.model_dump(exclude={"password"}), hashed_password=hashed_password)

   try:
      session.add(user)
      await session.commit()
   except exc.IntegrityError:
      raise HTTPException(
         status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exist"
      )
   return user


@app.post('/token')
async def create_token(
   form_data: OAuth2PasswordRequestForm = Depends(OAuth2PasswordRequestForm),
   session: AsyncSession = Depends(get_session)

):
   email = form_data.username
   password =  form_data.password
   user = await authenticate(email, password, session)

   if not user:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
   
   token = await create_access_token(user, session)

   return {"access_token": token.access_token , 'token_type': 'bearer'}


async def get_current_user(token: str = Depends(OAuth2PasswordBearer(tokenUrl='/token')), session: AsyncSession = Depends(get_session)):
   query = select(AccessToken).where(
      AccessToken.access_token == token,
      AccessToken.expiration_date >= datetime.now(tz=timezone.utc)


   )

   result = await session.execute(query)
   access_token: AccessToken | None = result.scalar_one_or_none()

   if access_token is None:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
   


   return access_token.user 


@app.get('protected-route', response_class=UserRead)
async def protected_route(user: User = Depends(get_current_user)):
   return user


