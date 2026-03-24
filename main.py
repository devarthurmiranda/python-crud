from fastapi import FastAPI
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession, AsyncEngine
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL= os.getenv("DATABASE_URL")

engine: AsyncEngine = create_async_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def get_db():
    async with SessionLocal() as session:
        yield session

app = FastAPI(
    title="LLM API",
    description="A simple API for LLMs",
    version="1.0.0",
)

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/llms/all")
async def get_all_llms(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(func.count()).select_from(LLM))
    count = result.scalar()
    return {"count": count}