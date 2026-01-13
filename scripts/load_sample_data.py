"""
Script to load sample data into the database.
"""
import logging
import sys
from pathlib import Path
from datetime import datetime, timedelta
from decimal import Decimal

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import SessionLocal, init_db
from app import models, crud, schemas

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_sample_data():
    """
    Load sample data into the database.
    """
    logger.info("Starting to load sample data...")
    
    # Initialize database
    init_db()
    
    db = SessionLocal()
    
    try:
        # Create schools
        logger.info("Creating schools...")
        school1 = crud.create_school(db, schemas.SchoolCreate(
            name="Colegio San Patricio",
            address="Av. Principal 123",
            phone="+54 11 1234-5678",
            email="info@sanpatricio.edu.ar"
        ))
        school2 = crud.create_school(db, schemas.SchoolCreate(
            name="Instituto Tecnológico",
            address="Calle Tecnología 456",
            phone="+54 11 9876-5432",
            email="contacto@institutotec.edu.ar"
        ))
        logger.info(f"Created schools: {school1.name}, {school2.name}")
        
        # Create students
        logger.info("Creating students...")
        student1 = crud.create_student(db, schemas.StudentCreate(
            first_name="Juan",
            last_name="Pérez",
            email="juan.perez@example.com",
            phone="+54 11 1111-1111",
            school_id=school1.id
        ))
        student2 = crud.create_student(db, schemas.StudentCreate(
            first_name="María",
            last_name="González",
            email="maria.gonzalez@example.com",
            phone="+54 11 2222-2222",
            school_id=school1.id
        ))
        student3 = crud.create_student(db, schemas.StudentCreate(
            first_name="Carlos",
            last_name="Rodríguez",
            email="carlos.rodriguez@example.com",
            phone="+54 11 3333-3333",
            school_id=school2.id
        ))
        logger.info(f"Created students: {student1.first_name}, {student2.first_name}, {student3.first_name}")
        
        # Create invoices
        logger.info("Creating invoices...")
        invoice1 = crud.create_invoice(db, schemas.InvoiceCreate(
            invoice_number="INV-2024-001",
            student_id=student1.id,
            amount=Decimal("50000.00"),
            due_date=datetime.now() + timedelta(days=30),
            description="Matrícula y cuota mensual - Enero 2024",
            status=models.InvoiceStatus.PENDING
        ))
        invoice2 = crud.create_invoice(db, schemas.InvoiceCreate(
            invoice_number="INV-2024-002",
            student_id=student1.id,
            amount=Decimal("50000.00"),
            due_date=datetime.now() + timedelta(days=60),
            description="Cuota mensual - Febrero 2024",
            status=models.InvoiceStatus.PENDING
        ))
        invoice3 = crud.create_invoice(db, schemas.InvoiceCreate(
            invoice_number="INV-2024-003",
            student_id=student2.id,
            amount=Decimal("45000.00"),
            due_date=datetime.now() - timedelta(days=5),
            description="Matrícula y cuota mensual - Enero 2024",
            status=models.InvoiceStatus.PENDING
        ))
        invoice4 = crud.create_invoice(db, schemas.InvoiceCreate(
            invoice_number="INV-2024-004",
            student_id=student3.id,
            amount=Decimal("60000.00"),
            due_date=datetime.now() + timedelta(days=15),
            description="Matrícula y cuota mensual - Enero 2024",
            status=models.InvoiceStatus.PENDING
        ))
        logger.info(f"Created invoices: {invoice1.invoice_number}, {invoice2.invoice_number}, {invoice3.invoice_number}, {invoice4.invoice_number}")
        
        # Create payments
        logger.info("Creating payments...")
        payment1 = models.Payment(
            invoice_id=invoice1.id,
            amount=Decimal("25000.00"),
            payment_date=datetime.now() - timedelta(days=10),
            payment_method="Transferencia bancaria",
            reference="TRF-001",
            status=models.PaymentStatus.COMPLETED
        )
        db.add(payment1)
        
        payment2 = models.Payment(
            invoice_id=invoice3.id,
            amount=Decimal("45000.00"),
            payment_date=datetime.now() - timedelta(days=2),
            payment_method="Tarjeta de crédito",
            reference="TARJ-001",
            status=models.PaymentStatus.COMPLETED
        )
        db.add(payment2)
        
        db.commit()
        logger.info("Created payments")
        
        logger.info("Sample data loaded successfully!")
        logger.info(f"\nSummary:")
        logger.info(f"- Schools: 2")
        logger.info(f"- Students: 3")
        logger.info(f"- Invoices: 4")
        logger.info(f"- Payments: 2")
        
    except Exception as e:
        logger.error(f"Error loading sample data: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    load_sample_data()
