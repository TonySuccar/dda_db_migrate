from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base


class AuditProgram(Base):
    __tablename__ = "audit_programs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"), nullable=False)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    audit_type = Column(String(100))
    scheduled_date = Column(Date)
    completed_date = Column(Date)
    auditor = Column(String(100))
    status = Column(String(50))
    result = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    entity = relationship("Entity", back_populates="audit_programs")
    iso_standard = relationship("ISOStandard", back_populates="audit_programs")
    findings = relationship("Finding", back_populates="audit")
