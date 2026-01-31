from pydantic import BaseModel, Field
from typing import Optional, List


class QueryRequest(BaseModel):
    """Schema for query request to the AI assistant."""
    query: str = Field(..., min_length=1, description="The query to send to the assistant")
    context: Optional[str] = Field(None, description="Additional context for the query")


class QueryResponse(BaseModel):
    """Schema for query response from the AI assistant."""
    query: str
    response: str
    relevant_memories: Optional[List[dict]] = Field(
        default=None,
        description="List of relevant memories used to generate the response"
    )
    category: Optional[str] = Field(
        default=None,
        description="Category of the request (recall, memorize, etc.)"
    )
