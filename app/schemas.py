"""
Pydantic schemas for request/response validation.
"""
import logging
from datetime import datetime
from decimal import Decimal
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field, ConfigDict

from app.models import InvoiceStatus, PaymentStatus

logger = logging.getLogger(__name__)


# School Schemas
class SchoolBase(BaseModel):
    """Base schema for School."""
    name: str = Field(..., min_length=1, max_length=255)
    address: Optional[str] = Field(None, max_length=500)
    phone: Optional[str] = Field(None, max_length=50)
    email: Optional[EmailStr] = None


class SchoolCreate(SchoolBase):
    """Schema for creating a School."""
    pass


class SchoolUpdate(BaseModel):
    """Schema for updating a School."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    address: Optional[str] = Field(None, max_length=500)
    phone: Optional[str] = Field(None, max_length=50)
    email: Optional[EmailStr] = None


class SchoolResponse(SchoolBase):
    """Schema for School response."""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)


# Student Schemas
class StudentBase(BaseModel):
    """Base schema for Student."""
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=50)
    school_id: int


class StudentCreate(StudentBase):
    """Schema for creating a Student."""
    pass


class StudentUpdate(BaseModel):
    """Schema for updating a Student."""
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=50)
    school_id: Optional[int] = None


class StudentResponse(StudentBase):
    """Schema for Student response."""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    school: Optional[SchoolResponse] = None
    
    model_config = ConfigDict(from_attributes=True)


# Invoice Schemas
class InvoiceBase(BaseModel):
    """Base schema for Invoice."""
    invoice_number: str = Field(..., min_length=1, max_length=50)
    student_id: int
    amount: Decimal = Field(..., gt=0)
    due_date: datetime
    description: Optional[str] = Field(None, max_length=1000)
    status: InvoiceStatus = InvoiceStatus.PENDING


class InvoiceCreate(InvoiceBase):
    """Schema for creating an Invoice."""
    pass


class InvoiceUpdate(BaseModel):
    """Schema for updating an Invoice."""
    invoice_number: Optional[str] = Field(None, min_length=1, max_length=50)
    student_id: Optional[int] = None
    amount: Optional[Decimal] = Field(None, gt=0)
    due_date: Optional[datetime] = None
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional[InvoiceStatus] = None


class InvoiceResponse(InvoiceBase):
    """Schema for Invoice response."""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    student: Optional[StudentResponse] = None
    
    model_config = ConfigDict(from_attributes=True)


# Payment Schemas
class PaymentBase(BaseModel):
    """Base schema for Payment."""
    invoice_id: int
    amount: Decimal = Field(..., gt=0)
    payment_date: datetime
    payment_method: Optional[str] = Field(None, max_length=50)
    reference: Optional[str] = Field(None, max_length=100)
    notes: Optional[str] = Field(None, max_length=500)
    status: PaymentStatus = PaymentStatus.COMPLETED


class PaymentCreate(PaymentBase):
    """Schema for creating a Payment."""
    pass


class PaymentResponse(PaymentBase):
    """Schema for Payment response."""
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Account Status Schemas
class InvoiceSummary(BaseModel):
    """Summary of an invoice with payment information."""
    invoice_id: int
    invoice_number: str
    amount: Decimal
    paid_amount: Decimal
    pending_amount: Decimal
    status: InvoiceStatus
    due_date: datetime
    
    model_config = ConfigDict(from_attributes=True)


class AccountStatusResponse(BaseModel):
    """Account status response for School or Student."""
    total_invoiced: Decimal
    total_paid: Decimal
    total_pending: Decimal
    invoices: List[InvoiceSummary]
    
    model_config = ConfigDict(from_attributes=True)


# Pagination Schema (deprecated - use app.pagination.PaginatedResponse instead)
# Kept for backward compatibility
class PaginatedResponse(BaseModel):
    """Generic paginated response."""
    items: List[BaseModel]
    total: int
    page: int
    page_size: int
    total_pages: int
