from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from datetime import datetime
from typing import List, Optional
from app.models import Memory, Keyword
from app.models.nametag import Nametag


class MemoryRepository:
    """Repository for memory database operations."""
    
    def __init__(self, session: Session):
        self.session = session
    
    def create(self, memory_text: str, keywords: Optional[List[str]] = None, 
               nametags: Optional[List[str]] = None) -> Memory:
        """Create a new memory with associated keywords and nametags."""
        memory = Memory(
            memory=memory_text,
            timestamp=datetime.utcnow()
        )
        
        if keywords:
            keyword_objects = []
            for keyword_text in keywords:
                keyword = self.session.query(Keyword).filter(
                    Keyword.word == keyword_text.lower()
                ).first()
                
                if not keyword:
                    keyword = Keyword(word=keyword_text.lower())
                    self.session.add(keyword)
                
                keyword_objects.append(keyword)
            
            memory.keywords = keyword_objects
        
        if nametags:
            nametag_objects = []
            for nametag_text in nametags:
                nametag = self.session.query(Nametag).filter(
                    Nametag.word == nametag_text
                ).first()
                
                if not nametag:
                    nametag = Nametag(word=nametag_text)
                    self.session.add(nametag)
                
                nametag_objects.append(nametag)
            
            memory.nametags = nametag_objects
        
        self.session.add(memory)
        self.session.commit()
        self.session.refresh(memory)
        return memory
    
    def get_by_id(self, memory_id: int) -> Optional[Memory]:
        """Get a memory by ID."""
        return self.session.query(Memory).filter(Memory.id == memory_id).first()
    
    def get_all(self, limit: int = 100, offset: int = 0) -> List[Memory]:
        """Get all memories with pagination."""
        return self.session.query(Memory).order_by(
            Memory.timestamp.desc()
        ).limit(limit).offset(offset).all()
    
    def get_by_keywords(self, keywords: List[str], limit: int = 10) -> List[Memory]:
        """Get memories by keywords."""
        keyword_objects = self.session.query(Keyword).filter(
            Keyword.word.in_([k.lower() for k in keywords])
        ).all()
        
        if not keyword_objects:
            return []
        
        memories = self.session.query(Memory).filter(
            Memory.keywords.any(Keyword.id.in_([k.id for k in keyword_objects]))
        ).order_by(Memory.timestamp.desc()).limit(limit).all()
        
        return memories
    
    def update(self, memory_id: int, memory_text: Optional[str] = None, 
               keywords: Optional[List[str]] = None, nametags: Optional[List[str]] = None) -> Optional[Memory]:
        """Update an existing memory."""
        memory = self.get_by_id(memory_id)
        if not memory:
            return None
        
        if memory_text:
            memory.memory = memory_text
        
        if keywords is not None:
            keyword_objects = []
            for keyword_text in keywords:
                keyword = self.session.query(Keyword).filter(
                    Keyword.word == keyword_text.lower()
                ).first()
                
                if not keyword:
                    keyword = Keyword(word=keyword_text.lower())
                    self.session.add(keyword)
                
                keyword_objects.append(keyword)
            
            memory.keywords = keyword_objects
        
        if nametags is not None:
            nametag_objects = []
            for nametag_text in nametags:
                nametag = self.session.query(Nametag).filter(
                    Nametag.word == nametag_text
                ).first()
                
                if not nametag:
                    nametag = Nametag(word=nametag_text)
                    self.session.add(nametag)
                
                nametag_objects.append(nametag)
            
            memory.nametags = nametag_objects
        
        self.session.commit()
        self.session.refresh(memory)
        return memory
    
    def delete(self, memory_id: int) -> bool:
        """Delete a memory by ID."""
        memory = self.get_by_id(memory_id)
        if not memory:
            return False
        
        self.session.delete(memory)
        self.session.commit()
        return True
    
    def search(self, search_term: str, limit: int = 10) -> List[Memory]:
        """Search memories by text content."""
        return self.session.query(Memory).filter(
            Memory.memory.ilike(f"%{search_term}%")
        ).order_by(Memory.timestamp.desc()).limit(limit).all()
    
    def get_count(self) -> int:
        """Get total count of memories."""
        return self.session.query(Memory).count()
