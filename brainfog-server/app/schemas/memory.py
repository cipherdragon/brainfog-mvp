from pydantic import BaseModel, Field
from datetime import datetime
from typing import List


class KeywordResponse(BaseModel):
    """Schema for keyword response."""
    id: int
    word: str
    
    class Config:
        from_attributes = True


class NametagResponse(BaseModel):
    """Schema for nametag response."""
    id: int
    word: str
    
    class Config:
        from_attributes = True


class MemoryCreate(BaseModel):
    """Schema for creating a new memory. Only requires the memory text."""
    memory: str = Field(..., min_length=1, description="The raw memory text to be stored")


class MemoryUpdate(BaseModel):
    """Schema for updating an existing memory. Only requires the memory text."""
    memory: str = Field(..., min_length=1, description="Updated memory content")


class MemoryResponse(BaseModel):
    """Schema for memory response."""
    id: int
    memory: str
    timestamp: datetime
    keywords: List[KeywordResponse] = []
    nametags: List[NametagResponse] = []
    
    class Config:
        from_attributes = True
