from typing import Annotated

from fastapi import Depends
from sqlmodel import SQLModel, create_engine, Session

from app.config import settings


engine = create_engine(
    settings.DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)


def create_db_and_tables():

    SQLModel.metadata.create_all(engine)


def get_session():

    with Session(engine) as session:

        yield session

Database = Annotated[Session, Depends(get_session)]

# from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

# from .config import settings

# from typing import Annotated
# from fastapi import Depends

# DATABASE_URL = settings.DATABASE_URL

# print("database url", DATABASE_URL)

# engine = create_async_engine(url = DATABASE_URL, echo = True)

# AsyncSessionLocal = async_sessionmaker(
#     bind = engine,
#     class_ = AsyncSession,
#     expire_on_commit = False
# )

# async def get_session():
#     async with AsyncSessionLocal as session:
#         yield session   

# Database = Annotated[AsyncSession, Depends(get_session)]


