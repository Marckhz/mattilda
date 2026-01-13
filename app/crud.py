"""
CRUD operations for database models.
"""
import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from decimal import Decimal

from app import models, schemas

logger = logging.getLogger(__name__)


# School CRUD
def get_school(db: Session, school_id: int) -> Optional[models.School]:
    """
    Get a school by ID.
    
    Args:
        db: Database session
        school_id: School ID
        
    Returns:
        School model or None
    """
    logger.debug(f"Fetching school with ID: {school_id}")
    
    # Datadog database query tracking (commented - uncomment when Datadog is available)
    # import time
    # from app import datadog
    # start_time = time.time()
    # try:
    #     result = db.query(models.School).filter(models.School.id == school_id).first()
    #     duration = time.time() - start_time
    #     datadog.track_database_query("select", "schools", duration, success=True)
    #     return result
    # except Exception as e:
    #     duration = time.time() - start_time
    #     datadog.track_database_query("select", "schools", duration, success=False)
    #     raise
    
    # Current implementation (without Datadog)
    return db.query(models.School).filter(models.School.id == school_id).first()


def get_schools(db: Session, skip: int = 0, limit: int = 100) -> List[models.School]:
    """
    Get list of schools with pagination.
    
    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return
        
    Returns:
        List of School models
    """
    logger.debug(f"Fetching schools with skip={skip}, limit={limit}")
    return db.query(models.School).offset(skip).limit(limit).all()


def count_schools(db: Session) -> int:
    """
    Count total number of schools.
    
    Args:
        db: Database session
        
    Returns:
        Total count of schools
    """
    logger.debug("Counting schools")
    return db.query(models.School).count()


def create_school(db: Session, school: schemas.SchoolCreate) -> models.School:
    """
    Create a new school.
    
    Args:
        db: Database session
        school: School creation schema
        
    Returns:
        Created School model
    """
    logger.info(f"Creating school: {school.name}")
    db_school = models.School(**school.model_dump())
    db.add(db_school)
    db.commit()
    db.refresh(db_school)
    return db_school


def update_school(db: Session, school_id: int, school_update: schemas.SchoolUpdate) -> Optional[models.School]:
    """
    Update a school.
    
    Args:
        db: Database session
        school_id: School ID
        school_update: School update schema
        
    Returns:
        Updated School model or None
    """
    logger.info(f"Updating school with ID: {school_id}")
    db_school = get_school(db, school_id)
    if not db_school:
        return None
    
    update_data = school_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_school, field, value)
    
    db.commit()
    db.refresh(db_school)
    return db_school


def delete_school(db: Session, school_id: int) -> bool:
    """
    Delete a school.
    
    Args:
        db: Database session
        school_id: School ID
        
    Returns:
        True if deleted, False if not found
    """
    logger.info(f"Deleting school with ID: {school_id}")
    db_school = get_school(db, school_id)
    if not db_school:
        return False
    
    db.delete(db_school)
    db.commit()
    return True


# Student CRUD
def get_student(db: Session, student_id: int) -> Optional[models.Student]:
    """
    Get a student by ID.
    
    Args:
        db: Database session
        student_id: Student ID
        
    Returns:
        Student model or None
    """
    logger.debug(f"Fetching student with ID: {student_id}")
    return db.query(models.Student).filter(models.Student.id == student_id).first()


def get_students(db: Session, skip: int = 0, limit: int = 100, school_id: Optional[int] = None) -> List[models.Student]:
    """
    Get list of students with pagination and optional school filter.
    
    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return
        school_id: Optional school ID to filter by
        
    Returns:
        List of Student models
    """
    logger.debug(f"Fetching students with skip={skip}, limit={limit}, school_id={school_id}")
    query = db.query(models.Student)
    if school_id:
        query = query.filter(models.Student.school_id == school_id)
    return query.offset(skip).limit(limit).all()


def count_students(db: Session, school_id: Optional[int] = None) -> int:
    """
    Count total number of students.
    
    Args:
        db: Database session
        school_id: Optional school ID to filter by
        
    Returns:
        Total count of students
    """
    logger.debug(f"Counting students with school_id={school_id}")
    query = db.query(models.Student)
    if school_id:
        query = query.filter(models.Student.school_id == school_id)
    return query.count()


def create_student(db: Session, student: schemas.StudentCreate) -> models.Student:
    """
    Create a new student.
    
    Args:
        db: Database session
        student: Student creation schema
        
    Returns:
        Created Student model
    """
    logger.info(f"Creating student: {student.first_name} {student.last_name}")
    # Verify school exists
    school = get_school(db, student.school_id)
    if not school:
        raise ValueError(f"School with ID {student.school_id} does not exist")
    
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def update_student(db: Session, student_id: int, student_update: schemas.StudentUpdate) -> Optional[models.Student]:
    """
    Update a student.
    
    Args:
        db: Database session
        student_id: Student ID
        student_update: Student update schema
        
    Returns:
        Updated Student model or None
    """
    logger.info(f"Updating student with ID: {student_id}")
    db_student = get_student(db, student_id)
    if not db_student:
        return None
    
    # Verify school exists if school_id is being updated
    if student_update.school_id is not None:
        school = get_school(db, student_update.school_id)
        if not school:
            raise ValueError(f"School with ID {student_update.school_id} does not exist")
    
    update_data = student_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_student, field, value)
    
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int) -> bool:
    """
    Delete a student.
    
    Args:
        db: Database session
        student_id: Student ID
        
    Returns:
        True if deleted, False if not found
    """
    logger.info(f"Deleting student with ID: {student_id}")
    db_student = get_student(db, student_id)
    if not db_student:
        return False
    
    db.delete(db_student)
    db.commit()
    return True


# Invoice CRUD
def get_invoice(db: Session, invoice_id: int) -> Optional[models.Invoice]:
    """
    Get an invoice by ID.
    
    Args:
        db: Database session
        invoice_id: Invoice ID
        
    Returns:
        Invoice model or None
    """
    logger.debug(f"Fetching invoice with ID: {invoice_id}")
    return db.query(models.Invoice).filter(models.Invoice.id == invoice_id).first()


def get_invoices(db: Session, skip: int = 0, limit: int = 100, 
                 student_id: Optional[int] = None, 
                 school_id: Optional[int] = None) -> List[models.Invoice]:
    """
    Get list of invoices with pagination and optional filters.
    
    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return
        student_id: Optional student ID to filter by
        school_id: Optional school ID to filter by (through student)
        
    Returns:
        List of Invoice models
    """
    logger.debug(f"Fetching invoices with skip={skip}, limit={limit}, student_id={student_id}, school_id={school_id}")
    query = db.query(models.Invoice)
    
    if student_id:
        query = query.filter(models.Invoice.student_id == student_id)
    elif school_id:
        query = query.join(models.Student).filter(models.Student.school_id == school_id)
    
    return query.offset(skip).limit(limit).all()


def count_invoices(db: Session, 
                   student_id: Optional[int] = None, 
                   school_id: Optional[int] = None) -> int:
    """
    Count total number of invoices.
    
    Args:
        db: Database session
        student_id: Optional student ID to filter by
        school_id: Optional school ID to filter by (through student)
        
    Returns:
        Total count of invoices
    """
    logger.debug(f"Counting invoices with student_id={student_id}, school_id={school_id}")
    query = db.query(models.Invoice)
    
    if student_id:
        query = query.filter(models.Invoice.student_id == student_id)
    elif school_id:
        query = query.join(models.Student).filter(models.Student.school_id == school_id)
    
    return query.count()


def create_invoice(db: Session, invoice: schemas.InvoiceCreate) -> models.Invoice:
    """
    Create a new invoice.
    
    Args:
        db: Database session
        invoice: Invoice creation schema
        
    Returns:
        Created Invoice model
    """
    logger.info(f"Creating invoice: {invoice.invoice_number}")
    # Verify student exists
    student = get_student(db, invoice.student_id)
    if not student:
        raise ValueError(f"Student with ID {invoice.student_id} does not exist")
    
    # Check if invoice number already exists
    existing = db.query(models.Invoice).filter(
        models.Invoice.invoice_number == invoice.invoice_number
    ).first()
    if existing:
        raise ValueError(f"Invoice number {invoice.invoice_number} already exists")
    
    db_invoice = models.Invoice(**invoice.model_dump())
    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)
    return db_invoice


def update_invoice(db: Session, invoice_id: int, invoice_update: schemas.InvoiceUpdate) -> Optional[models.Invoice]:
    """
    Update an invoice.
    
    Args:
        db: Database session
        invoice_id: Invoice ID
        invoice_update: Invoice update schema
        
    Returns:
        Updated Invoice model or None
    """
    logger.info(f"Updating invoice with ID: {invoice_id}")
    db_invoice = get_invoice(db, invoice_id)
    if not db_invoice:
        return None
    
    # Verify student exists if student_id is being updated
    if invoice_update.student_id is not None:
        student = get_student(db, invoice_update.student_id)
        if not student:
            raise ValueError(f"Student with ID {invoice_update.student_id} does not exist")
    
    # Check if invoice number already exists (if being updated)
    if invoice_update.invoice_number and invoice_update.invoice_number != db_invoice.invoice_number:
        existing = db.query(models.Invoice).filter(
            and_(
                models.Invoice.invoice_number == invoice_update.invoice_number,
                models.Invoice.id != invoice_id
            )
        ).first()
        if existing:
            raise ValueError(f"Invoice number {invoice_update.invoice_number} already exists")
    
    update_data = invoice_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_invoice, field, value)
    
    db.commit()
    db.refresh(db_invoice)
    return db_invoice


def delete_invoice(db: Session, invoice_id: int) -> bool:
    """
    Delete an invoice.
    
    Args:
        db: Database session
        invoice_id: Invoice ID
        
    Returns:
        True if deleted, False if not found
    """
    logger.info(f"Deleting invoice with ID: {invoice_id}")
    db_invoice = get_invoice(db, invoice_id)
    if not db_invoice:
        return False
    
    db.delete(db_invoice)
    db.commit()
    return True


# Account Status Functions
def get_school_account_status(db: Session, school_id: int) -> schemas.AccountStatusResponse:
    """
    Get account status for a school.
    
    Args:
        db: Database session
        school_id: School ID
        
    Returns:
        AccountStatusResponse with totals and invoice summaries
    """
    logger.info(f"Calculating account status for school ID: {school_id}")
    
    # Verify school exists
    school = get_school(db, school_id)
    if not school:
        raise ValueError(f"School with ID {school_id} does not exist")
    
    # Get all invoices for students in this school
    invoices = db.query(models.Invoice).join(models.Student).filter(
        models.Student.school_id == school_id
    ).all()
    
    total_invoiced = Decimal('0.00')
    total_paid = Decimal('0.00')
    invoice_summaries = []
    
    for invoice in invoices:
        # Calculate paid amount from payments
        paid_amount = db.query(func.coalesce(func.sum(models.Payment.amount), 0)).filter(
            and_(
                models.Payment.invoice_id == invoice.id,
                models.Payment.status == models.PaymentStatus.COMPLETED
            )
        ).scalar() or Decimal('0.00')
        
        total_invoiced += invoice.amount
        total_paid += paid_amount
        pending_amount = invoice.amount - paid_amount
        
        # Update invoice status based on payments
        if paid_amount >= invoice.amount:
            invoice.status = models.InvoiceStatus.PAID
        elif paid_amount > 0:
            invoice.status = models.InvoiceStatus.PARTIAL
        else:
            invoice.status = models.InvoiceStatus.PENDING
        
        invoice_summaries.append(schemas.InvoiceSummary(
            invoice_id=invoice.id,
            invoice_number=invoice.invoice_number,
            amount=invoice.amount,
            paid_amount=paid_amount,
            pending_amount=pending_amount,
            status=invoice.status,
            due_date=invoice.due_date
        ))
    
    total_pending = total_invoiced - total_paid
    
    return schemas.AccountStatusResponse(
        total_invoiced=total_invoiced,
        total_paid=total_paid,
        total_pending=total_pending,
        invoices=invoice_summaries
    )


def get_student_account_status(db: Session, student_id: int) -> schemas.AccountStatusResponse:
    """
    Get account status for a student.
    
    Args:
        db: Database session
        student_id: Student ID
        
    Returns:
        AccountStatusResponse with totals and invoice summaries
    """
    logger.info(f"Calculating account status for student ID: {student_id}")
    
    # Verify student exists
    student = get_student(db, student_id)
    if not student:
        raise ValueError(f"Student with ID {student_id} does not exist")
    
    # Get all invoices for this student
    invoices = db.query(models.Invoice).filter(
        models.Invoice.student_id == student_id
    ).all()
    
    total_invoiced = Decimal('0.00')
    total_paid = Decimal('0.00')
    invoice_summaries = []
    
    for invoice in invoices:
        # Calculate paid amount from payments
        paid_amount = db.query(func.coalesce(func.sum(models.Payment.amount), 0)).filter(
            and_(
                models.Payment.invoice_id == invoice.id,
                models.Payment.status == models.PaymentStatus.COMPLETED
            )
        ).scalar() or Decimal('0.00')
        
        total_invoiced += invoice.amount
        total_paid += paid_amount
        pending_amount = invoice.amount - paid_amount
        
        # Update invoice status based on payments
        if paid_amount >= invoice.amount:
            invoice.status = models.InvoiceStatus.PAID
        elif paid_amount > 0:
            invoice.status = models.InvoiceStatus.PARTIAL
        else:
            invoice.status = models.InvoiceStatus.PENDING
        
        invoice_summaries.append(schemas.InvoiceSummary(
            invoice_id=invoice.id,
            invoice_number=invoice.invoice_number,
            amount=invoice.amount,
            paid_amount=paid_amount,
            pending_amount=pending_amount,
            status=invoice.status,
            due_date=invoice.due_date
        ))
    
    total_pending = total_invoiced - total_paid
    
    return schemas.AccountStatusResponse(
        total_invoiced=total_invoiced,
        total_paid=total_paid,
        total_pending=total_pending,
        invoices=invoice_summaries
    )
