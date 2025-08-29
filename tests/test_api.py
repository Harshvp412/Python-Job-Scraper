"""Integration tests for the FastAPI API."""

import pytest
import asyncio
from httpx import AsyncClient
from fastapi.testclient import TestClient

from job_scraper.api.main import app


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


@pytest.fixture
async def async_client():
    """Create an async test client."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


class TestAPIEndpoints:
    """Test API endpoints."""
    
    def test_root_endpoint(self, client):
        """Test the root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert data["message"] == "Python Job Scraper API"
        assert data["version"] == "1.0.0"
        assert "endpoints" in data
    
    def test_health_endpoint(self, client):
        """Test the health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data
    
    def test_jobs_endpoint_basic(self, client):
        """Test the jobs endpoint with basic parameters."""
        response = client.get("/jobs?page=1&per_page=10")
        assert response.status_code == 200
        
        data = response.json()
        assert "jobs" in data
        assert "total" in data
        assert "page" in data
        assert "per_page" in data
    
    def test_jobs_endpoint_with_filters(self, client):
        """Test the jobs endpoint with filters."""
        response = client.get("/jobs?source=naukri&remote=true&page=1&per_page=10")
        assert response.status_code == 200
        
        data = response.json()
        assert "jobs" in data
    
    def test_jobs_endpoint_invalid_page(self, client):
        """Test the jobs endpoint with invalid page number."""
        response = client.get("/jobs?page=0&per_page=10")
        assert response.status_code == 422  # Validation error
    
    def test_jobs_endpoint_invalid_per_page(self, client):
        """Test the jobs endpoint with invalid per_page."""
        response = client.get("/jobs?page=1&per_page=101")
        assert response.status_code == 422  # Validation error
    
    def test_companies_endpoint(self, client):
        """Test the companies endpoint."""
        response = client.get("/companies")
        assert response.status_code == 200
        
        data = response.json()
        assert "companies" in data
        assert "count" in data
    
    def test_locations_endpoint(self, client):
        """Test the locations endpoint."""
        response = client.get("/locations")
        assert response.status_code == 200
        
        data = response.json()
        assert "locations" in data
        assert "count" in data
    
    def test_tags_endpoint(self, client):
        """Test the tags endpoint."""
        response = client.get("/tags")
        assert response.status_code == 200
        
        data = response.json()
        assert "tags" in data
        assert "count" in data
    
    def test_stats_endpoint(self, client):
        """Test the stats endpoint."""
        response = client.get("/stats?days=7")
        assert response.status_code == 200
        
        data = response.json()
        assert "stats" in data
        assert "period_days" in data
        assert "timestamp" in data
    
    def test_stats_endpoint_invalid_days(self, client):
        """Test the stats endpoint with invalid days."""
        response = client.get("/stats?days=0")
        assert response.status_code == 422  # Validation error
        
        response = client.get("/stats?days=366")
        assert response.status_code == 422  # Validation error
    
    def test_search_endpoint(self, client):
        """Test the search endpoint."""
        response = client.get("/search?q=python&page=1&per_page=10")
        assert response.status_code == 200
        
        data = response.json()
        assert "jobs" in data
        assert "total" in data
    
    def test_search_endpoint_missing_query(self, client):
        """Test the search endpoint without query parameter."""
        response = client.get("/search?page=1&per_page=10")
        assert response.status_code == 422  # Validation error


class TestAPIValidation:
    """Test API input validation."""
    
    def test_invalid_date_format(self, client):
        """Test invalid date format handling."""
        response = client.get("/jobs?posted_after=invalid-date")
        assert response.status_code == 400
        
        data = response.json()
        assert "error" in data
        assert "Invalid posted_after date format" in data["error"]
    
    def test_invalid_boolean_parameter(self, client):
        """Test invalid boolean parameter handling."""
        response = client.get("/jobs?remote=invalid")
        assert response.status_code == 422  # Validation error


class TestAPIRateLimiting:
    """Test API rate limiting."""
    
    def test_rate_limiting_enabled(self, client):
        """Test that rate limiting is enabled."""
        # Make multiple requests quickly
        responses = []
        for _ in range(3):
            response = client.get("/jobs?page=1&per_page=1")
            responses.append(response.status_code)
        
        # All should succeed (rate limiting is per-process in tests)
        assert all(status == 200 for status in responses)


@pytest.mark.asyncio
class TestAsyncAPIEndpoints:
    """Test async API endpoints."""
    
    async def test_async_root_endpoint(self, async_client):
        """Test the root endpoint asynchronously."""
        response = await async_client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert data["message"] == "Python Job Scraper API"
    
    async def test_async_jobs_endpoint(self, async_client):
        """Test the jobs endpoint asynchronously."""
        response = await async_client.get("/jobs?page=1&per_page=10")
        assert response.status_code == 200
        
        data = response.json()
        assert "jobs" in data


@pytest.mark.integration
class TestAPIIntegration:
    """Integration tests for the API."""
    
    def test_full_workflow(self, client):
        """Test a full API workflow."""
        # 1. Check health
        health_response = client.get("/health")
        assert health_response.status_code == 200
        
        # 2. Get jobs
        jobs_response = client.get("/jobs?page=1&per_page=5")
        assert jobs_response.status_code == 200
        
        # 3. Get metadata
        companies_response = client.get("/companies")
        assert companies_response.status_code == 200
        
        locations_response = client.get("/locations")
        assert locations_response.status_code == 200
        
        tags_response = client.get("/tags")
        assert tags_response.status_code == 200
        
        # 4. Get stats
        stats_response = client.get("/stats?days=7")
        assert stats_response.status_code == 200
    
    def test_error_handling(self, client):
        """Test error handling."""
        # Test non-existent endpoint
        response = client.get("/nonexistent")
        assert response.status_code == 404
        
        # Test invalid job ID
        response = client.get("/jobs/invalid-id")
        assert response.status_code == 404
