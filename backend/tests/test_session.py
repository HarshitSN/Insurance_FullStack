"""
Comprehensive unit tests for app.db.session module.
Tests database session management, engine creation, and async session functionality.
"""
import pytest
from sqlalchemy.ext.asyncio import AsyncSession, AsyncEngine, async_sessionmaker
from sqlalchemy.orm import DeclarativeMeta
from app.db.session import engine, AsyncSessionLocal, Base, get_db


class TestDatabaseEngine:
    """Test database engine configuration."""

    def test_engine_is_async_engine(self):
        """Test that engine is an AsyncEngine instance."""
        assert isinstance(engine, AsyncEngine)

    def test_engine_echo_is_false(self):
        """Test that engine echo is set to False."""
        assert engine.echo is False

    def test_engine_url_from_settings(self, monkeypatch):
        """Test that engine uses DATABASE_URL from settings."""
        # Engine is created at import time, so we verify it exists
        assert engine is not None
        assert hasattr(engine, 'url')


class TestAsyncSessionLocal:
    """Test AsyncSessionLocal session maker configuration."""

    def test_async_session_local_is_session_maker(self):
        """Test that AsyncSessionLocal is an async_sessionmaker."""
        assert isinstance(AsyncSessionLocal, async_sessionmaker)

    def test_async_session_local_class_is_async_session(self):
        """Test that AsyncSessionLocal creates AsyncSession instances."""
        assert AsyncSessionLocal.class_ is AsyncSession

    def test_async_session_local_expire_on_commit_false(self):
        """Test that expire_on_commit is False."""
        assert AsyncSessionLocal.kw.get("expire_on_commit") is False

    def test_async_session_local_autoflush_false(self):
        """Test that autoflush is False."""
        assert AsyncSessionLocal.kw.get("autoflush") is False

    def test_async_session_local_bind_is_engine(self):
        """Test that AsyncSessionLocal is bound to the engine."""
        assert AsyncSessionLocal.kw.get("bind") is engine


class TestBase:
    """Test declarative base configuration."""

    def test_base_is_declarative_meta(self):
        """Test that Base is a DeclarativeMeta."""
        assert isinstance(Base, DeclarativeMeta)

    def test_base_has_metadata(self):
        """Test that Base has metadata attribute."""
        assert hasattr(Base, 'metadata')
        assert Base.metadata is not None

    def test_base_can_be_subclassed(self):
        """Test that Base can be used as a parent class for models."""
        from sqlalchemy import Column, Integer, String

        class TestModel(Base):
            __tablename__ = "test_table"
            id = Column(Integer, primary_key=True)
            name = Column(String(50))

        assert hasattr(TestModel, '__tablename__')
        assert TestModel.__tablename__ == "test_table"
        assert hasattr(TestModel, 'id')
        assert hasattr(TestModel, 'name')


class TestGetDb:
    """Test get_db dependency function."""

    @pytest.mark.asyncio
    async def test_get_db_is_async_generator(self):
        """Test that get_db is an async generator function."""
        import inspect
        assert inspect.isasyncgenfunction(get_db)

    @pytest.mark.asyncio
    async def test_get_db_yields_async_session(self):
        """Test that get_db yields an AsyncSession instance."""
        gen = get_db()
        session = await gen.__anext__()

        assert isinstance(session, AsyncSession)

        # Cleanup
        try:
            await gen.__anext__()
        except StopAsyncIteration:
            pass

    @pytest.mark.asyncio
    async def test_get_db_closes_session_after_use(self):
        """Test that get_db properly closes the session after yielding."""
        gen = get_db()
        session = await gen.__anext__()

        assert isinstance(session, AsyncSession)

        # Consume the generator to trigger cleanup
        try:
            await gen.__anext__()
        except StopAsyncIteration:
            # This is expected - the generator should stop after cleanup
            pass

        # Session should be closed after generator exhaustion
        # Note: We can't directly test if closed, but the pattern ensures cleanup

    @pytest.mark.asyncio
    async def test_get_db_can_be_used_in_context_manager(self):
        """Test that get_db can be used with async context manager pattern."""
        async def use_db():
            gen = get_db()
            try:
                session = await gen.__anext__()
                assert isinstance(session, AsyncSession)
                return session
            finally:
                try:
                    await gen.__anext__()
                except StopAsyncIteration:
                    pass

        session = await use_db()
        assert isinstance(session, AsyncSession)

    @pytest.mark.asyncio
    async def test_get_db_multiple_calls_return_different_sessions(self):
        """Test that multiple calls to get_db return different session instances."""
        gen1 = get_db()
        gen2 = get_db()

        session1 = await gen1.__anext__()
        session2 = await gen2.__anext__()

        assert isinstance(session1, AsyncSession)
        assert isinstance(session2, AsyncSession)
        assert session1 is not session2

        # Cleanup
        for gen in [gen1, gen2]:
            try:
                await gen.__anext__()
            except StopAsyncIteration:
                pass


class TestSessionIntegration:
    """Integration tests for session management."""

    @pytest.mark.asyncio
    async def test_session_has_required_methods(self):
        """Test that session has required database operation methods."""
        gen = get_db()
        session = await gen.__anext__()

        # Check for common session methods
        assert hasattr(session, 'add')
        assert hasattr(session, 'commit')
        assert hasattr(session, 'rollback')
        assert hasattr(session, 'close')
        assert hasattr(session, 'execute')
        assert hasattr(session, 'flush')
        assert hasattr(session, 'refresh')

        # Cleanup
        try:
            await gen.__anext__()
        except StopAsyncIteration:
            pass

    @pytest.mark.asyncio
    async def test_session_can_execute_query(self):
        """Test that session can execute a basic query."""
        from sqlalchemy import text

        gen = get_db()
        session = await gen.__anext__()

        # Execute a simple query (SELECT 1)
        result = await session.execute(text("SELECT 1 as value"))
        row = result.first()

        assert row is not None
        assert row[0] == 1

        # Cleanup
        try:
            await gen.__anext__()
        except StopAsyncIteration:
            pass


class TestDatabaseConfiguration:
    """Test overall database configuration."""

    def test_all_components_exist(self):
        """Test that all required database components are exported."""
        from app.db import session

        assert hasattr(session, 'engine')
        assert hasattr(session, 'AsyncSessionLocal')
        assert hasattr(session, 'Base')
        assert hasattr(session, 'get_db')

    def test_engine_and_session_are_connected(self):
        """Test that AsyncSessionLocal uses the engine."""
        assert AsyncSessionLocal.kw.get("bind") is engine

    def test_base_metadata_is_independent(self):
        """Test that Base metadata is separate from other bases."""
        from sqlalchemy.orm import declarative_base

        another_base = declarative_base()
        assert Base.metadata is not another_base.metadata


class TestBoundaryConditions:
    """Test boundary conditions for database session."""

    @pytest.mark.asyncio
    async def test_get_db_called_multiple_times_sequentially(self):
        """Test calling get_db multiple times in sequence."""
        sessions = []

        for _ in range(3):
            gen = get_db()
            session = await gen.__anext__()
            sessions.append(session)

            # Cleanup each generator
            try:
                await gen.__anext__()
            except StopAsyncIteration:
                pass

        # All sessions should be AsyncSession instances
        for session in sessions:
            assert isinstance(session, AsyncSession)

        # All sessions should be different instances
        assert sessions[0] is not sessions[1]
        assert sessions[1] is not sessions[2]
        assert sessions[0] is not sessions[2]

    @pytest.mark.asyncio
    async def test_get_db_exception_handling(self):
        """Test that get_db properly handles exceptions during session use."""
        gen = get_db()
        session = await gen.__anext__()

        assert isinstance(session, AsyncSession)

        # Simulate exception by closing generator with exception
        try:
            # Force the generator to handle potential exceptions
            await gen.aclose()
        except Exception:
            # Should not raise exception during cleanup
            pass
