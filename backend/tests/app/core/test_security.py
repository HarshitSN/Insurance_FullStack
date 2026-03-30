"""
Unit tests for app.core.security module.

Tests JWT token creation, password hashing, and verification with:
- Token creation with various subjects
- Token expiration handling
- Password hashing and verification
- Boundary value testing
- Error conditions
"""
import pytest
from datetime import datetime, timedelta
from unittest.mock import patch, MagicMock
from jose import jwt, JWTError


def test_create_access_token_with_string_subject(mock_settings):
    """Test create_access_token with a string subject."""
    from app.core.security import create_access_token, ALGORITHM

    subject = "user@example.com"
    token = create_access_token(subject=subject)

    # Decode token to verify contents
    decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])

    assert decoded["sub"] == subject
    assert "exp" in decoded


def test_create_access_token_with_integer_subject(mock_settings):
    """Test create_access_token with an integer subject (user ID)."""
    from app.core.security import create_access_token, ALGORITHM

    subject = 12345
    token = create_access_token(subject=subject)

    # Decode token to verify contents
    decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])

    # Subject should be converted to string
    assert decoded["sub"] == "12345"
    assert "exp" in decoded


def test_create_access_token_with_custom_expiration(mock_settings):
    """Test create_access_token with custom expiration delta."""
    from app.core.security import create_access_token, ALGORITHM

    subject = "user@example.com"
    custom_delta = timedelta(minutes=30)

    # Mock datetime to control time
    with patch('app.core.security.datetime') as mock_datetime:
        fixed_now = datetime(2024, 1, 1, 12, 0, 0)
        mock_datetime.utcnow.return_value = fixed_now

        token = create_access_token(subject=subject, expires_delta=custom_delta)

        decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])

        # Calculate expected expiration
        expected_exp = fixed_now + custom_delta
        actual_exp = datetime.fromtimestamp(decoded["exp"])

        assert decoded["sub"] == subject
        assert abs((actual_exp - expected_exp).total_seconds()) < 1  # Within 1 second


def test_create_access_token_default_expiration(mock_settings):
    """Test create_access_token uses default expiration from settings."""
    from app.core.security import create_access_token, ALGORITHM

    subject = "user@example.com"

    with patch('app.core.security.datetime') as mock_datetime:
        fixed_now = datetime(2024, 1, 1, 12, 0, 0)
        mock_datetime.utcnow.return_value = fixed_now

        token = create_access_token(subject=subject)

        decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])

        # Expected expiration based on settings
        expected_exp = fixed_now + timedelta(minutes=mock_settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        actual_exp = datetime.fromtimestamp(decoded["exp"])

        # Verify expiration matches settings default
        assert abs((actual_exp - expected_exp).total_seconds()) < 1


def test_create_access_token_zero_expiration(mock_settings):
    """Test create_access_token with zero expiration delta (boundary value)."""
    from app.core.security import create_access_token, ALGORITHM

    subject = "user@example.com"
    zero_delta = timedelta(minutes=0)

    with patch('app.core.security.datetime') as mock_datetime:
        fixed_now = datetime(2024, 1, 1, 12, 0, 0)
        mock_datetime.utcnow.return_value = fixed_now

        token = create_access_token(subject=subject, expires_delta=zero_delta)

        decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])

        # Token should expire immediately
        expected_exp = fixed_now
        actual_exp = datetime.fromtimestamp(decoded["exp"])

        assert abs((actual_exp - expected_exp).total_seconds()) < 1


def test_create_access_token_negative_expiration(mock_settings):
    """Test create_access_token with negative expiration delta."""
    from app.core.security import create_access_token, ALGORITHM

    subject = "user@example.com"
    negative_delta = timedelta(minutes=-30)

    with patch('app.core.security.datetime') as mock_datetime:
        fixed_now = datetime(2024, 1, 1, 12, 0, 0)
        mock_datetime.utcnow.return_value = fixed_now

        token = create_access_token(subject=subject, expires_delta=negative_delta)

        decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])

        # Token should be expired (exp in the past)
        expected_exp = fixed_now + negative_delta
        actual_exp = datetime.fromtimestamp(decoded["exp"])

        assert actual_exp < fixed_now


def test_create_access_token_empty_string_subject(mock_settings):
    """Test create_access_token with empty string subject."""
    from app.core.security import create_access_token, ALGORITHM

    subject = ""
    token = create_access_token(subject=subject)

    decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])
    assert decoded["sub"] == ""


def test_create_access_token_none_subject(mock_settings):
    """Test create_access_token with None subject."""
    from app.core.security import create_access_token, ALGORITHM

    subject = None
    token = create_access_token(subject=subject)

    decoded = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[ALGORITHM])
    assert decoded["sub"] == "None"


def test_verify_password_correct_password():
    """Test verify_password returns True for correct password."""
    from app.core.security import verify_password, get_password_hash

    plain_password = "SecurePassword123!"
    hashed_password = get_password_hash(plain_password)

    result = verify_password(plain_password, hashed_password)
    assert result is True


def test_verify_password_incorrect_password():
    """Test verify_password returns False for incorrect password."""
    from app.core.security import verify_password, get_password_hash

    plain_password = "SecurePassword123!"
    wrong_password = "WrongPassword456!"
    hashed_password = get_password_hash(plain_password)

    result = verify_password(wrong_password, hashed_password)
    assert result is False


def test_verify_password_empty_plain_password():
    """Test verify_password with empty plain password."""
    from app.core.security import verify_password, get_password_hash

    plain_password = ""
    hashed_password = get_password_hash("SomePassword")

    result = verify_password(plain_password, hashed_password)
    assert result is False


def test_verify_password_empty_hashed_password():
    """Test verify_password with empty hashed password."""
    from app.core.security import verify_password

    plain_password = "SomePassword"
    hashed_password = ""

    result = verify_password(plain_password, hashed_password)
    assert result is False


def test_get_password_hash_generates_different_hashes():
    """Test get_password_hash generates different hashes for same password (salt)."""
    from app.core.security import get_password_hash

    password = "TestPassword123"

    hash1 = get_password_hash(password)
    hash2 = get_password_hash(password)

    # Hashes should be different due to random salt
    assert hash1 != hash2

    # But both should be valid hashes
    assert len(hash1) > 0
    assert len(hash2) > 0
    assert hash1.startswith("$2b$")
    assert hash2.startswith("$2b$")


def test_get_password_hash_empty_password():
    """Test get_password_hash with empty password."""
    from app.core.security import get_password_hash

    password = ""
    hashed = get_password_hash(password)

    # Should still generate a hash
    assert len(hashed) > 0
    assert hashed.startswith("$2b$")


def test_get_password_hash_special_characters():
    """Test get_password_hash with special characters."""
    from app.core.security import get_password_hash, verify_password

    password = "P@ssw0rd!#$%^&*()_+-=[]{}|;':\",./<>?"
    hashed = get_password_hash(password)

    # Verify the hash works correctly
    assert verify_password(password, hashed) is True


def test_get_password_hash_unicode_characters():
    """Test get_password_hash with unicode characters."""
    from app.core.security import get_password_hash, verify_password

    password = "密码Test🔒Password"
    hashed = get_password_hash(password)

    # Verify the hash works with unicode
    assert verify_password(password, hashed) is True


def test_get_password_hash_very_long_password():
    """Test get_password_hash with very long password (boundary value)."""
    from app.core.security import get_password_hash, verify_password

    password = "a" * 1000  # 1000 character password
    hashed = get_password_hash(password)

    # Verify the hash works for long passwords
    assert verify_password(password, hashed) is True


def test_password_hash_format():
    """Test that password hashes follow bcrypt format."""
    from app.core.security import get_password_hash

    password = "TestPassword"
    hashed = get_password_hash(password)

    # Bcrypt hashes start with $2b$ and have specific length
    assert hashed.startswith("$2b$")
    assert len(hashed) == 60  # Standard bcrypt hash length


def test_verify_password_case_sensitive():
    """Test that password verification is case-sensitive."""
    from app.core.security import get_password_hash, verify_password

    password = "TestPassword"
    hashed = get_password_hash(password)

    # Different case should not match
    assert verify_password("testpassword", hashed) is False
    assert verify_password("TESTPASSWORD", hashed) is False
    assert verify_password(password, hashed) is True


def test_pwd_context_configuration():
    """Test that pwd_context is configured correctly."""
    from app.core.security import pwd_context

    # Verify bcrypt is the scheme
    assert "bcrypt" in pwd_context.schemes()
    assert pwd_context.deprecated == "auto"


def test_algorithm_constant():
    """Test that ALGORITHM constant is set correctly."""
    from app.core.security import ALGORITHM

    assert ALGORITHM == "HS256"
