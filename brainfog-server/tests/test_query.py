import pytest
from fastapi import status


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data


def test_root_endpoint(client):
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["name"] == "BrainFog API"
    assert "version" in data
    assert "docs" in data


def test_query_without_memories(client):
    """Test querying without any memories."""
    response = client.post(
        "/api/query",
        json={"query": "Who is John?"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["query"] == "Who is John?"
    assert "response" in data


def test_query_with_memories(client):
    """Test querying with relevant memories."""
    # Create a memory
    client.post(
        "/api/memory",
        json={
            "memory": "John is a software engineer at Acme Corp",
            "keywords": ["john", "engineer", "acme"]
        }
    )
    
    # Query about John
    response = client.post(
        "/api/query",
        json={"query": "Who is John?"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["query"] == "Who is John?"
    assert "response" in data
    assert "relevant_memories" in data


def test_query_with_context(client):
    """Test querying with additional context."""
    response = client.post(
        "/api/query",
        json={
            "query": "What should I do?",
            "context": "I have a meeting tomorrow"
        }
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["query"] == "What should I do?"
    assert "response" in data
