from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import Keyword


class KeywordRepository:
    """Repository for keyword database operations."""
    
    def __init__(self, session: Session):
        self.session = session
    
    def create(self, word: str) -> Keyword:
        """Create a new keyword."""
        keyword = Keyword(word=word.lower())
        self.session.add(keyword)
        self.session.commit()
        self.session.refresh(keyword)
        return keyword
    
    def get_by_id(self, keyword_id: int) -> Optional[Keyword]:
        """Get a keyword by ID."""
        return self.session.query(Keyword).filter(Keyword.id == keyword_id).first()
    
    def get_by_word(self, word: str) -> Optional[Keyword]:
        """Get a keyword by word."""
        return self.session.query(Keyword).filter(
            Keyword.word == word.lower()
        ).first()
    
    def get_all(self) -> List[Keyword]:
        """Get all keywords."""
        return self.session.query(Keyword).all()
    
    def get_or_create(self, word: str) -> Keyword:
        """Get or create a keyword."""
        keyword = self.get_by_word(word)
        if keyword:
            return keyword
        return self.create(word)
    
    def delete(self, keyword_id: int) -> bool:
        """Delete a keyword by ID."""
        keyword = self.get_by_id(keyword_id)
        if not keyword:
            return False
        
        self.session.delete(keyword)
        self.session.commit()
        return True
