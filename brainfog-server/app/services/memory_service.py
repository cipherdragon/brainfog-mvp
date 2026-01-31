from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories import MemoryRepository
from app.models import Memory


class MemoryService:
    """Service for memory-related business logic."""
    
    def __init__(self, session: Session):
        self.repository = MemoryRepository(session)
    
    def create_memory(self, memory_text: str, keywords: Optional[List[str]] = None) -> Memory:
        """Create a new memory."""
        return self.repository.create(memory_text, keywords)
    
    def get_memory(self, memory_id: int) -> Optional[Memory]:
        """Get a memory by ID."""
        return self.repository.get_by_id(memory_id)
    
    def list_memories(self, limit: int = 100, offset: int = 0) -> List[Memory]:
        """List all memories with pagination."""
        return self.repository.get_all(limit, offset)
    
    def update_memory(self, memory_id: int, memory_text: Optional[str] = None,
                      keywords: Optional[List[str]] = None) -> Optional[Memory]:
        """Update an existing memory."""
        return self.repository.update(memory_id, memory_text, keywords)
    
    def delete_memory(self, memory_id: int) -> bool:
        """Delete a memory."""
        return self.repository.delete(memory_id)
    
    def search_memories(self, search_term: str, limit: int = 10) -> List[Memory]:
        """Search memories by text content."""
        return self.repository.search(search_term, limit)
    
    def search_by_keywords(self, keywords: List[str], limit: int = 10) -> List[Memory]:
        """Search memories by keywords."""
        return self.repository.get_by_keywords(keywords, limit)
    
    def get_memory_count(self) -> int:
        """Get total count of memories."""
        return self.repository.get_count()
