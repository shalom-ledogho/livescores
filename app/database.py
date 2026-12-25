from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from .config import settings

from typing import Annotated
from fastapi import Depends

DATABASE_URL = settings.DATABASE_URL

print("database url", DATABASE_URL)


