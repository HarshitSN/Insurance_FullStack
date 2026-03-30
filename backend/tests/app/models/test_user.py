"""
Unit tests for app.models.user module.

Tests the User model including:
- Model structure and fields
- Default values
- Field constraints
- Relationships
- Boundary value testing
"""
import pytest
from datetime import datetime
from sqlalchemy import inspect


def test_user_model_exists():
    """Test that User model can be imported."""
    from app.models.user import User

    assert User is not None


def test_user_model_tablename():
    """Test that User model has correct table name."""
    from app.models.user import User

    assert User.__tablename__ == "users"


def test_user_model_fields():
    """Test that User model has all expected fields."""
    from app.models.user import User

    # Get model columns
    mapper = inspect(User)
    column_names = [column.key for column in mapper.columns]

    expected_fields = [
        'id', 'email', 'hashed_password', 'role',
        'is_active', 'created_at', 'updated_at'
    ]

    for field in expected_fields:
        assert field in column_names, f"Field {field} not found in User model"


def test_user_id_field_properties():
    """Test User.id field properties."""
    from app.models.user import User

    mapper = inspect(User)
    id_column = mapper.columns['id']

    assert id_column.primary_key is True
    assert id_column.index is True
    assert id_column.type.python_type == int


def test_user_email_field_properties():
    """Test User.email field properties."""
    from app.models.user import User

    mapper = inspect(User)
    email_column = mapper.columns['email']

    assert email_column.unique is True
    assert email_column.index is True
    assert email_column.nullable is False
    assert email_column.type.length == 255


def test_user_hashed_password_field_properties():
    """Test User.hashed_password field properties."""
    from app.models.user import User

    mapper = inspect(User)
    password_column = mapper.columns['hashed_password']

    assert password_column.nullable is False
    assert password_column.type.length == 255


def test_user_role_field_properties():
    """Test User.role field properties and default value."""
    from app.models.user import User

    mapper = inspect(User)
    role_column = mapper.columns['role']

    assert role_column.default.arg == "customer"
    assert role_column.type.length == 50


def test_user_is_active_field_properties():
    """Test User.is_active field properties and default value."""
    from app.models.user import User

    mapper = inspect(User)
    is_active_column = mapper.columns['is_active']

    assert is_active_column.default.arg is True


def test_user_created_at_field_properties():
    """Test User.created_at field has server default."""
    from app.models.user import User

    mapper = inspect(User)
    created_at_column = mapper.columns['created_at']

    assert created_at_column.server_default is not None


def test_user_updated_at_field_properties():
    """Test User.updated_at field has onupdate."""
    from app.models.user import User

    mapper = inspect(User)
    updated_at_column = mapper.columns['updated_at']

    assert updated_at_column.onupdate is not None


def test_user_relationships():
    """Test that User model has expected relationships."""
    from app.models.user import User

    mapper = inspect(User)
    relationships = [rel.key for rel in mapper.relationships]

    assert 'policies' in relationships
    assert 'claims' in relationships


def test_user_policies_relationship_properties():
    """Test User.policies relationship configuration."""
    from app.models.user import User

    mapper = inspect(User)
    policies_rel = mapper.relationships['policies']

    assert policies_rel.back_populates == 'user'
    # Check cascade includes delete-orphan
    assert 'delete-orphan' in str(policies_rel.cascade)


def test_user_claims_relationship_properties():
    """Test User.claims relationship configuration."""
    from app.models.user import User

    mapper = inspect(User)
    claims_rel = mapper.relationships['claims']

    assert claims_rel.back_populates == 'user'
    assert 'delete-orphan' in str(claims_rel.cascade)


@pytest.mark.asyncio
async def test_create_user_instance(async_db_session):
    """Test creating a User instance."""
    from app.models.user import User

    user = User(
        email="test@example.com",
        hashed_password="hashed_password_123",
        role="customer"
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.id is not None
    assert user.email == "test@example.com"
    assert user.hashed_password == "hashed_password_123"
    assert user.role == "customer"
    assert user.is_active is True


@pytest.mark.asyncio
async def test_user_default_role(async_db_session):
    """Test User gets default role when not specified."""
    from app.models.user import User

    user = User(
        email="test@example.com",
        hashed_password="hashed_password_123"
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.role == "customer"


@pytest.mark.asyncio
async def test_user_default_is_active(async_db_session):
    """Test User gets default is_active when not specified."""
    from app.models.user import User

    user = User(
        email="test@example.com",
        hashed_password="hashed_password_123"
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.is_active is True


@pytest.mark.asyncio
async def test_user_created_at_auto_set(async_db_session):
    """Test User.created_at is automatically set."""
    from app.models.user import User

    user = User(
        email="test@example.com",
        hashed_password="hashed_password_123"
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.created_at is not None
    assert isinstance(user.created_at, datetime)


@pytest.mark.asyncio
async def test_user_role_variations(async_db_session):
    """Test User can be created with different roles."""
    from app.models.user import User

    roles = ['admin', 'agent', 'customer']

    for role in roles:
        user = User(
            email=f"{role}@example.com",
            hashed_password="hashed_password",
            role=role
        )

        async_db_session.add(user)
        await async_db_session.commit()
        await async_db_session.refresh(user)

        assert user.role == role


@pytest.mark.asyncio
async def test_user_is_active_false(async_db_session):
    """Test User can be created with is_active=False."""
    from app.models.user import User

    user = User(
        email="inactive@example.com",
        hashed_password="hashed_password",
        is_active=False
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.is_active is False


@pytest.mark.asyncio
async def test_user_email_boundary_empty(async_db_session):
    """Test User with very short email (boundary value)."""
    from app.models.user import User

    user = User(
        email="a@b.c",  # Minimal valid email
        hashed_password="hashed_password"
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.email == "a@b.c"


@pytest.mark.asyncio
async def test_user_email_boundary_long(async_db_session):
    """Test User with long email (boundary value)."""
    from app.models.user import User

    # Create an email close to 255 character limit
    long_email = "a" * 240 + "@example.com"  # ~252 characters

    user = User(
        email=long_email,
        hashed_password="hashed_password"
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.email == long_email


@pytest.mark.asyncio
async def test_user_role_boundary_empty(async_db_session):
    """Test User with empty role string."""
    from app.models.user import User

    user = User(
        email="test@example.com",
        hashed_password="hashed_password",
        role=""
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.role == ""


@pytest.mark.asyncio
async def test_user_role_boundary_long(async_db_session):
    """Test User with long role string (up to 50 chars)."""
    from app.models.user import User

    long_role = "a" * 50  # Maximum length

    user = User(
        email="test@example.com",
        hashed_password="hashed_password",
        role=long_role
    )

    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    assert user.role == long_role
    assert len(user.role) == 50


def test_user_model_inherits_from_base():
    """Test that User model inherits from Base."""
    from app.models.user import User
    from app.db.session import Base

    assert issubclass(User, Base.__class__)
