from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import async_sessionmaker
from app.config import DB_PATH


DATABASE_URL = (
    f"sqlite+aiosqlite:///{DB_PATH}"
)

engine = create_async_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

Session = async_sessionmaker(
    engine,
    expire_on_commit=False
)