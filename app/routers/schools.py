"""
API routes for School operations.
"""
import logging
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.pagination import PaginatedResponse, PaginationParams, create_paginated_response, get_pagination_params

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/schools", tags=["schools"])


@router.post("/", response_model=schemas.SchoolResponse, status_code=201)
def create_school(
    school: schemas.SchoolCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new school.
    
    Args:
        school: School data
        db: Database session
        
    Returns:
        Created school
    """
    logger.info(f"POST /schools - Creating school: {school.name}")
    try:
        return crud.create_school(db=db, school=school)
    except Exception as e:
        logger.error(f"Error creating school: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=PaginatedResponse[schemas.SchoolResponse])
def read_schools(
    page: Optional[int] = Query(1, ge=1, description="Page number (1-indexed)"),
    page_size: Optional[int] = Query(20, ge=1, le=100, description="Number of items per page"),
    skip: Optional[int] = Query(None, ge=0, description="Number of records to skip (alternative to page)"),
    limit: Optional[int] = Query(None, ge=1, le=1000, description="Maximum number of records to return (alternative to page_size)"),
    db: Session = Depends(get_db)
):
    """
    Get list of schools with pagination.
    
    Supports both page-based (page, page_size) and offset-based (skip, limit) pagination.
    
    Args:
        page: Page number (1-indexed)
        page_size: Number of items per page
        skip: Number of records to skip (alternative to page)
        limit: Maximum number of records to return (alternative to page_size)
        db: Database session
        
    Returns:
        Paginated response with schools and metadata
    """
    # Get pagination parameters (supports both page-based and skip/limit)
    pagination = get_pagination_params(page=page, page_size=page_size, skip=skip, limit=limit)
    
    logger.info(f"GET /schools - Fetching schools (page={pagination.page}, page_size={pagination.page_size})")
    
    # Get total count
    total = crud.count_schools(db=db)
    
    # Get paginated results
    schools = crud.get_schools(db=db, skip=pagination.skip, limit=pagination.limit)
    
    # Create paginated response
    return create_paginated_response(
        items=schools,
        total=total,
        page=pagination.page,
        page_size=pagination.page_size
    )


@router.get("/{school_id}", response_model=schemas.SchoolResponse)
def read_school(
    school_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a school by ID.
    
    Args:
        school_id: School ID
        db: Database session
        
    Returns:
        School data
    """
    logger.info(f"GET /schools/{school_id}")
    db_school = crud.get_school(db=db, school_id=school_id)
    if db_school is None:
        raise HTTPException(status_code=404, detail="School not found")
    return db_school


@router.put("/{school_id}", response_model=schemas.SchoolResponse)
def update_school(
    school_id: int,
    school: schemas.SchoolUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a school.
    
    Args:
        school_id: School ID
        school: Updated school data
        db: Database session
        
    Returns:
        Updated school
    """
    logger.info(f"PUT /schools/{school_id}")
    db_school = crud.update_school(db=db, school_id=school_id, school_update=school)
    if db_school is None:
        raise HTTPException(status_code=404, detail="School not found")
    return db_school


@router.delete("/{school_id}", status_code=204)
def delete_school(
    school_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a school.
    
    Args:
        school_id: School ID
        db: Database session
    """
    logger.info(f"DELETE /schools/{school_id}")
    success = crud.delete_school(db=db, school_id=school_id)
    if not success:
        raise HTTPException(status_code=404, detail="School not found")
