"""
Unit tests for app.models.claim module.

Tests the Claim model including:
- Model structure and fields
- Default values
- Field constraints
- Relationships
- Boundary value testing
"""
import pytest
from datetime import datetime
from sqlalchemy import inspect


def test_claim_model_exists():
    """Test that Claim model can be imported."""
    from app.models.claim import Claim

    assert Claim is not None


def test_claim_model_tablename():
    """Test that Claim model has correct table name."""
    from app.models.claim import Claim

    assert Claim.__tablename__ == "claims"


def test_claim_model_fields():
    """Test that Claim model has all expected fields."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    column_names = [column.key for column in mapper.columns]

    expected_fields = [
        'id', 'user_id', 'policy_id', 'amount_requested',
        'description', 'status', 'document_url',
        'created_at', 'updated_at'
    ]

    for field in expected_fields:
        assert field in column_names, f"Field {field} not found in Claim model"


def test_claim_id_field_properties():
    """Test Claim.id field properties."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    id_column = mapper.columns['id']

    assert id_column.primary_key is True
    assert id_column.index is True


def test_claim_user_id_field_properties():
    """Test Claim.user_id field properties."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    user_id_column = mapper.columns['user_id']

    assert user_id_column.nullable is False
    assert len(user_id_column.foreign_keys) > 0


def test_claim_policy_id_field_properties():
    """Test Claim.policy_id field properties."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    policy_id_column = mapper.columns['policy_id']

    assert policy_id_column.nullable is False
    assert len(policy_id_column.foreign_keys) > 0


def test_claim_amount_requested_field_properties():
    """Test Claim.amount_requested field properties."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    amount_column = mapper.columns['amount_requested']

    assert amount_column.nullable is False
    assert amount_column.type.python_type == float


def test_claim_description_field_properties():
    """Test Claim.description field properties."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    description_column = mapper.columns['description']

    assert description_column.nullable is False
    # Text type doesn't have a length limit


def test_claim_status_field_properties():
    """Test Claim.status field properties and default value."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    status_column = mapper.columns['status']

    assert status_column.default.arg == "pending"
    assert status_column.type.length == 50


def test_claim_document_url_field_properties():
    """Test Claim.document_url field properties."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    doc_url_column = mapper.columns['document_url']

    assert doc_url_column.nullable is True
    assert doc_url_column.type.length == 500


def test_claim_relationships():
    """Test that Claim model has expected relationships."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    relationships = [rel.key for rel in mapper.relationships]

    assert 'user' in relationships
    assert 'policy' in relationships


def test_claim_user_relationship_properties():
    """Test Claim.user relationship configuration."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    user_rel = mapper.relationships['user']

    assert user_rel.back_populates == 'claims'


def test_claim_policy_relationship_properties():
    """Test Claim.policy relationship configuration."""
    from app.models.claim import Claim

    mapper = inspect(Claim)
    policy_rel = mapper.relationships['policy']

    assert policy_rel.back_populates == 'claims'


@pytest.mark.asyncio
async def test_create_claim_instance(async_db_session):
    """Test creating a Claim instance."""
    from app.models.claim import Claim
    from app.models.user import User
    from app.models.policy import Policy
    from datetime import datetime, timedelta

    # Create user and policy
    user = User(email="claimant@example.com", hashed_password="pass")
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

    # Create claim
    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=5000.0,
        description="Medical expenses for surgery"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.id is not None
    assert claim.user_id == user.id
    assert claim.policy_id == policy.id
    assert claim.amount_requested == 5000.0
    assert claim.description == "Medical expenses for surgery"
    assert claim.status == "pending"
    assert claim.document_url is None


@pytest.mark.asyncio
async def test_claim_default_status(async_db_session):
    """Test Claim gets default status when not specified."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=1000.0,
        description="Test claim"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.status == "pending"


@pytest.mark.asyncio
async def test_claim_status_pending(async_db_session):
    """Test Claim with pending status."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=2000.0,
        description="Test",
        status="pending"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.status == "pending"


@pytest.mark.asyncio
async def test_claim_status_approved(async_db_session):
    """Test Claim with approved status."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=3000.0,
        description="Approved claim",
        status="approved"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.status == "approved"


@pytest.mark.asyncio
async def test_claim_status_rejected(async_db_session):
    """Test Claim with rejected status."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=100000.0,
        description="Rejected claim - exceeds coverage",
        status="rejected"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.status == "rejected"


@pytest.mark.asyncio
async def test_claim_with_document_url(async_db_session):
    """Test Claim with document URL."""
    from app.models.claim import Claim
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

    document_url = "https://example.com/documents/claim_12345.pdf"

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=2500.0,
        description="Claim with document",
        document_url=document_url
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.document_url == document_url


@pytest.mark.asyncio
async def test_claim_without_document_url(async_db_session):
    """Test Claim without document URL (None)."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=1500.0,
        description="Claim without document"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.document_url is None


@pytest.mark.asyncio
async def test_claim_amount_boundary_zero(async_db_session):
    """Test Claim with zero amount requested (boundary value)."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=0.0,
        description="Zero amount claim"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.amount_requested == 0.0


@pytest.mark.asyncio
async def test_claim_amount_boundary_large(async_db_session):
    """Test Claim with very large amount requested (boundary value)."""
    from app.models.claim import Claim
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
        premium=5000.0,
        coverage_amount=1000000.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=365)
    )
    async_db_session.add(policy)
    await async_db_session.commit()
    await async_db_session.refresh(policy)

    large_amount = 999999.99

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=large_amount,
        description="Large claim amount"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.amount_requested == large_amount


@pytest.mark.asyncio
async def test_claim_description_short(async_db_session):
    """Test Claim with short description (boundary value)."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=1000.0,
        description="X"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.description == "X"


@pytest.mark.asyncio
async def test_claim_description_long(async_db_session):
    """Test Claim with very long description."""
    from app.models.claim import Claim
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

    long_description = "A" * 5000  # Very long description

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=1000.0,
        description=long_description
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.description == long_description
    assert len(claim.description) == 5000


@pytest.mark.asyncio
async def test_claim_created_at_auto_set(async_db_session):
    """Test Claim.created_at is automatically set."""
    from app.models.claim import Claim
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

    claim = Claim(
        user_id=user.id,
        policy_id=policy.id,
        amount_requested=1000.0,
        description="Test"
    )

    async_db_session.add(claim)
    await async_db_session.commit()
    await async_db_session.refresh(claim)

    assert claim.created_at is not None
    assert isinstance(claim.created_at, datetime)


def test_claim_model_inherits_from_base():
    """Test that Claim model inherits from Base."""
    from app.models.claim import Claim
    from app.db.session import Base

    assert issubclass(Claim, Base.__class__)
