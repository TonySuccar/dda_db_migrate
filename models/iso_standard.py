from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class ISOStandard(Base):
    __tablename__ = "iso_standards"

    id = Column(String(50), primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    full_name = Column(String(255), nullable=False)
    version = Column(String(50))
    color = Column(String(20))
    active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    entity_assignments = relationship("EntityISOAssignment", back_populates="iso_standard")
    clauses = relationship("ISOClause", back_populates="iso_standard")
    compliance_statuses = relationship("ComplianceStatus", back_populates="iso_standard")
    capas = relationship("CAPA", back_populates="iso_standard")
    findings = relationship("Finding", back_populates="iso_standard")
    risks = relationship("Risk", back_populates="iso_standard")
    kpi_snapshots = relationship("KPISnapshot", back_populates="iso_standard")
    audit_programs = relationship("AuditProgram", back_populates="iso_standard")
    nc_trends = relationship("NCTrend", back_populates="iso_standard")
