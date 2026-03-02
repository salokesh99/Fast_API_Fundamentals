# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base


# DATABASE_URL = "sqlite:///./shop.db"


# engine = create_engine(DATABASE_URL, connect_args={"check_same_thread" : False})
# SessionLocal = sessionmaker(bind=engine)
# Base = declarative_base()


# == Async DB connection ========
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite+aiosqlite:///./shop.db"

engine = create_async_engine(DATABASE_URL)

AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

