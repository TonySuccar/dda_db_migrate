from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class EntityISOAssignment(Base):
    __tablename__ = "entity_iso_assignments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"), nullable=False)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    assigned_date = Column(Date)
    target_certification_date = Column(Date)
    status = Column(String(50), default="In Progress")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    entity = relationship("Entity", back_populates="iso_assignments")
    iso_standard = relationship("ISOStandard", back_populates="entity_assignments")
