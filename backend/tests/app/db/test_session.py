"""
Unit tests for app.db.session module.

Tests database session management including:
- Engine creation
- Session maker configuration
- get_db generator function
- Base model declaration
"""
import pytest
from unittest.mock import patch, MagicMock, AsyncMock
from sqlalchemy.ext.asyncio import AsyncSession, AsyncEngine
from sqlalchemy.orm import DeclarativeMeta


def test_engine_creation(mock_settings):
    """Test that async engine is created with correct configuration."""
    from app.db.session import engine

    assert engine is not None
    assert isinstance(engine, AsyncEngine)


def test_async_session_local_configuration(mock_settings):
    """Test AsyncSessionLocal is configured correctly."""
    from app.db.session import AsyncSessionLocal

    assert AsyncSessionLocal is not None
    # Verify session factory configuration
    assert AsyncSessionLocal.kw.get('expire_on_commit') is False
    assert AsyncSessionLocal.kw.get('autoflush') is False


def test_base_declarative_base():
    """Test that Base is a valid declarative base."""
    from app.db.session import Base

    assert Base is not None
    # Verify Base is a DeclarativeMeta
    assert isinstance(Base, DeclarativeMeta)


@pytest.mark.asyncio
async def test_get_db_yields_session():
    """Test that get_db yields an AsyncSession."""
    from app.db.session import get_db

    # Mock AsyncSessionLocal context manager
    with patch('app.db.session.AsyncSessionLocal') as mock_session_maker:
        mock_session = AsyncMock(spec=AsyncSession)
        mock_session_maker.return_value.__aenter__.return_value = mock_session

        # Call get_db generator
        async for session in get_db():
            assert session is mock_session
            # Verify it yields an AsyncSession
            break


@pytest.mark.asyncio
async def test_get_db_closes_session_after_use():
    """Test that get_db properly closes session after use."""
    from app.db.session import get_db

    mock_session = AsyncMock(spec=AsyncSession)

    with patch('app.db.session.AsyncSessionLocal') as mock_session_maker:
        mock_session_maker.return_value.__aenter__.return_value = mock_session
        mock_session_maker.return_value.__aexit__ = AsyncMock()

        # Use get_db in async context
        async for session in get_db():
            pass

        # Verify session context was entered and exited
        mock_session_maker.return_value.__aenter__.assert_called_once()
        mock_session_maker.return_value.__aexit__.assert_called_once()


@pytest.mark.asyncio
async def test_get_db_exception_handling():
    """Test that get_db properly handles exceptions and closes session."""
    from app.db.session import get_db

    mock_session = AsyncMock(spec=AsyncSession)

    with patch('app.db.session.AsyncSessionLocal') as mock_session_maker:
        mock_session_maker.return_value.__aenter__.return_value = mock_session
        mock_exit = AsyncMock()
        mock_session_maker.return_value.__aexit__ = mock_exit

        try:
            async for session in get_db():
                # Simulate an exception during session use
                raise ValueError("Test exception")
        except ValueError:
            pass

        # Verify session cleanup was called even after exception
        mock_exit.assert_called_once()


def test_engine_echo_disabled(mock_settings):
    """Test that database engine echo is disabled."""
    from app.db.session import engine

    # Echo should be False for production
    assert engine.echo is False


def test_base_metadata_exists():
    """Test that Base has metadata attribute."""
    from app.db.session import Base

    assert hasattr(Base, 'metadata')
    assert Base.metadata is not None


def test_base_can_be_used_for_table_definition():
    """Test that Base can be used to define a simple table."""
    from app.db.session import Base
    from sqlalchemy import Column, Integer, String

    # Create a test model class
    class TestModel(Base):
        __tablename__ = "test_table"
        id = Column(Integer, primary_key=True)
        name = Column(String(50))

    # Verify model was created successfully
    assert TestModel.__tablename__ == "test_table"
    assert hasattr(TestModel, 'id')
    assert hasattr(TestModel, 'name')


def test_session_maker_class_is_async_session():
    """Test that AsyncSessionLocal creates AsyncSession instances."""
    from app.db.session import AsyncSessionLocal

    # Verify the class_ parameter is AsyncSession
    assert AsyncSessionLocal.kw.get('class_') == AsyncSession


@pytest.mark.asyncio
async def test_get_db_single_use():
    """Test that get_db is a generator that yields exactly once."""
    from app.db.session import get_db

    mock_session = AsyncMock(spec=AsyncSession)

    with patch('app.db.session.AsyncSessionLocal') as mock_session_maker:
        mock_session_maker.return_value.__aenter__.return_value = mock_session

        yield_count = 0
        async for session in get_db():
            yield_count += 1

        # Should yield exactly once
        assert yield_count == 1


@pytest.mark.asyncio
async def test_get_db_returns_new_session_each_call():
    """Test that each call to get_db creates a new session."""
    from app.db.session import get_db

    with patch('app.db.session.AsyncSessionLocal') as mock_session_maker:
        mock_session1 = AsyncMock(spec=AsyncSession)
        mock_session2 = AsyncMock(spec=AsyncSession)

        # Configure mock to return different sessions on subsequent calls
        mock_session_maker.return_value.__aenter__.side_effect = [mock_session1, mock_session2]

        # First call
        async for session1 in get_db():
            pass

        # Second call
        async for session2 in get_db():
            pass

        # AsyncSessionLocal should be called twice
        assert mock_session_maker.call_count == 2


def test_database_url_used_from_settings(mock_settings):
    """Test that engine is created with DATABASE_URL from settings."""
    with patch('app.db.session.create_async_engine') as mock_create_engine:
        # Re-import to trigger engine creation with mock
        import importlib
        import app.db.session
        importlib.reload(app.db.session)

        # Verify create_async_engine was called with settings.DATABASE_URL
        mock_create_engine.assert_called_once()
        call_args = mock_create_engine.call_args
        assert mock_settings.DATABASE_URL in str(call_args)
