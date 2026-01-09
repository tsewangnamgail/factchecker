from fastapi.testclient import TestClient
from main import app
import pytest

client = TestClient(app)

def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "message": "Fact-Checker API is running"
    }

def test_validate_url_valid():
    """Test URL validation with a valid URL."""
    response = client.post(
        "/api/validate-url",
        json={"url": "https://www.google.com"}
    )
    assert response.status_code == 200
    assert response.json()["valid"] is True

def test_validate_url_invalid():
    """Test URL validation with an invalid URL."""
    response = client.post(
        "/api/validate-url",
        json={"url": "not-a-url"}
    )
    assert response.status_code == 200
    assert response.json()["valid"] is False

def test_fact_check_validation_error():
    """Test fact check endpoint with missing data."""
    response = client.post(
        "/api/fact-check",
        json={}  # Missing 'urls'
    )
    assert response.status_code == 422
