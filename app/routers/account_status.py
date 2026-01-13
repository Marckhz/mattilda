"""
API routes for account status operations.
"""
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/account-status", tags=["account-status"])


@router.get("/schools/{school_id}", response_model=schemas.AccountStatusResponse)
def get_school_account_status(
    school_id: int,
    db: Session = Depends(get_db)
):
    """
    Get account status for a school.
    
    Returns:
        - total_invoiced: Total amount invoiced to all students
        - total_paid: Total amount paid
        - total_pending: Total amount pending
        - invoices: List of invoices with payment details
    
    Args:
        school_id: School ID
        db: Database session
        
    Returns:
        Account status response
    """
    logger.info(f"GET /account-status/schools/{school_id}")
    try:
        return crud.get_school_account_status(db=db, school_id=school_id)
    except ValueError as e:
        logger.error(f"Error getting school account status: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error getting school account status: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/students/{student_id}", response_model=schemas.AccountStatusResponse)
def get_student_account_status(
    student_id: int,
    db: Session = Depends(get_db)
):
    """
    Get account status for a student.
    
    Returns:
        - total_invoiced: Total amount invoiced to the student
        - total_paid: Total amount paid
        - total_pending: Total amount pending
        - invoices: List of invoices with payment details
    
    Args:
        student_id: Student ID
        db: Database session
        
    Returns:
        Account status response
    """
    logger.info(f"GET /account-status/students/{student_id}")
    try:
        return crud.get_student_account_status(db=db, student_id=student_id)
    except ValueError as e:
        logger.error(f"Error getting student account status: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error getting student account status: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
