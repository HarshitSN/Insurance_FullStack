"""
Unit tests for app.core.config module.

Tests the Settings configuration class with various scenarios including:
- Default values
- Environment variable loading
- Required fields validation
- Boundary value testing
"""
import pytest
from unittest.mock import patch, MagicMock
from pydantic import ValidationError


def test_settings_default_values():
    """Test Settings class with default values where applicable."""
    from app.core.config import Settings

    # Mock environment variables for required fields
    with patch.dict('os.environ', {
        'SECRET_KEY': 'test_secret_key_123456789',
        'DATABASE_URL': 'postgresql://user:pass@localhost/db'
    }):
        settings = Settings()

        # Test default values
        assert settings.PROJECT_NAME == "Insurance Management Platform"
        assert settings.API_V1_STR == "/api/v1"
        assert settings.ACCESS_TOKEN_EXPIRE_MINUTES == 60 * 24 * 7  # 7 days
        assert settings.CORS_ORIGINS == "http://localhost:3000"

        # Test required fields are loaded
        assert settings.SECRET_KEY == 'test_secret_key_123456789'
        assert settings.DATABASE_URL == 'postgresql://user:pass@localhost/db'


def test_settings_custom_values():
    """Test Settings class with custom environment values."""
    from app.core.config import Settings

    custom_env = {
        'PROJECT_NAME': 'Custom Insurance Platform',
        'API_V1_STR': '/api/v2',
        'SECRET_KEY': 'custom_secret_key',
        'ACCESS_TOKEN_EXPIRE_MINUTES': '120',
        'CORS_ORIGINS': 'http://example.com,http://another.com',
        'DATABASE_URL': 'postgresql://custom:pass@db.example.com/insurance'
    }

    with patch.dict('os.environ', custom_env, clear=True):
        settings = Settings()

        assert settings.PROJECT_NAME == 'Custom Insurance Platform'
        assert settings.API_V1_STR == '/api/v2'
        assert settings.SECRET_KEY == 'custom_secret_key'
        assert settings.ACCESS_TOKEN_EXPIRE_MINUTES == 120
        assert settings.CORS_ORIGINS == 'http://example.com,http://another.com'
        assert settings.DATABASE_URL == 'postgresql://custom:pass@db.example.com/insurance'


def test_settings_missing_required_secret_key():
    """Test Settings validation fails when SECRET_KEY is missing."""
    from app.core.config import Settings

    with patch.dict('os.environ', {
        'DATABASE_URL': 'postgresql://user:pass@localhost/db'
    }, clear=True):
        with pytest.raises(ValidationError) as exc_info:
            Settings()

        # Verify SECRET_KEY is mentioned in the error
        assert 'SECRET_KEY' in str(exc_info.value)


def test_settings_missing_required_database_url():
    """Test Settings validation fails when DATABASE_URL is missing."""
    from app.core.config import Settings

    with patch.dict('os.environ', {
        'SECRET_KEY': 'test_secret_key'
    }, clear=True):
        with pytest.raises(ValidationError) as exc_info:
            Settings()

        # Verify DATABASE_URL is mentioned in the error
        assert 'DATABASE_URL' in str(exc_info.value)


def test_settings_boundary_access_token_expire_minutes_zero():
    """Test ACCESS_TOKEN_EXPIRE_MINUTES with boundary value of zero."""
    from app.core.config import Settings

    with patch.dict('os.environ', {
        'SECRET_KEY': 'test_secret',
        'DATABASE_URL': 'postgresql://user:pass@localhost/db',
        'ACCESS_TOKEN_EXPIRE_MINUTES': '0'
    }):
        settings = Settings()
        assert settings.ACCESS_TOKEN_EXPIRE_MINUTES == 0


def test_settings_boundary_access_token_expire_minutes_large():
    """Test ACCESS_TOKEN_EXPIRE_MINUTES with large value."""
    from app.core.config import Settings

    with patch.dict('os.environ', {
        'SECRET_KEY': 'test_secret',
        'DATABASE_URL': 'postgresql://user:pass@localhost/db',
        'ACCESS_TOKEN_EXPIRE_MINUTES': '525600'  # 1 year in minutes
    }):
        settings = Settings()
        assert settings.ACCESS_TOKEN_EXPIRE_MINUTES == 525600


def test_settings_empty_cors_origins():
    """Test CORS_ORIGINS with empty string."""
    from app.core.config import Settings

    with patch.dict('os.environ', {
        'SECRET_KEY': 'test_secret',
        'DATABASE_URL': 'postgresql://user:pass@localhost/db',
        'CORS_ORIGINS': ''
    }):
        settings = Settings()
        assert settings.CORS_ORIGINS == ''


def test_settings_multiple_cors_origins():
    """Test CORS_ORIGINS with multiple comma-separated values."""
    from app.core.config import Settings

    cors_value = 'http://localhost:3000,http://localhost:3001,https://example.com'
    with patch.dict('os.environ', {
        'SECRET_KEY': 'test_secret',
        'DATABASE_URL': 'postgresql://user:pass@localhost/db',
        'CORS_ORIGINS': cors_value
    }):
        settings = Settings()
        assert settings.CORS_ORIGINS == cors_value


def test_settings_singleton_instance():
    """Test that the settings singleton instance is accessible."""
    from app.core.config import settings

    # Verify the singleton exists and has expected attributes
    assert hasattr(settings, 'PROJECT_NAME')
    assert hasattr(settings, 'SECRET_KEY')
    assert hasattr(settings, 'DATABASE_URL')
    assert hasattr(settings, 'ACCESS_TOKEN_EXPIRE_MINUTES')


def test_settings_extra_fields_ignored():
    """Test that extra fields in environment are ignored due to extra='ignore'."""
    from app.core.config import Settings

    with patch.dict('os.environ', {
        'SECRET_KEY': 'test_secret',
        'DATABASE_URL': 'postgresql://user:pass@localhost/db',
        'UNKNOWN_FIELD': 'should_be_ignored',
        'ANOTHER_EXTRA': 'also_ignored'
    }):
        settings = Settings()

        # Should not raise an error, extra fields are ignored
        assert not hasattr(settings, 'UNKNOWN_FIELD')
        assert not hasattr(settings, 'ANOTHER_EXTRA')


def test_settings_api_v1_str_variations():
    """Test API_V1_STR with different valid path formats."""
    from app.core.config import Settings

    test_cases = [
        '/api/v1',
        '/api/v2',
        '/v1',
        '',
        '/custom/api/path'
    ]

    for api_str in test_cases:
        with patch.dict('os.environ', {
            'SECRET_KEY': 'test_secret',
            'DATABASE_URL': 'postgresql://user:pass@localhost/db',
            'API_V1_STR': api_str
        }):
            settings = Settings()
            assert settings.API_V1_STR == api_str
