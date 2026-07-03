import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

# Important: import all models to ensure they are registered in Base.metadata
from app.database.base import Base
import app.database.models  # noqa

# In-memory SQLite for testing
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

engine = create_async_engine(
    TEST_DATABASE_URL,
    echo=False,
    future=True,
    pool_pre_ping=True
)

TestingSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

@pytest_asyncio.fixture(scope="function", autouse=True)
async def setup_db():
    """Create fresh database tables for each test."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

from main import app
from app.dependencies.database import get_db

@pytest_asyncio.fixture(scope="function")
async def db_session() -> AsyncSession:
    """Provide a clean database session for a test."""
    async with TestingSessionLocal() as session:
        # Override the app dependency so the API uses the same session
        async def override_get_db():
            yield session
            
        app.dependency_overrides[get_db] = override_get_db
        yield session
        app.dependency_overrides.clear()
