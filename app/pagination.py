"""
Pagination utilities for consistent pagination across the API.
"""
import logging
from typing import TypeVar, Generic, List, Optional
from math import ceil
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)

T = TypeVar('T')


class PaginationParams(BaseModel):
    """Pagination parameters."""
    page: int = Field(1, ge=1, description="Page number (1-indexed)")
    page_size: int = Field(20, ge=1, le=100, description="Number of items per page")
    
    @property
    def skip(self) -> int:
        """Calculate skip value from page and page_size."""
        return (self.page - 1) * self.page_size
    
    @property
    def limit(self) -> int:
        """Get limit value (same as page_size)."""
        return self.page_size


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response."""
    items: List[T] = Field(..., description="List of items in the current page")
    total: int = Field(..., ge=0, description="Total number of items")
    page: int = Field(..., ge=1, description="Current page number")
    page_size: int = Field(..., ge=1, description="Number of items per page")
    total_pages: int = Field(..., ge=0, description="Total number of pages")
    has_next: bool = Field(..., description="Whether there is a next page")
    has_previous: bool = Field(..., description="Whether there is a previous page")
    
    model_config = {"arbitrary_types_allowed": True}


def create_paginated_response(
    items: List[T],
    total: int,
    page: int,
    page_size: int
) -> PaginatedResponse[T]:
    """
    Create a paginated response.
    
    Args:
        items: List of items for the current page
        total: Total number of items
        page: Current page number
        page_size: Number of items per page
        
    Returns:
        PaginatedResponse with items and metadata
    """
    logger.debug(f"Creating paginated response: total={total}, page={page}, page_size={page_size}")
    
    total_pages = ceil(total / page_size) if total > 0 else 0
    has_next = page < total_pages
    has_previous = page > 1
    
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
        has_next=has_next,
        has_previous=has_previous
    )


def get_pagination_params(
    page: Optional[int] = None,
    page_size: Optional[int] = None,
    skip: Optional[int] = None,
    limit: Optional[int] = None
) -> PaginationParams:
    """
    Get pagination parameters from query params.
    Supports both page-based and skip/limit approaches.
    
    Args:
        page: Page number (1-indexed)
        page_size: Number of items per page
        skip: Number of items to skip (alternative to page)
        limit: Number of items to return (alternative to page_size)
        
    Returns:
        PaginationParams object
    """
    # If page and page_size are provided, use them
    if page is not None and page_size is not None:
        return PaginationParams(page=page, page_size=page_size)
    
    # If skip and limit are provided, convert to page-based
    if skip is not None and limit is not None:
        page = (skip // limit) + 1 if limit > 0 else 1
        return PaginationParams(page=page, page_size=limit)
    
    # Default values
    return PaginationParams(page=1, page_size=20)
