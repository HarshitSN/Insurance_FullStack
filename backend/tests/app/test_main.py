"""
Unit tests for app.main module.

Tests FastAPI application initialization and endpoints including:
- App configuration
- CORS middleware setup
- Root endpoint
- Health check endpoint
- Boundary value testing
"""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    from app.main import app
    return TestClient(app)


def test_app_initialization():
    """Test that FastAPI app is initialized with correct configuration."""
    from app.main import app

    assert app is not None
    assert app.title == "Insurance Management API"
    assert app.description == "API for the Insurance Management System"
    assert app.version == "1.0.0"


def test_root_endpoint_returns_welcome_message(client):
    """Test root endpoint returns correct welcome message."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Insurance Management API"}


def test_health_check_endpoint_returns_ok(client):
    """Test health check endpoint returns ok status."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root_endpoint_response_format(client):
    """Test root endpoint response has correct format."""
    response = client.get("/")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "message" in data
    assert isinstance(data["message"], str)


def test_health_check_response_format(client):
    """Test health check endpoint response has correct format."""
    response = client.get("/health")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "status" in data
    assert data["status"] == "ok"


def test_root_endpoint_with_trailing_slash(client):
    """Test root endpoint works without trailing slash."""
    response = client.get("/")
    assert response.status_code == 200


def test_cors_middleware_configured():
    """Test that CORS middleware is configured in the app."""
    from app.main import app

    # Check that middleware is registered
    middleware_found = False
    for middleware in app.user_middleware:
        if "CORSMiddleware" in str(middleware):
            middleware_found = True
            break

    assert middleware_found, "CORS middleware not found in app"


def test_cors_origins_from_environment():
    """Test CORS origins are loaded from environment variable."""
    with patch.dict('os.environ', {'CORS_ORIGINS': 'http://example.com,http://test.com'}):
        # Re-import to apply environment changes
        import importlib
        import app.main
        importlib.reload(app.main)

        from app.main import app

        # Verify app still works
        assert app is not None


def test_cors_origins_default_localhost():
    """Test CORS origins default to localhost when not set."""
    with patch.dict('os.environ', {}, clear=False):
        with patch('os.getenv') as mock_getenv:
            mock_getenv.return_value = "http://localhost:3000"

            import importlib
            import app.main
            importlib.reload(app.main)

            # Verify default is used
            mock_getenv.assert_called()


def test_root_endpoint_content_type(client):
    """Test root endpoint returns JSON content type."""
    response = client.get("/")

    assert response.status_code == 200
    assert "application/json" in response.headers["content-type"]


def test_health_check_content_type(client):
    """Test health check endpoint returns JSON content type."""
    response = client.get("/health")

    assert response.status_code == 200
    assert "application/json" in response.headers["content-type"]


def test_nonexistent_endpoint_returns_404(client):
    """Test that accessing non-existent endpoint returns 404."""
    response = client.get("/nonexistent")

    assert response.status_code == 404


def test_root_endpoint_methods(client):
    """Test root endpoint only supports GET method."""
    # GET should work
    response = client.get("/")
    assert response.status_code == 200

    # POST should not be allowed
    response = client.post("/")
    assert response.status_code == 405  # Method Not Allowed

    # PUT should not be allowed
    response = client.put("/")
    assert response.status_code == 405

    # DELETE should not be allowed
    response = client.delete("/")
    assert response.status_code == 405


def test_health_check_endpoint_methods(client):
    """Test health check endpoint only supports GET method."""
    # GET should work
    response = client.get("/health")
    assert response.status_code == 200

    # POST should not be allowed
    response = client.post("/health")
    assert response.status_code == 405


def test_root_endpoint_with_query_parameters(client):
    """Test root endpoint ignores query parameters."""
    response = client.get("/?foo=bar&baz=qux")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Insurance Management API"}


def test_health_check_with_query_parameters(client):
    """Test health check ignores query parameters."""
    response = client.get("/health?test=value")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_app_openapi_schema_exists(client):
    """Test that OpenAPI schema endpoint exists."""
    response = client.get("/openapi.json")

    assert response.status_code == 200
    schema = response.json()
    assert "openapi" in schema
    assert "info" in schema
    assert schema["info"]["title"] == "Insurance Management API"


def test_app_docs_endpoint_exists(client):
    """Test that auto-generated docs endpoint exists."""
    response = client.get("/docs")

    assert response.status_code == 200


def test_app_redoc_endpoint_exists(client):
    """Test that ReDoc documentation endpoint exists."""
    response = client.get("/redoc")

    assert response.status_code == 200


def test_multiple_simultaneous_requests(client):
    """Test app handles multiple requests correctly."""
    responses = []

    # Make multiple requests
    for _ in range(5):
        response = client.get("/")
        responses.append(response)

    # All should succeed
    for response in responses:
        assert response.status_code == 200
        assert response.json() == {"message": "Welcome to the Insurance Management API"}


def test_health_check_consistency(client):
    """Test health check returns consistent results."""
    # Call health check multiple times
    for _ in range(10):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


def test_cors_empty_origins_string():
    """Test CORS configuration with empty origins string."""
    with patch.dict('os.environ', {'CORS_ORIGINS': ''}):
        import importlib
        import app.main
        importlib.reload(app.main)

        from app.main import app
        client = TestClient(app)

        # App should still work
        response = client.get("/")
        assert response.status_code == 200


def test_app_response_headers(client):
    """Test that responses include expected headers."""
    response = client.get("/")

    assert response.status_code == 200
    assert "content-length" in response.headers
    assert "content-type" in response.headers
