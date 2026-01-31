from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional


class KeywordResponse(BaseModel):
    """Schema for keyword response."""
    id: int
    word: str
    
    class Config:
        from_attributes = True


class MemoryCreate(BaseModel):
    """Schema for creating a new memory."""
    memory: str = Field(..., min_length=1, description="The memory content")
    keywords: Optional[List[str]] = Field(
        default=None,
        description="List of keywords associated with the memory"
    )


class MemoryUpdate(BaseModel):
    """Schema for updating an existing memory."""
    memory: Optional[str] = Field(None, min_length=1, description="Updated memory content")
    keywords: Optional[List[str]] = Field(None, description="Updated keywords")


class MemoryResponse(BaseModel):
    """Schema for memory response."""
    id: int
    memory: str
    timestamp: datetime
    keywords: List[KeywordResponse] = []
    
    class Config:
        from_attributes = True
