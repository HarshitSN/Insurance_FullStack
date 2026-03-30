"""
Unit tests for app.models.policy module.

Tests the Policy model including:
- Model structure and fields
- PolicyType enum
- Default values
- Field constraints
- Relationships
- Boundary value testing
"""
import pytest
from datetime import datetime
from sqlalchemy import inspect
import enum


def test_policy_type_enum_exists():
    """Test that PolicyType enum can be imported."""
    from app.models.policy import PolicyType

    assert PolicyType is not None
    assert issubclass(PolicyType, str)
    assert issubclass(PolicyType, enum.Enum)


def test_policy_type_enum_values():
    """Test PolicyType enum has correct values."""
    from app.models.policy import PolicyType

    assert PolicyType.health.value == "health"
    assert PolicyType.vehicle.value == "vehicle"
    assert PolicyType.life.value == "life"


def test_policy_type_enum_members():
    """Test PolicyType enum has correct members."""
    from app.models.policy import PolicyType

    members = [member.name for member in PolicyType]

    assert "health" in members
    assert "vehicle" in members
    assert "life" in members
    assert len(members) == 3


def test_policy_model_exists():
    """Test that Policy model can be imported."""
    from app.models.policy import Policy

    assert Policy is not None


def test_policy_model_tablename():
    """Test that Policy model has correct table name."""
    from app.models.policy import Policy

    assert Policy.__tablename__ == "policies"


def test_policy_model_fields():
    """Test that Policy model has all expected fields."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    column_names = [column.key for column in mapper.columns]

    expected_fields = [
        'id', 'user_id', 'policy_type', 'premium', 'coverage_amount',
        'start_date', 'end_date', 'is_active', 'created_at', 'updated_at'
    ]

    for field in expected_fields:
        assert field in column_names, f"Field {field} not found in Policy model"


def test_policy_id_field_properties():
    """Test Policy.id field properties."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    id_column = mapper.columns['id']

    assert id_column.primary_key is True
    assert id_column.index is True


def test_policy_user_id_field_properties():
    """Test Policy.user_id field properties."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    user_id_column = mapper.columns['user_id']

    assert user_id_column.nullable is False
    # Check foreign key constraint
    assert len(user_id_column.foreign_keys) > 0


def test_policy_type_field_properties():
    """Test Policy.policy_type field properties."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    policy_type_column = mapper.columns['policy_type']

    assert policy_type_column.nullable is False
    assert policy_type_column.type.length == 50


def test_policy_premium_field_properties():
    """Test Policy.premium field properties."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    premium_column = mapper.columns['premium']

    assert premium_column.nullable is False
    assert premium_column.type.python_type == float


def test_policy_coverage_amount_field_properties():
    """Test Policy.coverage_amount field properties."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    coverage_column = mapper.columns['coverage_amount']

    assert coverage_column.nullable is False
    assert coverage_column.type.python_type == float


def test_policy_start_date_field_properties():
    """Test Policy.start_date field properties."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    start_date_column = mapper.columns['start_date']

    assert start_date_column.nullable is False


def test_policy_end_date_field_properties():
    """Test Policy.end_date field properties."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    end_date_column = mapper.columns['end_date']

    assert end_date_column.nullable is False


def test_policy_is_active_field_properties():
    """Test Policy.is_active field properties and default value."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    is_active_column = mapper.columns['is_active']

    assert is_active_column.default.arg is True


def test_policy_relationships():
    """Test that Policy model has expected relationships."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    relationships = [rel.key for rel in mapper.relationships]

    assert 'user' in relationships
    assert 'claims' in relationships
    assert 'payments' in relationships


def test_policy_user_relationship_properties():
    """Test Policy.user relationship configuration."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    user_rel = mapper.relationships['user']

    assert user_rel.back_populates == 'policies'


def test_policy_claims_relationship_properties():
    """Test Policy.claims relationship configuration."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    claims_rel = mapper.relationships['claims']

    assert claims_rel.back_populates == 'policy'
    assert 'delete-orphan' in str(claims_rel.cascade)


def test_policy_payments_relationship_properties():
    """Test Policy.payments relationship configuration."""
    from app.models.policy import Policy

    mapper = inspect(Policy)
    payments_rel = mapper.relationships['payments']

    assert payments_rel.back_populates == 'policy'
    assert 'delete-orphan' in str(payments_rel.cascade)


@pytest.mark.asyncio
async def test_create_policy_instance(async_db_session):
    """Test creating a Policy instance."""
    from app.models.policy import Policy
    from app.models.user import User
    from datetime import datetime, timedelta

    # Create a user first
    user = User(
        email="policyowner@example.com",
        hashed_password="hashed_password"
    )
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    # Create policy
    start = datetime.utcnow()
    end = start + timedelta(days=365)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=start,
        end_date=end
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.id is not None
    assert policy.user_id == user.id
    assert policy.policy_type == "health"
    assert policy.premium == 1000.0
    assert policy.coverage_amount == 50000.0
    assert policy.is_active is True


@pytest.mark.asyncio
async def test_policy_default_is_active(async_db_session):
    """Test Policy gets default is_active when not specified."""
    from app.models.policy import Policy
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    start = datetime.utcnow()
    end = start + timedelta(days=365)

    policy = Policy(
        user_id=user.id,
        policy_type="vehicle",
        premium=500.0,
        coverage_amount=25000.0,
        start_date=start,
        end_date=end
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.is_active is True


@pytest.mark.asyncio
async def test_policy_type_health(async_db_session):
    """Test Policy with health type."""
    from app.models.policy import Policy, PolicyType
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type=PolicyType.health.value,
        premium=1200.0,
        coverage_amount=100000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.policy_type == "health"


@pytest.mark.asyncio
async def test_policy_type_vehicle(async_db_session):
    """Test Policy with vehicle type."""
    from app.models.policy import Policy, PolicyType
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type=PolicyType.vehicle.value,
        premium=800.0,
        coverage_amount=30000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.policy_type == "vehicle"


@pytest.mark.asyncio
async def test_policy_type_life(async_db_session):
    """Test Policy with life type."""
    from app.models.policy import Policy, PolicyType
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type=PolicyType.life.value,
        premium=2000.0,
        coverage_amount=500000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.policy_type == "life"


@pytest.mark.asyncio
async def test_policy_premium_boundary_zero(async_db_session):
    """Test Policy with zero premium (boundary value)."""
    from app.models.policy import Policy
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=0.0,
        coverage_amount=10000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.premium == 0.0


@pytest.mark.asyncio
async def test_policy_premium_boundary_large(async_db_session):
    """Test Policy with very large premium (boundary value)."""
    from app.models.policy import Policy
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    large_premium = 999999999.99

    policy = Policy(
        user_id=user.id,
        policy_type="life",
        premium=large_premium,
        coverage_amount=1000000000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.premium == large_premium


@pytest.mark.asyncio
async def test_policy_coverage_boundary_zero(async_db_session):
    """Test Policy with zero coverage amount (boundary value)."""
    from app.models.policy import Policy
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=100.0,
        coverage_amount=0.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.coverage_amount == 0.0


@pytest.mark.asyncio
async def test_policy_is_active_false(async_db_session):
    """Test Policy with is_active set to False."""
    from app.models.policy import Policy
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=500.0,
        coverage_amount=20000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365),
        is_active=False
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.is_active is False


@pytest.mark.asyncio
async def test_policy_created_at_auto_set(async_db_session):
    """Test Policy.created_at is automatically set."""
    from app.models.policy import Policy
    from app.models.user import User
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=500.0,
        coverage_amount=20000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )

    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    assert policy.created_at is not None
    assert isinstance(policy.created_at, datetime)


def test_policy_model_inherits_from_base():
    """Test that Policy model inherits from Base."""
    from app.models.policy import Policy
    from app.db.session import Base

    assert issubclass(Policy, Base.__class__)
