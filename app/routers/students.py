"""
API routes for Student operations.
"""
import logging
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.pagination import PaginatedResponse, create_paginated_response, get_pagination_params

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/students", tags=["students"])


@router.post("/", response_model=schemas.StudentResponse, status_code=201)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new student.
    
    Args:
        student: Student data
        db: Database session
        
    Returns:
        Created student
    """
    logger.info(f"POST /students - Creating student: {student.first_name} {student.last_name}")
    try:
        return crud.create_student(db=db, student=student)
    except ValueError as e:
        logger.error(f"Validation error creating student: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error creating student: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/", response_model=PaginatedResponse[schemas.StudentResponse])
def read_students(
    page: Optional[int] = Query(1, ge=1, description="Page number (1-indexed)"),
    page_size: Optional[int] = Query(20, ge=1, le=100, description="Number of items per page"),
    skip: Optional[int] = Query(None, ge=0, description="Number of records to skip (alternative to page)"),
    limit: Optional[int] = Query(None, ge=1, le=1000, description="Maximum number of records to return (alternative to page_size)"),
    school_id: Optional[int] = Query(None, description="Filter by school ID"),
    db: Session = Depends(get_db)
):
    """
    Get list of students with pagination and optional school filter.
    
    Supports both page-based (page, page_size) and offset-based (skip, limit) pagination.
    
    Args:
        page: Page number (1-indexed)
        page_size: Number of items per page
        skip: Number of records to skip (alternative to page)
        limit: Maximum number of records to return (alternative to page_size)
        school_id: Optional school ID to filter by
        db: Database session
        
    Returns:
        Paginated response with students and metadata
    """
    # Get pagination parameters (supports both page-based and skip/limit)
    pagination = get_pagination_params(page=page, page_size=page_size, skip=skip, limit=limit)
    
    logger.info(f"GET /students - Fetching students (page={pagination.page}, page_size={pagination.page_size}, school_id={school_id})")
    
    # Get total count
    total = crud.count_students(db=db, school_id=school_id)
    
    # Get paginated results
    students = crud.get_students(db=db, skip=pagination.skip, limit=pagination.limit, school_id=school_id)
    
    # Create paginated response
    return create_paginated_response(
        items=students,
        total=total,
        page=pagination.page,
        page_size=pagination.page_size
    )


@router.get("/{student_id}", response_model=schemas.StudentResponse)
def read_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a student by ID.
    
    Args:
        student_id: Student ID
        db: Database session
        
    Returns:
        Student data
    """
    logger.info(f"GET /students/{student_id}")
    db_student = crud.get_student(db=db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student


@router.put("/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int,
    student: schemas.StudentUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a student.
    
    Args:
        student_id: Student ID
        student: Updated student data
        db: Database session
        
    Returns:
        Updated student
    """
    logger.info(f"PUT /students/{student_id}")
    try:
        db_student = crud.update_student(db=db, student_id=student_id, student_update=student)
        if db_student is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return db_student
    except ValueError as e:
        logger.error(f"Validation error updating student: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{student_id}", status_code=204)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a student.
    
    Args:
        student_id: Student ID
        db: Database session
    """
    logger.info(f"DELETE /students/{student_id}")
    success = crud.delete_student(db=db, student_id=student_id)
    if not success:
        raise HTTPException(status_code=404, detail="Student not found")
