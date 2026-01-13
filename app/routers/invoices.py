"""
API routes for Invoice operations.
"""
import logging
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.pagination import PaginatedResponse, create_paginated_response, get_pagination_params

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/invoices", tags=["invoices"])


@router.post("/", response_model=schemas.InvoiceResponse, status_code=201)
def create_invoice(
    invoice: schemas.InvoiceCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new invoice.
    
    Args:
        invoice: Invoice data
        db: Database session
        
    Returns:
        Created invoice
    """
    logger.info(f"POST /invoices - Creating invoice: {invoice.invoice_number}")
    try:
        return crud.create_invoice(db=db, invoice=invoice)
    except ValueError as e:
        logger.error(f"Validation error creating invoice: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error creating invoice: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/", response_model=PaginatedResponse[schemas.InvoiceResponse])
def read_invoices(
    page: Optional[int] = Query(1, ge=1, description="Page number (1-indexed)"),
    page_size: Optional[int] = Query(20, ge=1, le=100, description="Number of items per page"),
    skip: Optional[int] = Query(None, ge=0, description="Number of records to skip (alternative to page)"),
    limit: Optional[int] = Query(None, ge=1, le=1000, description="Maximum number of records to return (alternative to page_size)"),
    student_id: Optional[int] = Query(None, description="Filter by student ID"),
    school_id: Optional[int] = Query(None, description="Filter by school ID"),
    db: Session = Depends(get_db)
):
    """
    Get list of invoices with pagination and optional filters.
    
    Supports both page-based (page, page_size) and offset-based (skip, limit) pagination.
    
    Args:
        page: Page number (1-indexed)
        page_size: Number of items per page
        skip: Number of records to skip (alternative to page)
        limit: Maximum number of records to return (alternative to page_size)
        student_id: Optional student ID to filter by
        school_id: Optional school ID to filter by
        db: Database session
        
    Returns:
        Paginated response with invoices and metadata
    """
    # Get pagination parameters (supports both page-based and skip/limit)
    pagination = get_pagination_params(page=page, page_size=page_size, skip=skip, limit=limit)
    
    logger.info(f"GET /invoices - Fetching invoices (page={pagination.page}, page_size={pagination.page_size}, student_id={student_id}, school_id={school_id})")
    
    # Get total count
    total = crud.count_invoices(db=db, student_id=student_id, school_id=school_id)
    
    # Get paginated results
    invoices = crud.get_invoices(db=db, skip=pagination.skip, limit=pagination.limit, student_id=student_id, school_id=school_id)
    
    # Create paginated response
    return create_paginated_response(
        items=invoices,
        total=total,
        page=pagination.page,
        page_size=pagination.page_size
    )


@router.get("/{invoice_id}", response_model=schemas.InvoiceResponse)
def read_invoice(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    """
    Get an invoice by ID.
    
    Args:
        invoice_id: Invoice ID
        db: Database session
        
    Returns:
        Invoice data
    """
    logger.info(f"GET /invoices/{invoice_id}")
    db_invoice = crud.get_invoice(db=db, invoice_id=invoice_id)
    if db_invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return db_invoice


@router.put("/{invoice_id}", response_model=schemas.InvoiceResponse)
def update_invoice(
    invoice_id: int,
    invoice: schemas.InvoiceUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an invoice.
    
    Args:
        invoice_id: Invoice ID
        invoice: Updated invoice data
        db: Database session
        
    Returns:
        Updated invoice
    """
    logger.info(f"PUT /invoices/{invoice_id}")
    try:
        db_invoice = crud.update_invoice(db=db, invoice_id=invoice_id, invoice_update=invoice)
        if db_invoice is None:
            raise HTTPException(status_code=404, detail="Invoice not found")
        return db_invoice
    except ValueError as e:
        logger.error(f"Validation error updating invoice: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{invoice_id}", status_code=204)
def delete_invoice(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete an invoice.
    
    Args:
        invoice_id: Invoice ID
        db: Database session
    """
    logger.info(f"DELETE /invoices/{invoice_id}")
    success = crud.delete_invoice(db=db, invoice_id=invoice_id)
    if not success:
        raise HTTPException(status_code=404, detail="Invoice not found")
