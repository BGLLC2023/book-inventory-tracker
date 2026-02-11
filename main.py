from contextlib import asynccontextmanager
from fastapi import FastAPI
from db.database import engine
from models.models import Base
from routes.routes import router

## creates tables

#Only creates tables if they dont exist yet
async def create_all_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

## runs the above function at start of the progra,
@asynccontextmanager
async def lifespan(app:FastAPI):
    await create_all_tables()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router)