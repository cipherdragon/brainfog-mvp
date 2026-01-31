from sqlalchemy import Column, Integer, String, DateTime, Table, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .keyword import Keyword

# Import Base from database module
from app.database import Base

# Association table for many-to-many relationship between Memory and Keyword
memory_keyword_association = Table(
    'memory_keyword_association',
    Base.metadata,
    Column('memory_id', Integer, ForeignKey('memories.id', ondelete='CASCADE'), primary_key=True),
    Column('keyword_id', Integer, ForeignKey('keywords.id', ondelete='CASCADE'), primary_key=True)
)


class Memory(Base):
    """Memory model for storing user memories."""
    
    __tablename__ = "memories"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    memory: Mapped[str] = mapped_column(String, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship to keywords
    keywords: Mapped[List["Keyword"]] = relationship(
        "Keyword",
        secondary=memory_keyword_association,
        back_populates="memories",
        cascade="all, delete"
    )
    
    def __repr__(self):
        return f"<Memory(id={self.id}, memory='{self.memory[:50]}...', timestamp={self.timestamp})>"
