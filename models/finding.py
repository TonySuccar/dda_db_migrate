from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class Finding(Base):
    __tablename__ = "findings"

    id = Column(String(50), primary_key=True, index=True)
    entity_id = Column(String(50), ForeignKey("entities.id"), nullable=False)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    clause_id = Column(Integer, ForeignKey("iso_clauses.id"))
    department_id = Column(Integer, ForeignKey("departments.id"))
    audit_id = Column(Integer, ForeignKey("audit_programs.id"))
    title = Column(String(255), nullable=False)
    description = Column(Text)
    severity = Column(String(50))
    owner = Column(String(100))
    auditor = Column(String(100))
    raised_date = Column(Date)
    due_date = Column(Date)
    closed_date = Column(Date)
    closed_by = Column(String(100))
    status = Column(String(50))
    evidence = Column(Text)
    recommendation = Column(Text)
    resolution = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    entity = relationship("Entity", back_populates="findings")
    iso_standard = relationship("ISOStandard", back_populates="findings")
    clause = relationship("ISOClause", back_populates="findings")
    department = relationship("Department", back_populates="findings")
    audit = relationship("AuditProgram", back_populates="findings")
