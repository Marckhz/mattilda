"""
Datadog integration module with mocks for metrics and tracing.

This module provides mock implementations of Datadog services.
Uncomment the actual Datadog code when the service is available.
"""
import logging
from typing import Optional, Dict, Any
from functools import wraps
from contextlib import contextmanager

logger = logging.getLogger(__name__)

# ============================================================================
# MOCK IMPLEMENTATIONS (Currently Active)
# ============================================================================

class MockStatsD:
    """Mock StatsD client for metrics."""
    
    def increment(self, metric: str, value: float = 1, tags: Optional[list] = None):
        """
        Mock increment metric.
        
        Args:
            metric: Metric name
            value: Value to increment by
            tags: Optional tags
        """
        logger.debug(f"[MOCK] StatsD increment: {metric} = {value}, tags={tags}")
    
    def decrement(self, metric: str, value: float = 1, tags: Optional[list] = None):
        """
        Mock decrement metric.
        
        Args:
            metric: Metric name
            value: Value to decrement by
            tags: Optional tags
        """
        logger.debug(f"[MOCK] StatsD decrement: {metric} = {value}, tags={tags}")
    
    def gauge(self, metric: str, value: float, tags: Optional[list] = None):
        """
        Mock gauge metric.
        
        Args:
            metric: Metric name
            value: Gauge value
            tags: Optional tags
        """
        logger.debug(f"[MOCK] StatsD gauge: {metric} = {value}, tags={tags}")
    
    def histogram(self, metric: str, value: float, tags: Optional[list] = None):
        """
        Mock histogram metric.
        
        Args:
            metric: Metric name
            value: Histogram value
            tags: Optional tags
        """
        logger.debug(f"[MOCK] StatsD histogram: {metric} = {value}, tags={tags}")
    
    def timing(self, metric: str, value: float, tags: Optional[list] = None):
        """
        Mock timing metric.
        
        Args:
            metric: Metric name
            value: Timing value in milliseconds
            tags: Optional tags
        """
        logger.debug(f"[MOCK] StatsD timing: {metric} = {value}ms, tags={tags}")


class MockTracer:
    """Mock Datadog Tracer for distributed tracing."""
    
    @contextmanager
    def trace(self, service: str, resource: str, span_type: str = "web"):
        """
        Mock trace context manager.
        
        Args:
            service: Service name
            resource: Resource name
            span_type: Span type (web, db, cache, etc.)
        """
        logger.debug(f"[MOCK] Starting trace: service={service}, resource={resource}, type={span_type}")
        try:
            yield MockSpan()
        finally:
            logger.debug(f"[MOCK] Ending trace: service={service}, resource={resource}")
    
    def set_tags(self, tags: Dict[str, Any]):
        """
        Mock set tags on current span.
        
        Args:
            tags: Dictionary of tags
        """
        logger.debug(f"[MOCK] Setting trace tags: {tags}")


class MockSpan:
    """Mock span for tracing."""
    
    def set_tag(self, key: str, value: Any):
        """
        Mock set tag on span.
        
        Args:
            key: Tag key
            value: Tag value
        """
        logger.debug(f"[MOCK] Span set tag: {key} = {value}")
    
    def set_meta(self, key: str, value: str):
        """
        Mock set metadata on span.
        
        Args:
            key: Metadata key
            value: Metadata value
        """
        logger.debug(f"[MOCK] Span set meta: {key} = {value}")


# ============================================================================
# ACTUAL DATADOG IMPLEMENTATION (Commented - Uncomment when service is available)
# ============================================================================

# from datadog import initialize, statsd
# from ddtrace import tracer, patch
# from ddtrace.contrib.fastapi import TraceMiddleware
# import os

# def init_datadog():
#     """
#     Initialize Datadog services.
#     
#     This should be called at application startup.
#     """
#     logger.info("Initializing Datadog services...")
#     
#     # Initialize Datadog StatsD
#     options = {
#         'statsd_host': os.getenv('DD_AGENT_HOST', 'localhost'),
#         'statsd_port': int(os.getenv('DD_DOGSTATSD_PORT', 8125)),
#     }
#     initialize(**options)
#     
#     # Configure Datadog APM
#     tracer.configure(
#         hostname=os.getenv('DD_AGENT_HOST', 'localhost'),
#         port=int(os.getenv('DD_TRACE_AGENT_PORT', 8126)),
#         service=os.getenv('DD_SERVICE', 'matilda-backend'),
#         env=os.getenv('DD_ENV', 'development'),
#         version=os.getenv('DD_VERSION', '1.0.0'),
#     )
#     
#     # Patch common libraries for automatic instrumentation
#     patch(fastapi=True)
#     patch(sqlalchemy=True)
#     patch(psycopg2=True)
#     
#     logger.info("Datadog services initialized successfully")


# def get_statsd():
#     """
#     Get Datadog StatsD client.
#     
#     Returns:
#         StatsD client instance
#     """
#     return statsd


# def get_tracer():
#     """
#     Get Datadog Tracer instance.
#     
#     Returns:
#         Tracer instance
#     """
#     return tracer


# ============================================================================
# CURRENT IMPLEMENTATION (Using Mocks)
# ============================================================================

# Initialize mock instances
_statsd = MockStatsD()
_tracer = MockTracer()


def get_statsd():
    """
    Get StatsD client (mock or real).
    
    Returns:
        StatsD client instance
    """
    return _statsd


def get_tracer():
    """
    Get Tracer instance (mock or real).
    
    Returns:
        Tracer instance
    """
    return _tracer


def init_datadog():
    """
    Initialize Datadog services (currently using mocks).
    
    This should be called at application startup.
    """
    logger.info("Initializing Datadog services (using mocks)...")
    logger.info("To use real Datadog, uncomment the actual implementation above")
    # When using real Datadog, uncomment the following:
    # init_datadog()  # Actual implementation


# ============================================================================
# HELPER FUNCTIONS FOR METRICS
# ============================================================================

def track_request_metric(method: str, path: str, status_code: int, duration: float):
    """
    Track HTTP request metrics.
    
    Args:
        method: HTTP method
        path: Request path
        status_code: Response status code
        duration: Request duration in seconds
    """
    statsd = get_statsd()
    tags = [
        f"method:{method}",
        f"path:{path}",
        f"status_code:{status_code}"
    ]
    statsd.increment("http.requests", tags=tags)
    statsd.histogram("http.request.duration", duration * 1000, tags=tags)  # Convert to ms


def track_database_query(operation: str, table: str, duration: float, success: bool = True):
    """
    Track database query metrics.
    
    Args:
        operation: Operation type (select, insert, update, delete)
        table: Table name
        duration: Query duration in seconds
        success: Whether the query was successful
    """
    statsd = get_statsd()
    tags = [
        f"operation:{operation}",
        f"table:{table}",
        f"success:{success}"
    ]
    statsd.increment("db.queries", tags=tags)
    statsd.histogram("db.query.duration", duration * 1000, tags=tags)  # Convert to ms


def track_business_metric(metric_name: str, value: float = 1, tags: Optional[list] = None):
    """
    Track custom business metrics.
    
    Args:
        metric_name: Metric name
        value: Metric value
        tags: Optional tags
    """
    statsd = get_statsd()
    statsd.increment(metric_name, value, tags=tags or [])


# ============================================================================
# DECORATOR FOR TRACING
# ============================================================================

def trace_function(service: str, resource: Optional[str] = None):
    """
    Decorator to trace a function.
    
    Args:
        service: Service name
        resource: Resource name (defaults to function name)
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            tracer = get_tracer()
            resource_name = resource or func.__name__
            with tracer.trace(service, resource_name):
                return func(*args, **kwargs)
        return wrapper
    return decorator
