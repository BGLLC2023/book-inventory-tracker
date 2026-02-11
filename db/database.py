from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from models.models import Book

#CREATE DATABASE LOCATION FOR SQLITE
SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./bookapp.db"
# CREATE DATABASE ENGINE/connection

#connect_args={"check_same_thread": False}) == multiple threads
engine = create_async_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# indiviaul session of db instance
async_session = async_sessionmaker(autocommit=False, autoflush=False, bind=engine)

# async def get_async_session():
#   #with context manager execute set up logic
#   async with async_session() as session:
#     #yield mean session remains open until end of request
#     yield session


async def get_db():
  #db beloe is the session
  db = async_session()
  try:
    #set up logic
    yield db
  finally:
    #shut down logic
    await db.close()

async def get_book_or_404(id:int, db: AsyncSession = Depends(get_db)):
  '''function for getting indivual books'''
  query = select(Book).where(Book.book_id == id)

  result = await db.execute(query)

  book = result.scalar_one_or_none()

  if book is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
  
  return book




    
