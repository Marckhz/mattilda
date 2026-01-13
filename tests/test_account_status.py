"""
Tests for Account Status endpoints.
"""
import pytest
from fastapi import status
from datetime import datetime, timedelta


def test_get_student_account_status(client):
    """Test getting account status for a student."""
    # Create a school and student
    school_response = client.post(
        "/schools/",
        json={"name": "Test School"}
    )
    school_id = school_response.json()["id"]
    
    student_response = client.post(
        "/students/",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "school_id": school_id
        }
    )
    student_id = student_response.json()["id"]
    
    # Create invoices
    due_date1 = (datetime.now() + timedelta(days=30)).isoformat()
    due_date2 = (datetime.now() + timedelta(days=60)).isoformat()
    
    invoice1_response = client.post(
        "/invoices/",
        json={
            "invoice_number": "INV-001",
            "student_id": student_id,
            "amount": "50000.00",
            "due_date": due_date1
        }
    )
    
    client.post(
        "/invoices/",
        json={
            "invoice_number": "INV-002",
            "student_id": student_id,
            "amount": "30000.00",
            "due_date": due_date2
        }
    )
    
    # Get account status
    response = client.get(f"/account-status/students/{student_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_invoiced" in data
    assert "total_paid" in data
    assert "total_pending" in data
    assert "invoices" in data
    assert data["total_invoiced"] == "80000.00"
    assert len(data["invoices"]) == 2


def test_get_school_account_status(client):
    """Test getting account status for a school."""
    # Create a school
    school_response = client.post(
        "/schools/",
        json={"name": "Test School"}
    )
    school_id = school_response.json()["id"]
    
    # Create students
    student1_response = client.post(
        "/students/",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "school_id": school_id
        }
    )
    student1_id = student1_response.json()["id"]
    
    student2_response = client.post(
        "/students/",
        json={
            "first_name": "Jane",
            "last_name": "Smith",
            "school_id": school_id
        }
    )
    student2_id = student2_response.json()["id"]
    
    # Create invoices for both students
    due_date = (datetime.now() + timedelta(days=30)).isoformat()
    
    client.post(
        "/invoices/",
        json={
            "invoice_number": "INV-001",
            "student_id": student1_id,
            "amount": "50000.00",
            "due_date": due_date
        }
    )
    
    client.post(
        "/invoices/",
        json={
            "invoice_number": "INV-002",
            "student_id": student2_id,
            "amount": "40000.00",
            "due_date": due_date
        }
    )
    
    # Get account status
    response = client.get(f"/account-status/schools/{school_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_invoiced" in data
    assert "total_paid" in data
    assert "total_pending" in data
    assert "invoices" in data
    assert data["total_invoiced"] == "90000.00"
    assert len(data["invoices"]) == 2
