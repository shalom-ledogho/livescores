from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from .config import settings

from typing import Annotated
from fastapi import Depends

DATABASE_URL = settings.DATABASE_URL

print("database url", DATABASE_URL)

engine = create_async_engine(url = DATABASE_URL, echo = True)

AsyncSessionLocal = async_sessionmaker(
    bind = engine,
    class_ = AsyncSession,
    expire_on_commit = False
)

async def get_session():
    async with AsyncSessionLocal as session:
        yield session   

Database = Annotated[AsyncSession, Depends(get_session)]


