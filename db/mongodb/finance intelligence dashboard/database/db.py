from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select


#CREATE DATABASE LOCATION FOR SQLITE
SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./metrics.db"


engine = create_async_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False},)

async_session_maker = async_sessionmaker(bind=engine,expire_on_commit=False)

async def get_async_session():
  async with async_session_maker() as session:
    yield session


