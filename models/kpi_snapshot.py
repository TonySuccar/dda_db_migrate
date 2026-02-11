from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class KPISnapshot(Base):
    __tablename__ = "kpi_snapshots"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"))
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    snapshot_date = Column(Date, nullable=False, index=True)
    readiness_percentage = Column(Float)
    open_findings = Column(Integer, default=0)
    closed_findings = Column(Integer, default=0)
    open_capas = Column(Integer, default=0)
    closed_capas = Column(Integer, default=0)
    avg_capa_closure_days = Column(Float)
    compliance_rate = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    iso_standard = relationship("ISOStandard", back_populates="kpi_snapshots")
