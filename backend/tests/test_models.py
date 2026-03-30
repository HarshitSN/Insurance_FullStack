"""
Comprehensive unit tests for database models.
Tests User, Policy, Claim, and Payment models with boundary values and relationships.
"""
import pytest
from datetime import datetime
from sqlalchemy import inspect, Column
from app.db.session import Base
from app.models.user import User
from app.models.policy import Policy, PolicyType
from app.models.claim import Claim
from app.models.payment import Payment


class TestUserModel:
    """Test User model structure and defaults."""

    def test_user_model_inherits_from_base(self):
        """Test that User inherits from Base."""
        assert issubclass(User, Base)

    def test_user_table_name(self):
        """Test that User has correct table name."""
        assert User.__tablename__ == "users"

    def test_user_has_required_columns(self):
        """Test that User has all required columns."""
        mapper = inspect(User)
        column_names = [col.key for col in mapper.columns]

        assert "id" in column_names
        assert "email" in column_names
        assert "hashed_password" in column_names
        assert "role" in column_names
        assert "is_active" in column_names
        assert "created_at" in column_names
        assert "updated_at" in column_names

    def test_user_id_is_primary_key(self):
        """Test that id is the primary key."""
        mapper = inspect(User)
        primary_keys = [key.name for key in mapper.primary_key]
        assert "id" in primary_keys

    def test_user_email_is_unique(self):
        """Test that email column is unique."""
        assert User.email.unique is True

    def test_user_email_is_indexed(self):
        """Test that email column is indexed."""
        assert User.email.index is True

    def test_user_email_is_not_nullable(self):
        """Test that email column is not nullable."""
        assert User.email.nullable is False

    def test_user_hashed_password_is_not_nullable(self):
        """Test that hashed_password column is not nullable."""
        assert User.hashed_password.nullable is False

    def test_user_role_default_value(self):
        """Test that role has default value 'customer'."""
        assert User.role.default.arg == "customer"

    def test_user_is_active_default_value(self):
        """Test that is_active has default value True."""
        assert User.is_active.default.arg is True

    def test_user_has_policies_relationship(self):
        """Test that User has policies relationship."""
        assert hasattr(User, "policies")

    def test_user_has_claims_relationship(self):
        """Test that User has claims relationship."""
        assert hasattr(User, "claims")

    def test_user_column_types(self):
        """Test column data types."""
        mapper = inspect(User)
        columns = {col.key: col for col in mapper.columns}

        assert columns["id"].type.python_type == int
        assert columns["is_active"].type.python_type == bool

    @pytest.mark.parametrize("role", ["admin", "agent", "customer", "manager", ""])
    def test_user_role_accepts_various_values(self, role):
        """Test that role column accepts different string values."""
        user = User(
            email=f"test_{role}@example.com",
            hashed_password="hashed_pwd",
            role=role
        )
        assert user.role == role

    @pytest.mark.parametrize("email_length", [1, 50, 100, 255])
    def test_user_email_boundary_lengths(self, email_length):
        """Test email with various boundary lengths."""
        email = f"{'a' * (email_length - 13)}@example.com"
        user = User(email=email, hashed_password="hashed")
        assert len(user.email) <= 255


class TestPolicyModel:
    """Test Policy model structure and defaults."""

    def test_policy_model_inherits_from_base(self):
        """Test that Policy inherits from Base."""
        assert issubclass(Policy, Base)

    def test_policy_table_name(self):
        """Test that Policy has correct table name."""
        assert Policy.__tablename__ == "policies"

    def test_policy_has_required_columns(self):
        """Test that Policy has all required columns."""
        mapper = inspect(Policy)
        column_names = [col.key for col in mapper.columns]

        assert "id" in column_names
        assert "user_id" in column_names
        assert "policy_type" in column_names
        assert "premium" in column_names
        assert "coverage_amount" in column_names
        assert "start_date" in column_names
        assert "end_date" in column_names
        assert "is_active" in column_names
        assert "created_at" in column_names
        assert "updated_at" in column_names

    def test_policy_id_is_primary_key(self):
        """Test that id is the primary key."""
        mapper = inspect(Policy)
        primary_keys = [key.name for key in mapper.primary_key]
        assert "id" in primary_keys

    def test_policy_user_id_is_foreign_key(self):
        """Test that user_id is a foreign key."""
        mapper = inspect(Policy)
        foreign_keys = [fk.parent.name for fk in mapper.columns["user_id"].foreign_keys]
        assert len(foreign_keys) > 0

    def test_policy_user_id_not_nullable(self):
        """Test that user_id is not nullable."""
        assert Policy.user_id.nullable is False

    def test_policy_type_not_nullable(self):
        """Test that policy_type is not nullable."""
        assert Policy.policy_type.nullable is False

    def test_policy_premium_not_nullable(self):
        """Test that premium is not nullable."""
        assert Policy.premium.nullable is False

    def test_policy_coverage_amount_not_nullable(self):
        """Test that coverage_amount is not nullable."""
        assert Policy.coverage_amount.nullable is False

    def test_policy_is_active_default(self):
        """Test that is_active has default value True."""
        assert Policy.is_active.default.arg is True

    def test_policy_has_user_relationship(self):
        """Test that Policy has user relationship."""
        assert hasattr(Policy, "user")

    def test_policy_has_claims_relationship(self):
        """Test that Policy has claims relationship."""
        assert hasattr(Policy, "claims")

    def test_policy_has_payments_relationship(self):
        """Test that Policy has payments relationship."""
        assert hasattr(Policy, "payments")

    def test_policy_column_types(self):
        """Test column data types."""
        mapper = inspect(Policy)
        columns = {col.key: col for col in mapper.columns}

        assert columns["id"].type.python_type == int
        assert columns["user_id"].type.python_type == int
        assert columns["premium"].type.python_type == float
        assert columns["coverage_amount"].type.python_type == float
        assert columns["is_active"].type.python_type == bool

    @pytest.mark.parametrize("premium", [0.0, 0.01, 100.0, 1000.0, 10000.0, 999999.99])
    def test_policy_premium_boundary_values(self, premium):
        """Test premium with various boundary values."""
        policy = Policy(
            user_id=1,
            policy_type="health",
            premium=premium,
            coverage_amount=100000.0,
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow()
        )
        assert policy.premium == premium

    @pytest.mark.parametrize("coverage", [0.0, 1000.0, 50000.0, 100000.0, 1000000.0])
    def test_policy_coverage_amount_boundary_values(self, coverage):
        """Test coverage_amount with various boundary values."""
        policy = Policy(
            user_id=1,
            policy_type="health",
            premium=100.0,
            coverage_amount=coverage,
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow()
        )
        assert policy.coverage_amount == coverage

    @pytest.mark.parametrize("policy_type", ["health", "vehicle", "life", "property"])
    def test_policy_type_equivalence_classes(self, policy_type):
        """Test policy_type with different values."""
        policy = Policy(
            user_id=1,
            policy_type=policy_type,
            premium=100.0,
            coverage_amount=50000.0,
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow()
        )
        assert policy.policy_type == policy_type


class TestPolicyTypeEnum:
    """Test PolicyType enum."""

    def test_policy_type_enum_exists(self):
        """Test that PolicyType enum exists."""
        assert PolicyType is not None

    def test_policy_type_has_health(self):
        """Test that PolicyType has health value."""
        assert hasattr(PolicyType, "health")
        assert PolicyType.health.value == "health"

    def test_policy_type_has_vehicle(self):
        """Test that PolicyType has vehicle value."""
        assert hasattr(PolicyType, "vehicle")
        assert PolicyType.vehicle.value == "vehicle"

    def test_policy_type_has_life(self):
        """Test that PolicyType has life value."""
        assert hasattr(PolicyType, "life")
        assert PolicyType.life.value == "life"

    def test_policy_type_enum_values(self):
        """Test all PolicyType enum values."""
        expected_values = ["health", "vehicle", "life"]
        actual_values = [member.value for member in PolicyType]
        assert set(actual_values) == set(expected_values)


class TestClaimModel:
    """Test Claim model structure and defaults."""

    def test_claim_model_inherits_from_base(self):
        """Test that Claim inherits from Base."""
        assert issubclass(Claim, Base)

    def test_claim_table_name(self):
        """Test that Claim has correct table name."""
        assert Claim.__tablename__ == "claims"

    def test_claim_has_required_columns(self):
        """Test that Claim has all required columns."""
        mapper = inspect(Claim)
        column_names = [col.key for col in mapper.columns]

        assert "id" in column_names
        assert "user_id" in column_names
        assert "policy_id" in column_names
        assert "amount_requested" in column_names
        assert "description" in column_names
        assert "status" in column_names
        assert "document_url" in column_names
        assert "created_at" in column_names
        assert "updated_at" in column_names

    def test_claim_id_is_primary_key(self):
        """Test that id is the primary key."""
        mapper = inspect(Claim)
        primary_keys = [key.name for key in mapper.primary_key]
        assert "id" in primary_keys

    def test_claim_user_id_is_foreign_key(self):
        """Test that user_id is a foreign key."""
        mapper = inspect(Claim)
        foreign_keys = [fk.parent.name for fk in mapper.columns["user_id"].foreign_keys]
        assert len(foreign_keys) > 0

    def test_claim_policy_id_is_foreign_key(self):
        """Test that policy_id is a foreign key."""
        mapper = inspect(Claim)
        foreign_keys = [fk.parent.name for fk in mapper.columns["policy_id"].foreign_keys]
        assert len(foreign_keys) > 0

    def test_claim_amount_requested_not_nullable(self):
        """Test that amount_requested is not nullable."""
        assert Claim.amount_requested.nullable is False

    def test_claim_description_not_nullable(self):
        """Test that description is not nullable."""
        assert Claim.description.nullable is False

    def test_claim_status_default_value(self):
        """Test that status has default value 'pending'."""
        assert Claim.status.default.arg == "pending"

    def test_claim_document_url_is_nullable(self):
        """Test that document_url is nullable."""
        assert Claim.document_url.nullable is True

    def test_claim_has_user_relationship(self):
        """Test that Claim has user relationship."""
        assert hasattr(Claim, "user")

    def test_claim_has_policy_relationship(self):
        """Test that Claim has policy relationship."""
        assert hasattr(Claim, "policy")

    def test_claim_column_types(self):
        """Test column data types."""
        mapper = inspect(Claim)
        columns = {col.key: col for col in mapper.columns}

        assert columns["id"].type.python_type == int
        assert columns["user_id"].type.python_type == int
        assert columns["policy_id"].type.python_type == int
        assert columns["amount_requested"].type.python_type == float

    @pytest.mark.parametrize("amount", [0.0, 0.01, 100.0, 1000.0, 50000.0, 999999.99])
    def test_claim_amount_requested_boundary_values(self, amount):
        """Test amount_requested with various boundary values."""
        claim = Claim(
            user_id=1,
            policy_id=1,
            amount_requested=amount,
            description="Test claim"
        )
        assert claim.amount_requested == amount

    @pytest.mark.parametrize("status", ["pending", "approved", "rejected", "processing"])
    def test_claim_status_equivalence_classes(self, status):
        """Test status with different values."""
        claim = Claim(
            user_id=1,
            policy_id=1,
            amount_requested=1000.0,
            description="Test claim",
            status=status
        )
        assert claim.status == status

    @pytest.mark.parametrize("desc_length", [1, 50, 200, 500, 1000])
    def test_claim_description_boundary_lengths(self, desc_length):
        """Test description with various lengths."""
        description = "A" * desc_length
        claim = Claim(
            user_id=1,
            policy_id=1,
            amount_requested=1000.0,
            description=description
        )
        assert len(claim.description) == desc_length

    def test_claim_document_url_can_be_none(self):
        """Test that document_url can be None."""
        claim = Claim(
            user_id=1,
            policy_id=1,
            amount_requested=1000.0,
            description="Test",
            document_url=None
        )
        assert claim.document_url is None

    def test_claim_document_url_can_be_empty_string(self):
        """Test that document_url can be empty string."""
        claim = Claim(
            user_id=1,
            policy_id=1,
            amount_requested=1000.0,
            description="Test",
            document_url=""
        )
        assert claim.document_url == ""


class TestPaymentModel:
    """Test Payment model structure and defaults."""

    def test_payment_model_inherits_from_base(self):
        """Test that Payment inherits from Base."""
        assert issubclass(Payment, Base)

    def test_payment_table_name(self):
        """Test that Payment has correct table name."""
        assert Payment.__tablename__ == "payments"

    def test_payment_has_required_columns(self):
        """Test that Payment has all required columns."""
        mapper = inspect(Payment)
        column_names = [col.key for col in mapper.columns]

        assert "id" in column_names
        assert "policy_id" in column_names
        assert "amount" in column_names
        assert "status" in column_names
        assert "transaction_id" in column_names
        assert "created_at" in column_names
        assert "updated_at" in column_names

    def test_payment_id_is_primary_key(self):
        """Test that id is the primary key."""
        mapper = inspect(Payment)
        primary_keys = [key.name for key in mapper.primary_key]
        assert "id" in primary_keys

    def test_payment_policy_id_is_foreign_key(self):
        """Test that policy_id is a foreign key."""
        mapper = inspect(Payment)
        foreign_keys = [fk.parent.name for fk in mapper.columns["policy_id"].foreign_keys]
        assert len(foreign_keys) > 0

    def test_payment_amount_not_nullable(self):
        """Test that amount is not nullable."""
        assert Payment.amount.nullable is False

    def test_payment_status_default_value(self):
        """Test that status has default value 'pending'."""
        assert Payment.status.default.arg == "pending"

    def test_payment_transaction_id_is_unique(self):
        """Test that transaction_id is unique."""
        assert Payment.transaction_id.unique is True

    def test_payment_transaction_id_is_indexed(self):
        """Test that transaction_id is indexed."""
        assert Payment.transaction_id.index is True

    def test_payment_transaction_id_is_nullable(self):
        """Test that transaction_id is nullable."""
        assert Payment.transaction_id.nullable is True

    def test_payment_has_policy_relationship(self):
        """Test that Payment has policy relationship."""
        assert hasattr(Payment, "policy")

    def test_payment_column_types(self):
        """Test column data types."""
        mapper = inspect(Payment)
        columns = {col.key: col for col in mapper.columns}

        assert columns["id"].type.python_type == int
        assert columns["policy_id"].type.python_type == int
        assert columns["amount"].type.python_type == float

    @pytest.mark.parametrize("amount", [0.0, 0.01, 50.0, 500.0, 5000.0, 99999.99])
    def test_payment_amount_boundary_values(self, amount):
        """Test amount with various boundary values."""
        payment = Payment(
            policy_id=1,
            amount=amount
        )
        assert payment.amount == amount

    @pytest.mark.parametrize("status", ["pending", "paid", "failed", "processing", "refunded"])
    def test_payment_status_equivalence_classes(self, status):
        """Test status with different values."""
        payment = Payment(
            policy_id=1,
            amount=100.0,
            status=status
        )
        assert payment.status == status

    def test_payment_transaction_id_can_be_none(self):
        """Test that transaction_id can be None."""
        payment = Payment(
            policy_id=1,
            amount=100.0,
            transaction_id=None
        )
        assert payment.transaction_id is None

    @pytest.mark.parametrize("txn_id_length", [1, 10, 50, 100])
    def test_payment_transaction_id_boundary_lengths(self, txn_id_length):
        """Test transaction_id with various lengths."""
        transaction_id = "T" * txn_id_length
        payment = Payment(
            policy_id=1,
            amount=100.0,
            transaction_id=transaction_id
        )
        assert len(payment.transaction_id) == txn_id_length


class TestModelRelationships:
    """Test relationships between models."""

    def test_user_to_policies_relationship_name(self):
        """Test User.policies relationship exists."""
        assert hasattr(User, "policies")

    def test_user_to_claims_relationship_name(self):
        """Test User.claims relationship exists."""
        assert hasattr(User, "claims")

    def test_policy_to_user_relationship_name(self):
        """Test Policy.user relationship exists."""
        assert hasattr(Policy, "user")

    def test_policy_to_claims_relationship_name(self):
        """Test Policy.claims relationship exists."""
        assert hasattr(Policy, "claims")

    def test_policy_to_payments_relationship_name(self):
        """Test Policy.payments relationship exists."""
        assert hasattr(Policy, "payments")

    def test_claim_to_user_relationship_name(self):
        """Test Claim.user relationship exists."""
        assert hasattr(Claim, "user")

    def test_claim_to_policy_relationship_name(self):
        """Test Claim.policy relationship exists."""
        assert hasattr(Claim, "policy")

    def test_payment_to_policy_relationship_name(self):
        """Test Payment.policy relationship exists."""
        assert hasattr(Payment, "policy")


class TestModelInstantiation:
    """Test that models can be instantiated."""

    def test_user_can_be_instantiated(self):
        """Test User model can be instantiated."""
        user = User(email="test@example.com", hashed_password="hashed")
        assert user.email == "test@example.com"
        assert user.hashed_password == "hashed"

    def test_policy_can_be_instantiated(self):
        """Test Policy model can be instantiated."""
        now = datetime.utcnow()
        policy = Policy(
            user_id=1,
            policy_type="health",
            premium=100.0,
            coverage_amount=50000.0,
            start_date=now,
            end_date=now
        )
        assert policy.user_id == 1
        assert policy.policy_type == "health"

    def test_claim_can_be_instantiated(self):
        """Test Claim model can be instantiated."""
        claim = Claim(
            user_id=1,
            policy_id=1,
            amount_requested=1000.0,
            description="Medical claim"
        )
        assert claim.user_id == 1
        assert claim.policy_id == 1

    def test_payment_can_be_instantiated(self):
        """Test Payment model can be instantiated."""
        payment = Payment(
            policy_id=1,
            amount=100.0
        )
        assert payment.policy_id == 1
        assert payment.amount == 100.0
