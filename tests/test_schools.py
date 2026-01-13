"""
Tests for School endpoints.
"""
import pytest
from fastapi import status


def test_create_school(client):
    """Test creating a school."""
    response = client.post(
        "/schools/",
        json={
            "name": "Test School",
            "address": "123 Test St",
            "phone": "+54 11 1234-5678",
            "email": "test@school.com"
        }
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["name"] == "Test School"
    assert data["id"] is not None


def test_get_schools(client):
    """Test getting list of schools."""
    # Create a school first
    client.post(
        "/schools/",
        json={"name": "Test School", "address": "123 Test St"}
    )
    
    response = client.get("/schools/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_school(client):
    """Test getting a specific school."""
    # Create a school first
    create_response = client.post(
        "/schools/",
        json={"name": "Test School", "address": "123 Test St"}
    )
    school_id = create_response.json()["id"]
    
    response = client.get(f"/schools/{school_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == school_id
    assert data["name"] == "Test School"


def test_update_school(client):
    """Test updating a school."""
    # Create a school first
    create_response = client.post(
        "/schools/",
        json={"name": "Test School", "address": "123 Test St"}
    )
    school_id = create_response.json()["id"]
    
    # Update the school
    response = client.put(
        f"/schools/{school_id}",
        json={"name": "Updated School", "phone": "+54 11 9999-9999"}
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["name"] == "Updated School"
    assert data["phone"] == "+54 11 9999-9999"


def test_delete_school(client):
    """Test deleting a school."""
    # Create a school first
    create_response = client.post(
        "/schools/",
        json={"name": "Test School", "address": "123 Test St"}
    )
    school_id = create_response.json()["id"]
    
    # Delete the school
    response = client.delete(f"/schools/{school_id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Verify it's deleted
    get_response = client.get(f"/schools/{school_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND
