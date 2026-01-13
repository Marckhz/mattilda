"""
Main FastAPI application.
"""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.routers import schools, students, invoices, account_status, auth
from app.logging_config import setup_logging
from app import datadog

# Configure logging with file rotation
setup_logging(log_level="INFO")
logger = logging.getLogger(__name__)

# Initialize Datadog (currently using mocks)
# Uncomment the actual Datadog initialization in app/datadog.py when service is available
datadog.init_datadog()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.
    
    Args:
        app: FastAPI application instance
    """
    # Startup
    logger.info("Starting application...")
    init_db()
    logger.info("Database initialized")
    yield
    # Shutdown
    logger.info("Shutting down application...")


# Create FastAPI app
app = FastAPI(
    title="Mattilda Backend API",
    description="API for managing schools, students, and invoices",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Datadog APM Middleware (commented - uncomment when Datadog service is available)
# Option 1: Use ddtrace's built-in FastAPI middleware
# from ddtrace.contrib.fastapi import TraceMiddleware
# app.add_middleware(TraceMiddleware)

# Option 2: Use custom middleware with additional metrics
# from app.middleware.datadog_middleware import DatadogMiddleware
# app.add_middleware(DatadogMiddleware)

# Include routers
app.include_router(auth.router)
app.include_router(schools.router)
app.include_router(students.router)
app.include_router(invoices.router)
app.include_router(account_status.router)


@app.get("/")
def root():
    """
    Root endpoint.
    
    Returns:
        Welcome message
    """
    return {
        "message": "Welcome to Mattilda Backend API",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint.
    
    Returns:
        Health status
    """
    logger.debug("Health check requested")
    return {"status": "healthy"}
