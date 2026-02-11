from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class ComplianceStatus(Base):
    __tablename__ = "compliance_status"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"), nullable=False)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    clause_id = Column(Integer, ForeignKey("iso_clauses.id"), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))
    status = Column(String(50), nullable=False)
    last_audit_date = Column(Date)
    next_audit_date = Column(Date)
    evidence_url = Column(Text)
    notes = Column(Text)
    auditor = Column(String(100))
    insight = Column(Text)
    recommendation = Column(Text)
    updated_by = Column(String(100))
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    owner = Column(String(100))
    rationale = Column(Text)
    verification_criteria = Column(Text)
    expected_evidence = Column(Text)
    data_source = Column(String(255))
    notes_ar = Column(Text)
    evidence_url_ar = Column(Text)

    # Relationships
    entity = relationship("Entity", back_populates="compliance_statuses")
    iso_standard = relationship("ISOStandard", back_populates="compliance_statuses")
    clause = relationship("ISOClause", back_populates="compliance_statuses")
    department = relationship("Department", back_populates="compliance_statuses")
