"""
Pytest configuration and fixtures for backend tests.
"""
import pytest
from unittest.mock import MagicMock, AsyncMock, patch
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.pool import StaticPool
from app.db.session import Base


@pytest.fixture
def mock_settings():
    """Mock settings fixture."""
    with patch("app.core.config.settings") as mock:
        mock.PROJECT_NAME = "Test Insurance Platform"
        mock.API_V1_STR = "/api/v1"
        mock.SECRET_KEY = "test_secret_key_for_testing_only"
        mock.ACCESS_TOKEN_EXPIRE_MINUTES = 60
        mock.CORS_ORIGINS = "http://localhost:3000"
        mock.DATABASE_URL = "postgresql+asyncpg://test:test@localhost/test_db"
        yield mock


@pytest.fixture
async def async_db_engine():
    """Create an async in-memory SQLite engine for testing."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()


@pytest.fixture
async def async_db_session(async_db_engine):
    """Create an async database session for testing."""
    async_session = async_sessionmaker(
        async_db_engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )

    async with async_session() as session:
        yield session
