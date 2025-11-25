"""
Tests for WebSocket functionality.
"""

import pytest
from fastapi.testclient import TestClient
from server.app import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_websocket_connection(client):
    """Test WebSocket connection."""
    with client.websocket_connect("/ws") as websocket:
        # Send subscribe message
        websocket.send_json({"type": "subscribe"})
        
        # Should receive telemetry (or at least not error)
        # Note: This test may need adjustment based on actual implementation
        pass

