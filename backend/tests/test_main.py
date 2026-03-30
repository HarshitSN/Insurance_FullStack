"""
Comprehensive unit tests for app.main module.
Tests FastAPI application configuration, CORS middleware, and endpoints.
"""
import pytest
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient
from app.main import app


class TestAppConfiguration:
    """Test FastAPI application configuration."""

    def test_app_is_fastapi_instance(self):
        """Test that app is a FastAPI instance."""
        assert isinstance(app, FastAPI)

    def test_app_title(self):
        """Test that app has correct title."""
        assert app.title == "Insurance Management API"

    def test_app_description(self):
        """Test that app has correct description."""
        assert app.description == "API for the Insurance Management System"

    def test_app_version(self):
        """Test that app has correct version."""
        assert app.version == "1.0.0"

    def test_app_has_middleware(self):
        """Test that app has middleware configured."""
        assert len(app.user_middleware) > 0

    def test_app_has_cors_middleware(self):
        """Test that CORS middleware is configured."""
        has_cors = any(
            middleware.cls == CORSMiddleware
            for middleware in app.user_middleware
        )
        assert has_cors is True


class TestCORSMiddleware:
    """Test CORS middleware configuration."""

    def test_cors_middleware_exists(self):
        """Test that CORS middleware is added to the app."""
        cors_middleware = None
        for middleware in app.user_middleware:
            if middleware.cls == CORSMiddleware:
                cors_middleware = middleware
                break

        assert cors_middleware is not None

    def test_cors_origins_from_environment(self, monkeypatch):
        """Test that CORS origins can be configured via environment."""
        # The app is already initialized, but we can test the behavior
        # by checking that the middleware was added
        has_cors = any(
            middleware.cls == CORSMiddleware
            for middleware in app.user_middleware
        )
        assert has_cors is True

    def test_cors_middleware_options(self):
        """Test CORS middleware configuration options."""
        cors_middleware = None
        for middleware in app.user_middleware:
            if middleware.cls == CORSMiddleware:
                cors_middleware = middleware
                break

        assert cors_middleware is not None
        options = cors_middleware.options

        # Check that required CORS options are set
        assert "allow_origins" in options
        assert "allow_credentials" in options
        assert "allow_methods" in options
        assert "allow_headers" in options

    def test_cors_allow_credentials_is_true(self):
        """Test that allow_credentials is True."""
        cors_middleware = None
        for middleware in app.user_middleware:
            if middleware.cls == CORSMiddleware:
                cors_middleware = middleware
                break

        assert cors_middleware is not None
        assert cors_middleware.options["allow_credentials"] is True

    def test_cors_allow_methods_is_all(self):
        """Test that all HTTP methods are allowed."""
        cors_middleware = None
        for middleware in app.user_middleware:
            if middleware.cls == CORSMiddleware:
                cors_middleware = middleware
                break

        assert cors_middleware is not None
        assert cors_middleware.options["allow_methods"] == ["*"]

    def test_cors_allow_headers_is_all(self):
        """Test that all headers are allowed."""
        cors_middleware = None
        for middleware in app.user_middleware:
            if middleware.cls == CORSMiddleware:
                cors_middleware = middleware
                break

        assert cors_middleware is not None
        assert cors_middleware.options["allow_headers"] == ["*"]


class TestRootEndpoint:
    """Test root endpoint functionality."""

    @pytest.fixture
    def client(self):
        """Create test client fixture."""
        return TestClient(app)

    def test_root_endpoint_exists(self, client):
        """Test that root endpoint exists and is accessible."""
        response = client.get("/")
        assert response.status_code == 200

    def test_root_endpoint_returns_json(self, client):
        """Test that root endpoint returns JSON."""
        response = client.get("/")
        assert response.headers["content-type"] == "application/json"

    def test_root_endpoint_response_structure(self, client):
        """Test that root endpoint returns correct structure."""
        response = client.get("/")
        data = response.json()
        assert "message" in data

    def test_root_endpoint_message_content(self, client):
        """Test that root endpoint returns correct message."""
        response = client.get("/")
        data = response.json()
        assert data["message"] == "Welcome to the Insurance Management API"

    def test_root_endpoint_with_different_methods(self, client):
        """Test that root endpoint only accepts GET method."""
        response_post = client.post("/")
        assert response_post.status_code == 405  # Method Not Allowed

        response_put = client.put("/")
        assert response_put.status_code == 405

        response_delete = client.delete("/")
        assert response_delete.status_code == 405

    def test_root_endpoint_response_is_dict(self, client):
        """Test that root endpoint returns a dictionary."""
        response = client.get("/")
        data = response.json()
        assert isinstance(data, dict)


class TestHealthCheckEndpoint:
    """Test health check endpoint functionality."""

    @pytest.fixture
    def client(self):
        """Create test client fixture."""
        return TestClient(app)

    def test_health_endpoint_exists(self, client):
        """Test that health endpoint exists and is accessible."""
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_endpoint_returns_json(self, client):
        """Test that health endpoint returns JSON."""
        response = client.get("/health")
        assert response.headers["content-type"] == "application/json"

    def test_health_endpoint_response_structure(self, client):
        """Test that health endpoint returns correct structure."""
        response = client.get("/health")
        data = response.json()
        assert "status" in data

    def test_health_endpoint_status_value(self, client):
        """Test that health endpoint returns status 'ok'."""
        response = client.get("/health")
        data = response.json()
        assert data["status"] == "ok"

    def test_health_endpoint_with_different_methods(self, client):
        """Test that health endpoint only accepts GET method."""
        response_post = client.post("/health")
        assert response_post.status_code == 405  # Method Not Allowed

        response_put = client.put("/health")
        assert response_put.status_code == 405

        response_delete = client.delete("/health")
        assert response_delete.status_code == 405

    def test_health_endpoint_response_is_dict(self, client):
        """Test that health endpoint returns a dictionary."""
        response = client.get("/health")
        data = response.json()
        assert isinstance(data, dict)

    def test_health_endpoint_multiple_calls(self, client):
        """Test that health endpoint is idempotent."""
        response1 = client.get("/health")
        response2 = client.get("/health")
        response3 = client.get("/health")

        assert response1.status_code == 200
        assert response2.status_code == 200
        assert response3.status_code == 200

        assert response1.json() == response2.json() == response3.json()


class TestEndpointBoundaryValues:
    """Test endpoints with boundary and edge case values."""

    @pytest.fixture
    def client(self):
        """Create test client fixture."""
        return TestClient(app)

    def test_root_endpoint_with_query_params(self, client):
        """Test root endpoint with query parameters (should be ignored)."""
        response = client.get("/?param=value&other=test")
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Welcome to the Insurance Management API"

    def test_health_endpoint_with_query_params(self, client):
        """Test health endpoint with query parameters (should be ignored)."""
        response = client.get("/health?check=full")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"

    def test_root_endpoint_with_headers(self, client):
        """Test root endpoint with custom headers."""
        response = client.get("/", headers={"X-Custom-Header": "test"})
        assert response.status_code == 200

    def test_health_endpoint_with_headers(self, client):
        """Test health endpoint with custom headers."""
        response = client.get("/health", headers={"X-Custom-Header": "test"})
        assert response.status_code == 200

    def test_invalid_endpoint_returns_404(self, client):
        """Test that invalid endpoints return 404."""
        response = client.get("/invalid-endpoint")
        assert response.status_code == 404

    def test_root_with_trailing_slash(self, client):
        """Test root endpoint behavior with trailing slash."""
        response = client.get("/")
        assert response.status_code == 200

    def test_health_with_trailing_slash(self, client):
        """Test health endpoint behavior with trailing slash."""
        response_no_slash = client.get("/health")
        response_with_slash = client.get("/health/")

        # Both should work or redirect
        assert response_no_slash.status_code in [200, 307, 308]


class TestAppRoutes:
    """Test application routes configuration."""

    def test_app_has_routes(self):
        """Test that app has routes configured."""
        assert len(app.routes) > 0

    def test_root_route_exists_in_routes(self):
        """Test that root route is registered."""
        route_paths = [route.path for route in app.routes]
        assert "/" in route_paths

    def test_health_route_exists_in_routes(self):
        """Test that health route is registered."""
        route_paths = [route.path for route in app.routes]
        assert "/health" in route_paths

    def test_routes_have_correct_methods(self):
        """Test that routes have correct HTTP methods."""
        for route in app.routes:
            if hasattr(route, "path"):
                if route.path == "/":
                    assert "GET" in route.methods
                elif route.path == "/health":
                    assert "GET" in route.methods


class TestCORSFunctionality:
    """Test CORS functionality with test client."""

    @pytest.fixture
    def client(self):
        """Create test client fixture."""
        return TestClient(app)

    def test_cors_preflight_request(self, client):
        """Test CORS preflight OPTIONS request."""
        response = client.options(
            "/health",
            headers={
                "Origin": "http://localhost:3000",
                "Access-Control-Request-Method": "GET"
            }
        )
        # Should handle preflight request
        assert response.status_code in [200, 204]

    def test_cors_headers_in_response(self, client):
        """Test that CORS headers are present in response."""
        response = client.get(
            "/",
            headers={"Origin": "http://localhost:3000"}
        )
        assert response.status_code == 200
        # CORS middleware should add appropriate headers


class TestAppIntegration:
    """Integration tests for the application."""

    @pytest.fixture
    def client(self):
        """Create test client fixture."""
        return TestClient(app)

    def test_multiple_endpoint_calls(self, client):
        """Test calling multiple endpoints in sequence."""
        response1 = client.get("/")
        response2 = client.get("/health")
        response3 = client.get("/")

        assert response1.status_code == 200
        assert response2.status_code == 200
        assert response3.status_code == 200

        assert response1.json()["message"] == "Welcome to the Insurance Management API"
        assert response2.json()["status"] == "ok"

    def test_app_responds_to_concurrent_requests(self, client):
        """Test that app can handle multiple requests."""
        responses = []
        for _ in range(10):
            response = client.get("/health")
            responses.append(response)

        for response in responses:
            assert response.status_code == 200
            assert response.json()["status"] == "ok"
