from sqlalchemy.orm import Session
from app.models.nametag import Nametag
from typing import List


class NametagRepository:
    """Repository for nametag operations."""
    
    def __init__(self, session: Session):
        self.session = session
    
    def get_or_create_nametags(self, nametag_words: List[str]) -> List[Nametag]:
        """Get existing nametags or create new ones."""
        nametags = []
        for word in nametag_words:
            nametag = self.session.query(Nametag).filter(Nametag.word == word).first()
            if not nametag:
                nametag = Nametag(word=word)
                self.session.add(nametag)
            nametags.append(nametag)
        return nametags
    
    def get_all_nametags(self) -> List[Nametag]:
        """Get all nametags."""
        return self.session.query(Nametag).all()
    
    def get_nametag_by_id(self, nametag_id: int) -> Nametag:
        """Get a nametag by ID."""
        return self.session.query(Nametag).filter(Nametag.id == nametag_id).first()
    
    def delete_nametag(self, nametag_id: int) -> bool:
        """Delete a nametag by ID."""
        nametag = self.session.query(Nametag).filter(Nametag.id == nametag_id).first()
        if nametag:
            self.session.delete(nametag)
            return True
        return False
