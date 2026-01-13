"""
Tests for Invoice endpoints.
"""
import pytest
from fastapi import status
from datetime import datetime, timedelta


def test_create_invoice(client):
    """Test creating an invoice."""
    # Create a school and student first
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
    
    # Create an invoice
    due_date = (datetime.now() + timedelta(days=30)).isoformat()
    response = client.post(
        "/invoices/",
        json={
            "invoice_number": "INV-001",
            "student_id": student_id,
            "amount": "50000.00",
            "due_date": due_date,
            "description": "Test invoice"
        }
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["invoice_number"] == "INV-001"
    assert data["amount"] == "50000.00"
    assert data["id"] is not None


def test_get_invoices(client):
    """Test getting list of invoices."""
    # Create a school, student, and invoice first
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
    
    due_date = (datetime.now() + timedelta(days=30)).isoformat()
    client.post(
        "/invoices/",
        json={
            "invoice_number": "INV-001",
            "student_id": student_id,
            "amount": "50000.00",
            "due_date": due_date
        }
    )
    
    response = client.get("/invoices/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_create_invoice_duplicate_number(client):
    """Test creating an invoice with duplicate invoice number."""
    # Create a school and student first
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
    
    due_date = (datetime.now() + timedelta(days=30)).isoformat()
    invoice_data = {
        "invoice_number": "INV-001",
        "student_id": student_id,
        "amount": "50000.00",
        "due_date": due_date
    }
    
    # Create first invoice
    client.post("/invoices/", json=invoice_data)
    
    # Try to create duplicate
    response = client.post("/invoices/", json=invoice_data)
    assert response.status_code == status.HTTP_400_BAD_REQUEST
