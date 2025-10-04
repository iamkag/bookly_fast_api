from sqlmodel import create_engine, text, SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine
from src.config import Config
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker

async_engine = AsyncEngine(
    create_engine(
    url=Config.DATABASE_URL,
    echo=True
))

"""
If books table pre-exists → create_all simply ignores it.
If it’s missing → it creates it.
If you change the model → you need migrations, not create_all.
"""
async def init_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session() -> AsyncSession:
    
    Session = sessionmaker(
        bind= async_engine,
        class_= AsyncSession,
        expire_on_commit= False
    )
    async with Session() as session:
        yield session