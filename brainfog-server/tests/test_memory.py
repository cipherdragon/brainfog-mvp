import pytest
from fastapi import status


def test_create_memory(client):
    """Test creating a new memory."""
    response = client.post(
        "/api/memory",
        json={
            "memory": "I met John at the conference last week",
            "keywords": ["john", "conference"]
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["memory"] == "I met John at the conference last week"
    assert len(data["keywords"]) == 2
    assert data["id"] is not None


def test_create_memory_without_keywords(client):
    """Test creating a memory without keywords."""
    response = client.post(
        "/api/memory",
        json={"memory": "Simple memory"}
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["memory"] == "Simple memory"
    assert data["keywords"] == []


def test_list_memories(client):
    """Test listing memories."""
    # Create some memories
    for i in range(3):
        client.post(
            "/api/memory",
            json={
                "memory": f"Memory {i}",
                "keywords": [f"keyword{i}"]
            }
        )
    
    response = client.get("/api/memory")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert len(data) == 3


def test_get_memory(client):
    """Test getting a specific memory."""
    # Create a memory
    create_response = client.post(
        "/api/memory",
        json={
            "memory": "Test memory",
            "keywords": ["test"]
        }
    )
    memory_id = create_response.json()["id"]
    
    # Get the memory
    response = client.get(f"/api/memory/{memory_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == memory_id
    assert data["memory"] == "Test memory"


def test_get_nonexistent_memory(client):
    """Test getting a non-existent memory."""
    response = client.get("/api/memory/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_update_memory(client):
    """Test updating a memory."""
    # Create a memory
    create_response = client.post(
        "/api/memory",
        json={
            "memory": "Original memory",
            "keywords": ["original"]
        }
    )
    memory_id = create_response.json()["id"]
    
    # Update the memory
    response = client.put(
        f"/api/memory/{memory_id}",
        json={
            "memory": "Updated memory",
            "keywords": ["updated"]
        }
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["memory"] == "Updated memory"
    assert len(data["keywords"]) == 1


def test_delete_memory(client):
    """Test deleting a memory."""
    # Create a memory
    create_response = client.post(
        "/api/memory",
        json={
            "memory": "Memory to delete",
            "keywords": ["delete"]
        }
    )
    memory_id = create_response.json()["id"]
    
    # Delete the memory
    response = client.delete(f"/api/memory/{memory_id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Verify it's deleted
    get_response = client.get(f"/api/memory/{memory_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND


def test_search_memories(client):
    """Test searching memories."""
    # Create some memories
    client.post(
        "/api/memory",
        json={
            "memory": "I love Python programming",
            "keywords": ["python", "programming"]
        }
    )
    client.post(
        "/api/memory",
        json={
            "memory": "I enjoy JavaScript development",
            "keywords": ["javascript", "development"]
        }
    )
    
    # Search for Python
    response = client.get("/api/search?q=Python")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["count"] >= 1
    assert any("Python" in m["memory"] for m in data["results"])
