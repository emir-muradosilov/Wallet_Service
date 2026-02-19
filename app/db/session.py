from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.db.config import settings

# Async Engine
async_engine = create_async_engine(
    url=settings.database_url,
    echo=False,
)

# Async session maker, чтобы сессия не истекала после коммита
AsyncSessionLocal = async_sessionmaker(async_engine, expire_on_commit=False)

# Зависимость FastAPI
async def async_get_db():
    async with AsyncSessionLocal() as session:
        yield session
