"""
Tests for Student endpoints.
"""
import pytest
from fastapi import status


def test_create_student(client):
    """Test creating a student."""
    # Create a school first
    school_response = client.post(
        "/schools/",
        json={"name": "Test School", "address": "123 Test St"}
    )
    school_id = school_response.json()["id"]
    
    # Create a student
    response = client.post(
        "/students/",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "email": "john.doe@example.com",
            "school_id": school_id
        }
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["first_name"] == "John"
    assert data["last_name"] == "Doe"
    assert data["id"] is not None


def test_get_students(client):
    """Test getting list of students."""
    # Create a school and student first
    school_response = client.post(
        "/schools/",
        json={"name": "Test School"}
    )
    school_id = school_response.json()["id"]
    
    client.post(
        "/students/",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "school_id": school_id
        }
    )
    
    response = client.get("/students/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_student(client):
    """Test getting a specific student."""
    # Create a school and student first
    school_response = client.post(
        "/schools/",
        json={"name": "Test School"}
    )
    school_id = school_response.json()["id"]
    
    create_response = client.post(
        "/students/",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "school_id": school_id
        }
    )
    student_id = create_response.json()["id"]
    
    response = client.get(f"/students/{student_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == student_id
    assert data["first_name"] == "John"


def test_create_student_invalid_school(client):
    """Test creating a student with invalid school ID."""
    response = client.post(
        "/students/",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "school_id": 99999  # Non-existent school
        }
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST
