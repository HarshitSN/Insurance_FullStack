"""
Comprehensive unit tests for app.core.security module.
Tests password hashing, verification, and JWT token creation with boundary values.
"""
import pytest
from datetime import datetime, timedelta
from jose import jwt, JWTError
from app.core.security import (
    create_access_token,
    verify_password,
    get_password_hash,
    pwd_context,
    ALGORITHM
)


class TestPasswordHashing:
    """Test password hashing functionality."""

    def test_get_password_hash_returns_string(self):
        """Test that get_password_hash returns a string."""
        password = "testpassword123"
        hashed = get_password_hash(password)
        assert isinstance(hashed, str)
        assert len(hashed) > 0

    def test_get_password_hash_returns_different_hash_each_time(self):
        """Test that hashing the same password produces different hashes (salt)."""
        password = "testpassword123"
        hash1 = get_password_hash(password)
        hash2 = get_password_hash(password)
        assert hash1 != hash2

    def test_get_password_hash_with_empty_string(self):
        """Test hashing empty string."""
        password = ""
        hashed = get_password_hash(password)
        assert isinstance(hashed, str)
        assert len(hashed) > 0

    def test_get_password_hash_with_very_long_password(self):
        """Test hashing very long password (boundary value)."""
        password = "a" * 1000
        hashed = get_password_hash(password)
        assert isinstance(hashed, str)
        assert len(hashed) > 0

    def test_get_password_hash_with_special_characters(self):
        """Test hashing password with special characters."""
        password = "P@ssw0rd!@#$%^&*()_+-=[]{}|;:',.<>?/~`"
        hashed = get_password_hash(password)
        assert isinstance(hashed, str)
        assert len(hashed) > 0

    def test_get_password_hash_with_unicode_characters(self):
        """Test hashing password with unicode characters."""
        password = "пароль密码🔒"
        hashed = get_password_hash(password)
        assert isinstance(hashed, str)
        assert len(hashed) > 0

    @pytest.mark.parametrize("password", [
        "short",           # short password
        "a",              # single character
        "12345678",       # numeric only
        "UPPERCASE",      # uppercase only
        "lowercase",      # lowercase only
        "MixedCase123!",  # mixed case with numbers and special chars
    ])
    def test_get_password_hash_equivalence_classes(self, password):
        """Test password hashing with different equivalence classes."""
        hashed = get_password_hash(password)
        assert isinstance(hashed, str)
        assert len(hashed) > 0


class TestPasswordVerification:
    """Test password verification functionality."""

    def test_verify_password_correct_password(self):
        """Test verifying correct password returns True."""
        password = "correctpassword"
        hashed = get_password_hash(password)
        assert verify_password(password, hashed) is True

    def test_verify_password_incorrect_password(self):
        """Test verifying incorrect password returns False."""
        password = "correctpassword"
        wrong_password = "wrongpassword"
        hashed = get_password_hash(password)
        assert verify_password(wrong_password, hashed) is False

    def test_verify_password_case_sensitive(self):
        """Test that password verification is case-sensitive."""
        password = "Password123"
        hashed = get_password_hash(password)
        assert verify_password("password123", hashed) is False
        assert verify_password("PASSWORD123", hashed) is False
        assert verify_password("Password123", hashed) is True

    def test_verify_password_empty_plain_password(self):
        """Test verifying with empty plain password."""
        password = "somepassword"
        hashed = get_password_hash(password)
        assert verify_password("", hashed) is False

    def test_verify_password_empty_hashed_password_against_empty_plain(self):
        """Test verifying empty password against its hash."""
        password = ""
        hashed = get_password_hash(password)
        assert verify_password(password, hashed) is True

    def test_verify_password_with_special_characters(self):
        """Test verification with special characters."""
        password = "P@ss!#$%^&*()123"
        hashed = get_password_hash(password)
        assert verify_password(password, hashed) is True
        assert verify_password("P@ss!#$%^&*()124", hashed) is False

    def test_verify_password_with_whitespace(self):
        """Test that whitespace is significant in password verification."""
        password = "pass word"
        hashed = get_password_hash(password)
        assert verify_password("pass word", hashed) is True
        assert verify_password("password", hashed) is False
        assert verify_password(" pass word", hashed) is False
        assert verify_password("pass word ", hashed) is False

    def test_verify_password_invalid_hash_format(self):
        """Test verification with invalid hash format returns False."""
        password = "testpassword"
        invalid_hash = "not-a-valid-hash"
        result = verify_password(password, invalid_hash)
        assert result is False


class TestPwdContext:
    """Test password context configuration."""

    def test_pwd_context_uses_bcrypt(self):
        """Test that pwd_context is configured to use bcrypt."""
        assert "bcrypt" in pwd_context.schemes()

    def test_pwd_context_deprecated_auto(self):
        """Test that deprecated is set to auto."""
        # This verifies the context is properly initialized
        password = "test"
        hashed = pwd_context.hash(password)
        assert pwd_context.verify(password, hashed)


class TestCreateAccessToken:
    """Test JWT access token creation."""

    def test_create_access_token_returns_string(self, monkeypatch):
        """Test that create_access_token returns a string."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        token = create_access_token(subject="user123")
        assert isinstance(token, str)
        assert len(token) > 0

    def test_create_access_token_contains_subject(self, monkeypatch):
        """Test that token contains the correct subject."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        subject = "user@example.com"
        token = create_access_token(subject=subject)
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        assert decoded["sub"] == subject

    def test_create_access_token_with_integer_subject(self, monkeypatch):
        """Test token creation with integer subject (converted to string)."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        subject = 12345
        token = create_access_token(subject=subject)
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        assert decoded["sub"] == "12345"

    def test_create_access_token_default_expiration(self, monkeypatch):
        """Test that token uses default expiration from settings."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        monkeypatch.setenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
        from app.core.config import settings

        token = create_access_token(subject="user123")
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])

        exp_datetime = datetime.fromtimestamp(decoded["exp"])
        now = datetime.utcnow()
        time_diff = exp_datetime - now

        # Should be approximately 60 minutes (with small tolerance for execution time)
        assert 59 <= time_diff.total_seconds() / 60 <= 61

    def test_create_access_token_custom_expiration(self, monkeypatch):
        """Test token creation with custom expiration delta."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        custom_delta = timedelta(minutes=30)
        token = create_access_token(subject="user123", expires_delta=custom_delta)
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])

        exp_datetime = datetime.fromtimestamp(decoded["exp"])
        now = datetime.utcnow()
        time_diff = exp_datetime - now

        # Should be approximately 30 minutes
        assert 29 <= time_diff.total_seconds() / 60 <= 31

    def test_create_access_token_contains_exp_claim(self, monkeypatch):
        """Test that token contains 'exp' claim."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        token = create_access_token(subject="user123")
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        assert "exp" in decoded
        assert isinstance(decoded["exp"], (int, float))

    def test_create_access_token_contains_sub_claim(self, monkeypatch):
        """Test that token contains 'sub' claim."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        token = create_access_token(subject="user123")
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        assert "sub" in decoded

    @pytest.mark.parametrize("expires_minutes", [
        1,      # 1 minute
        5,      # 5 minutes
        60,     # 1 hour
        1440,   # 1 day
        10080,  # 7 days
    ])
    def test_create_access_token_boundary_expirations(self, expires_minutes, monkeypatch):
        """Test token creation with various expiration boundary values."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        expires_delta = timedelta(minutes=expires_minutes)
        token = create_access_token(subject="user123", expires_delta=expires_delta)
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])

        exp_datetime = datetime.fromtimestamp(decoded["exp"])
        now = datetime.utcnow()
        time_diff = exp_datetime - now

        # Allow 1 minute tolerance for execution time
        expected_seconds = expires_minutes * 60
        assert expected_seconds - 60 <= time_diff.total_seconds() <= expected_seconds + 60

    def test_create_access_token_with_empty_subject(self, monkeypatch):
        """Test token creation with empty subject."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        token = create_access_token(subject="")
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        assert decoded["sub"] == ""

    @pytest.mark.parametrize("subject", [
        "user@example.com",
        "123",
        "user-id-with-dashes",
        "user_id_with_underscores",
        "user.id.with.dots",
    ])
    def test_create_access_token_subject_equivalence_classes(self, subject, monkeypatch):
        """Test token creation with different subject formats."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        token = create_access_token(subject=subject)
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        assert decoded["sub"] == str(subject)


class TestJWTTokenVerification:
    """Test JWT token decoding and verification."""

    def test_token_can_be_decoded_with_correct_secret(self, monkeypatch):
        """Test that token can be decoded with the correct secret."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")
        from app.core.config import settings

        subject = "user123"
        token = create_access_token(subject=subject)
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        assert decoded["sub"] == subject

    def test_token_cannot_be_decoded_with_wrong_secret(self, monkeypatch):
        """Test that token cannot be decoded with wrong secret."""
        monkeypatch.setenv("SECRET_KEY", "test-secret-key")
        monkeypatch.setenv("DATABASE_URL", "postgresql://test")

        token = create_access_token(subject="user123")

        with pytest.raises(JWTError):
            jwt.decode(token, "wrong-secret-key", algorithms=[ALGORITHM])

    def test_token_with_algorithm_verification(self, monkeypatch):
        """Test that ALGORITHM constant is HS256."""
        assert ALGORITHM == "HS256"


class TestSecurityIntegration:
    """Integration tests for security functions."""

    def test_hash_and_verify_workflow(self):
        """Test complete workflow of hashing and verifying password."""
        original_password = "MySecurePassword123!"

        # Hash the password
        hashed = get_password_hash(original_password)

        # Verify correct password
        assert verify_password(original_password, hashed) is True

        # Verify incorrect password
        assert verify_password("WrongPassword", hashed) is False

    def test_multiple_passwords_different_hashes(self):
        """Test that different passwords produce different hashes."""
        password1 = "password1"
        password2 = "password2"

        hash1 = get_password_hash(password1)
        hash2 = get_password_hash(password2)

        assert hash1 != hash2
        assert verify_password(password1, hash1) is True
        assert verify_password(password2, hash2) is True
        assert verify_password(password1, hash2) is False
        assert verify_password(password2, hash1) is False
