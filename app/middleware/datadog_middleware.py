"""
Datadog middleware for request tracking and metrics.

This middleware tracks HTTP requests and sends metrics to Datadog.
Currently using mocks - uncomment actual Datadog code when service is available.
"""
import logging
import time
from typing import Callable
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from app import datadog

logger = logging.getLogger(__name__)


class DatadogMiddleware(BaseHTTPMiddleware):
    """
    Middleware to track HTTP requests with Datadog.
    
    Currently using mocks - uncomment actual implementation when Datadog is available.
    """
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process request and track metrics.
        
        Args:
            request: FastAPI request
            call_next: Next middleware handler
            
        Returns:
            Response
        """
        start_time = time.time()
        
        # Track request start
        method = request.method
        path = request.url.path
        
        # Use Datadog tracer (mock or real)
        tracer = datadog.get_tracer()
        with tracer.trace("http.request", resource=f"{method} {path}", span_type="web"):
            # Set tags on span
            # tracer.set_tags({
            #     "http.method": method,
            #     "http.url": str(request.url),
            #     "http.path": path,
            # })
            
            try:
                response = await call_next(request)
                status_code = response.status_code
                duration = time.time() - start_time
                
                # Track metrics
                datadog.track_request_metric(method, path, status_code, duration)
                
                return response
            except Exception as e:
                status_code = 500
                duration = time.time() - start_time
                
                # Track error metrics
                datadog.track_request_metric(method, path, status_code, duration)
                
                # Log error
                logger.error(f"Request failed: {method} {path} - {str(e)}")
                raise


# ============================================================================
# ACTUAL DATADOG MIDDLEWARE IMPLEMENTATION (Commented)
# ============================================================================

# from ddtrace.contrib.fastapi import TraceMiddleware
# from ddtrace import tracer
# 
# class DatadogMiddleware(TraceMiddleware):
#     """
#     Actual Datadog APM middleware.
#     
#     This automatically instruments FastAPI and tracks:
#     - Request/response times
#     - Status codes
#     - Errors and exceptions
#     - Distributed tracing
#     """
#     pass
# 
# # Usage in main.py:
# # from app.middleware.datadog_middleware import DatadogMiddleware
# # app.add_middleware(DatadogMiddleware)
