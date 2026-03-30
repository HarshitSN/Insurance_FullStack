"""
Unit tests for app.models.__init__ module.

Tests that all models are properly exported from the models package.
"""
import pytest


def test_models_init_imports_base():
    """Test that Base is imported in models.__init__."""
    from app.models import Base

    assert Base is not None


def test_models_init_imports_user():
    """Test that User model is imported in models.__init__."""
    from app.models import User

    assert User is not None
    assert User.__name__ == "User"


def test_models_init_imports_policy():
    """Test that Policy model is imported in models.__init__."""
    from app.models import Policy

    assert Policy is not None
    assert Policy.__name__ == "Policy"


def test_models_init_imports_claim():
    """Test that Claim model is imported in models.__init__."""
    from app.models import Claim

    assert Claim is not None
    assert Claim.__name__ == "Claim"


def test_models_init_imports_payment():
    """Test that Payment model is imported in models.__init__."""
    from app.models import Payment

    assert Payment is not None
    assert Payment.__name__ == "Payment"


def test_all_models_accessible_from_package():
    """Test that all models can be imported from the models package."""
    from app.models import Base, User, Policy, Claim, Payment

    models = [Base, User, Policy, Claim, Payment]

    for model in models:
        assert model is not None


def test_user_model_from_package():
    """Test User model has correct table name when imported from package."""
    from app.models import User

    assert User.__tablename__ == "users"


def test_policy_model_from_package():
    """Test Policy model has correct table name when imported from package."""
    from app.models import Policy

    assert Policy.__tablename__ == "policies"


def test_claim_model_from_package():
    """Test Claim model has correct table name when imported from package."""
    from app.models import Claim

    assert Claim.__tablename__ == "claims"


def test_payment_model_from_package():
    """Test Payment model has correct table name when imported from package."""
    from app.models import Payment

    assert Payment.__tablename__ == "payments"


def test_models_share_same_base():
    """Test that all models use the same Base class."""
    from app.models import Base, User, Policy, Claim, Payment

    # All models should inherit from the same Base
    assert issubclass(User, Base.__class__)
    assert issubclass(Policy, Base.__class__)
    assert issubclass(Claim, Base.__class__)
    assert issubclass(Payment, Base.__class__)


def test_models_have_metadata():
    """Test that models have metadata available through Base."""
    from app.models import Base

    assert hasattr(Base, 'metadata')
    assert Base.metadata is not None


def test_import_all_models_no_errors():
    """Test that importing all models does not raise any errors."""
    try:
        from app.models import Base, User, Policy, Claim, Payment
        success = True
    except ImportError:
        success = False

    assert success is True
