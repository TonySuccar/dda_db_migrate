from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class Entity(Base):
    __tablename__ = "entities"

    id = Column(String(50), primary_key=True, index=True)
    code = Column(String(50), nullable=False, unique=True)
    name = Column(String(255), nullable=False)
    active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    iso_assignments = relationship("EntityISOAssignment", back_populates="entity")
    departments = relationship("Department", back_populates="entity")
    compliance_statuses = relationship("ComplianceStatus", back_populates="entity")
    capas = relationship("CAPA", back_populates="entity")
    findings = relationship("Finding", back_populates="entity")
    tasks = relationship("Task", back_populates="entity")
    audit_programs = relationship("AuditProgram", back_populates="entity")
    nc_trends = relationship("NCTrend", back_populates="entity")
