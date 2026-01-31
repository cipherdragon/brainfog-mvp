from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories import MemoryRepository
from app.models import Memory
from app.agents import MemoryRefineAgent
from app.schemas.refined_memory import RefinedMemory


class MemoryService:
    """Service for memory-related business logic."""
    
    def __init__(self, session: Session):
        self.repository = MemoryRepository(session)
        self.refine_agent = MemoryRefineAgent()
    
    def create_memory(self, memory_text: str) -> Memory:
        """
        Create a new memory by refining the input text using the AI agent.
        The agent extracts keywords and nametags automatically.
        """
        # Use the agent to refine the memory and extract keywords/nametags
        refined: RefinedMemory = self.refine_agent.invoke(memory_text)
        
        # Create the memory with extracted keywords and nametags
        return self.repository.create(
            memory_text=refined.memory,
            keywords=refined.keywords,
            nametags=refined.nametags
        )
    
    def get_memory(self, memory_id: int) -> Optional[Memory]:
        """Get a memory by ID."""
        return self.repository.get_by_id(memory_id)
    
    def list_memories(self, limit: int = 100, offset: int = 0) -> List[Memory]:
        """List all memories with pagination."""
        return self.repository.get_all(limit, offset)
    
    def update_memory(self, memory_id: int, memory_text: str) -> Optional[Memory]:
        """
        Update an existing memory by refining the new text using the AI agent.
        The agent extracts keywords and nametags automatically.
        """
        # Use the agent to refine the new memory text
        refined: RefinedMemory = self.refine_agent.invoke(memory_text)
        
        # Update the memory with refined text and extracted keywords/nametags
        return self.repository.update(
            memory_id=memory_id,
            memory_text=refined.memory,
            keywords=refined.keywords,
            nametags=refined.nametags
        )
    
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
