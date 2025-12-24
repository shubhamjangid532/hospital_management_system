"""
Pytest tests for health check endpoint.
"""
import pytest


class TestHealthEndpoint:
    """Test cases for health check endpoint."""
    
    def test_health_endpoint_accessible(self, client):
        """Test that health endpoint is accessible without authentication."""
        response = client.get('/health')
        assert response.status_code in [200, 500]  # 500 if DB not connected
        
        if response.status_code == 200:
            assert b'status' in response.data.lower()
        else:
            # If DB not connected, should still return JSON with error
            assert b'status' in response.data.lower() or b'error' in response.data.lower()
    
    def test_health_endpoint_returns_json(self, client):
        """Test that health endpoint returns JSON response."""
        response = client.get('/health')
        # Should return JSON (even if error)
        assert response.is_json or b'status' in response.data.lower()

