from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class CAPA(Base):
    """Corrective and Preventive Actions"""
    __tablename__ = "capas"

    id = Column(String(50), primary_key=True, index=True)
    entity_id = Column(String(50), ForeignKey("entities.id"), nullable=False)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    clause_id = Column(Integer, ForeignKey("iso_clauses.id"))
    title = Column(String(255), nullable=False)
    description = Column(Text)
    severity = Column(String(50))
    owner = Column(String(100))
    department_id = Column(Integer, ForeignKey("departments.id"))
    root_cause = Column(Text)
    corrective_action = Column(Text)
    preventive_action = Column(Text)
    created_date = Column(Date, nullable=False)
    due_date = Column(Date, nullable=False)
    closed_date = Column(Date)
    closed_by = Column(String(100))
    status = Column(String(50), default="Open")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    entity = relationship("Entity", back_populates="capas")
    iso_standard = relationship("ISOStandard", back_populates="capas")
    clause = relationship("ISOClause", back_populates="capas")
    department = relationship("Department", back_populates="capas")
