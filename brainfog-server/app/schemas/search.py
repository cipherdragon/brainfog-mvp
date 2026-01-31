from pydantic import BaseModel, Field
from typing import List, Optional
from .memory import MemoryResponse


class SearchRequest(BaseModel):
    """Schema for search request."""
    query: str = Field(..., min_length=1, description="Search query")
    limit: Optional[int] = Field(default=10, ge=1, le=100, description="Maximum results to return")


class SearchResponse(BaseModel):
    """Schema for search response."""
    query: str
    results: List[MemoryResponse]
    count: int
