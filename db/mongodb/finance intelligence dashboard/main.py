from fastapi import FastAPI,Depends
from contextlib import asynccontextmanager
from database.db import get_async_session, engine
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase
from routes.registration import router as registration_route
from routes.login import router as login_route
from models.models import Base
from routes.user import router as user_route
from routes.campaign import router as campaign_route
from routes.channel import router as channel_route
from routes.summary import router as summary_route
from sqlalchemy import delete
from models.models import PerformanceLog, Channel, Campaign, User, AccessToken



# greenlet error is when to do aysnc work outside of a compatible context

# function to create all tables in db
async def create_all_tables():
  async with engine.begin() as conn:
      await conn.run_sync(Base.metadata.create_all)
  

@asynccontextmanager
async def lifespan(app:FastAPI):
     async with engine.begin() as conn:
      await conn.run_sync(Base.metadata.create_all)
      #must use yield to finish the start up
      yield



app = FastAPI(lifespan=lifespan)

app.include_router(registration_route)
app.include_router(login_route)
app.include_router(user_route)
app.include_router(campaign_route)
app.include_router(channel_route)
app.include_router(summary_route)

@app.get('/delete')

async def clear_all_tables(session: AsyncSession = Depends(get_async_session)):
    await session.execute(delete(PerformanceLog))
    await session.execute(delete(Channel))
    await session.execute(delete(Campaign))
    await session.execute(delete(User))
    await session.execute(delete(AccessToken))
    await session.commit()
