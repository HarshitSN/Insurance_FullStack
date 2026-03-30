"""
Unit tests for app.models.payment module.

Tests the Payment model including:
- Model structure and fields
- Default values
- Field constraints
- Relationships
- Boundary value testing
"""
import pytest
from datetime import datetime
from sqlalchemy import inspect


def test_payment_model_exists():
    """Test that Payment model can be imported."""
    from app.models.payment import Payment

    assert Payment is not None


def test_payment_model_tablename():
    """Test that Payment model has correct table name."""
    from app.models.payment import Payment

    assert Payment.__tablename__ == "payments"


def test_payment_model_fields():
    """Test that Payment model has all expected fields."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    column_names = [column.key for column in mapper.columns]

    expected_fields = [
        'id', 'policy_id', 'amount', 'status',
        'transaction_id', 'created_at', 'updated_at'
    ]

    for field in expected_fields:
        assert field in column_names, f"Field {field} not found in Payment model"


def test_payment_id_field_properties():
    """Test Payment.id field properties."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    id_column = mapper.columns['id']

    assert id_column.primary_key is True
    assert id_column.index is True


def test_payment_policy_id_field_properties():
    """Test Payment.policy_id field properties."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    policy_id_column = mapper.columns['policy_id']

    assert policy_id_column.nullable is False
    assert len(policy_id_column.foreign_keys) > 0


def test_payment_amount_field_properties():
    """Test Payment.amount field properties."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    amount_column = mapper.columns['amount']

    assert amount_column.nullable is False
    assert amount_column.type.python_type == float


def test_payment_status_field_properties():
    """Test Payment.status field properties and default value."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    status_column = mapper.columns['status']

    assert status_column.default.arg == "pending"
    assert status_column.type.length == 50


def test_payment_transaction_id_field_properties():
    """Test Payment.transaction_id field properties."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    transaction_id_column = mapper.columns['transaction_id']

    assert transaction_id_column.unique is True
    assert transaction_id_column.index is True
    assert transaction_id_column.nullable is True
    assert transaction_id_column.type.length == 100


def test_payment_relationships():
    """Test that Payment model has expected relationships."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    relationships = [rel.key for rel in mapper.relationships]

    assert 'policy' in relationships


def test_payment_policy_relationship_properties():
    """Test Payment.policy relationship configuration."""
    from app.models.payment import Payment

    mapper = inspect(Payment)
    policy_rel = mapper.relationships['policy']

    assert policy_rel.back_populates == 'payments'


@pytest.mark.asyncio
async def test_create_payment_instance(async_db_session):
    """Test creating a Payment instance."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    # Create user and policy
    user = User(email="payer@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    # Create payment
    payment = Payment(
        policy_id=policy.id,
        amount=1000.0,
        transaction_id="TXN123456"
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.id is not None
    assert payment.policy_id == policy.id
    assert payment.amount == 1000.0
    assert payment.status == "pending"
    assert payment.transaction_id == "TXN123456"


@pytest.mark.asyncio
async def test_payment_default_status(async_db_session):
    """Test Payment gets default status when not specified."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=500.0,
        coverage_amount=25000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=500.0
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.status == "pending"


@pytest.mark.asyncio
async def test_payment_status_pending(async_db_session):
    """Test Payment with pending status."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="vehicle",
        premium=800.0,
        coverage_amount=30000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=800.0,
        status="pending"
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.status == "pending"


@pytest.mark.asyncio
async def test_payment_status_paid(async_db_session):
    """Test Payment with paid status."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="life",
        premium=2000.0,
        coverage_amount=500000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=2000.0,
        status="paid",
        transaction_id="TXN_PAID_123"
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.status == "paid"


@pytest.mark.asyncio
async def test_payment_status_failed(async_db_session):
    """Test Payment with failed status."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1200.0,
        coverage_amount=60000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=1200.0,
        status="failed",
        transaction_id="TXN_FAILED_456"
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.status == "failed"


@pytest.mark.asyncio
async def test_payment_with_transaction_id(async_db_session):
    """Test Payment with transaction ID."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    transaction_id = "PAY_2024_ABC123XYZ"

    payment = Payment(
        policy_id=policy.id,
        amount=1000.0,
        transaction_id=transaction_id
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.transaction_id == transaction_id


@pytest.mark.asyncio
async def test_payment_without_transaction_id(async_db_session):
    """Test Payment without transaction ID (None)."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=1000.0
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.transaction_id is None


@pytest.mark.asyncio
async def test_payment_amount_boundary_zero(async_db_session):
    """Test Payment with zero amount (boundary value)."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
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

    payment = Payment(
        policy_id=policy.id,
        amount=0.0
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.amount == 0.0


@pytest.mark.asyncio
async def test_payment_amount_boundary_large(async_db_session):
    """Test Payment with very large amount (boundary value)."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="life",
        premium=999999.99,
        coverage_amount=10000000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    large_amount = 999999.99

    payment = Payment(
        policy_id=policy.id,
        amount=large_amount
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.amount == large_amount


@pytest.mark.asyncio
async def test_payment_amount_decimal(async_db_session):
    """Test Payment with decimal amount."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1234.56,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=1234.56
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.amount == 1234.56


@pytest.mark.asyncio
async def test_payment_transaction_id_boundary_short(async_db_session):
    """Test Payment with short transaction ID (boundary value)."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=1000.0,
        transaction_id="T1"
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.transaction_id == "T1"


@pytest.mark.asyncio
async def test_payment_transaction_id_boundary_long(async_db_session):
    """Test Payment with long transaction ID (up to 100 chars)."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    long_txn_id = "T" * 100  # Maximum length

    payment = Payment(
        policy_id=policy.id,
        amount=1000.0,
        transaction_id=long_txn_id
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.transaction_id == long_txn_id
    assert len(payment.transaction_id) == 100


@pytest.mark.asyncio
async def test_payment_created_at_auto_set(async_db_session):
    """Test Payment.created_at is automatically set."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=1000.0
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.created_at is not None
    assert isinstance(payment.created_at, datetime)


@pytest.mark.asyncio
async def test_payment_status_boundary_empty(async_db_session):
    """Test Payment with empty status string."""
    from app.models.payment import Payment
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    user = User(email="user@example.com", hashed_password="pass")
    async_db_session.add(user)
    await async_db_session.commit()
    await async_db_session.refresh(user)

    policy = Policy(
        user_id=user.id,
        policy_type="health",
        premium=1000.0,
        coverage_amount=50000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    payment = Payment(
        policy_id=policy.id,
        amount=1000.0,
        status=""
    )

    async_db_session.add(payment)
    await async_db_session.commit()
    await async_db_session.refresh(payment)

    assert payment.status == ""


def test_payment_model_inherits_from_base():
    """Test that Payment model inherits from Base."""
    from app.models.payment import Payment
    from app.db.session import Base

    assert issubclass(Payment, Base.__class__)
