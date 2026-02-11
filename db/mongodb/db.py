from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession


DATABASE_URL = "sqlite+aiosqlite:///./app.db"


engine = create_async_engine(DATABASE_URL)

async_session = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)


## function for opening the db session will use context manager to create db if no already existing

async def get_session():
  async with async_session() as session:
    yield session
