from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class Risk(Base):
    __tablename__ = "risks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"))
    iso_id = Column(String(50), ForeignKey("iso_standards.id"))
    title = Column(String(255), nullable=False)
    description = Column(Text)
    category = Column(String(100))
    likelihood = Column(String(50))
    impact = Column(String(50))
    owner = Column(String(100))
    mitigation = Column(Text)
    status = Column(String(50), default="Open")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    iso_standard = relationship("ISOStandard", back_populates="risks")
