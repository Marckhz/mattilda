"""
Database connection and session management.
"""
import logging
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import get_settings

logger = logging.getLogger(__name__)

settings = get_settings()

# Create database engine
engine = create_engine(
    settings.get_database_url,
    pool_pre_ping=True,
    echo=False
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db():
    """
    Dependency function to get database session.
    
    Yields:
        Session: Database session
    """
    logger.debug("Creating database session")
    
    # Datadog database tracing (commented - uncomment when Datadog is available)
    # from app import datadog
    # tracer = datadog.get_tracer()
    # with tracer.trace("db.session", resource="get_db", span_type="db"):
    #     db = SessionLocal()
    #     try:
    #         yield db
    #     finally:
    #         db.close()
    
    # Current implementation (without Datadog)
    db = SessionLocal()
    try:
        yield db
    finally:
        logger.debug("Closing database session")
        db.close()


def init_db():
    """
    Initialize database by creating all tables.
    """
    logger.info("Initializing database tables")
    Base.metadata.create_all(bind=engine)
