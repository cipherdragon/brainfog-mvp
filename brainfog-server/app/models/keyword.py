from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship, Mapped, mapped_column
from typing import List, TYPE_CHECKING
from app.database import Base

if TYPE_CHECKING:
    from .memory import Memory


class Keyword(Base):
    """Keyword model for tagging and searching memories."""
    
    __tablename__ = "keywords"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    word: Mapped[str] = mapped_column(String, unique=True, nullable=False, index=True)
    
    # Relationship to memories
    memories: Mapped[List["Memory"]] = relationship(
        "Memory",
        secondary="memory_keyword_association",
        back_populates="keywords"
    )
    
    def __repr__(self):
        return f"<Keyword(id={self.id}, word='{self.word}')>"
