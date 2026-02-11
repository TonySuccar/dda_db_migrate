from sqlalchemy import Column, String, Text, Date, DateTime, Integer, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(String(50), primary_key=True, index=True)
    entity_id = Column(String(50), ForeignKey("entities.id"), nullable=False)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"))
    title = Column(String(255), nullable=False)
    description = Column(Text)
    assigned_to = Column(String(100))
    department_id = Column(Integer, ForeignKey("departments.id"))
    priority = Column(String(50))
    due_date = Column(Date)
    completed_date = Column(Date)
    completed_by = Column(String(100))
    status = Column(String(50))
    related_capa_id = Column(String(50), ForeignKey("capas.id"))
    related_finding_id = Column(String(50), ForeignKey("findings.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    entity = relationship("Entity", back_populates="tasks")
    department = relationship("Department", back_populates="tasks")
