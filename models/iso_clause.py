from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base
class ISOClause(Base):
    __tablename__ = "iso_clauses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    clause_number = Column(String(20), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    requirement = Column(Text)
    category = Column(String(100))
    parent_clause = Column(String(20))
    department = Column(String(255))
    owner = Column(String(100))
    expected_evidence = Column(Text)
    rationale = Column(Text)
    verification_criteria = Column(Text)
    dda_systems = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    iso_standard = relationship("ISOStandard", back_populates="clauses")
    compliance_statuses = relationship("ComplianceStatus", back_populates="clause")
    capas = relationship("CAPA", back_populates="clause")
    findings = relationship("Finding", back_populates="clause")
    evidence_files = relationship("EvidenceFile", back_populates="clause")
