from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship, Mapped, mapped_column
from typing import List, TYPE_CHECKING
from app.database import Base

if TYPE_CHECKING:
    from .memory import Memory


class Nametag(Base):
    """Nametag model for proper nouns, dates, and business terms."""
    
    __tablename__ = "nametags"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    word: Mapped[str] = mapped_column(String, unique=True, nullable=False, index=True)
    
    # Relationship to memories
    memories: Mapped[List["Memory"]] = relationship(
        "Memory",
        secondary="memory_nametag_association",
        back_populates="nametags"
    )
    
    def __repr__(self):
        return f"<Nametag(id={self.id}, word='{self.word}')>"
