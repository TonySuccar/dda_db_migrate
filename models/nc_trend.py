from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class NCTrend(Base):
    """Non-Conformance Trends"""
    __tablename__ = "nc_trends"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"), nullable=False)
    iso_id = Column(String(50), ForeignKey("iso_standards.id"), nullable=False)
    month = Column(String(20), nullable=False, index=True)
    opened_count = Column(Integer, default=0)
    closed_count = Column(Integer, default=0)
    avg_resolution_days = Column(Float)
    critical_count = Column(Integer, default=0)
    high_count = Column(Integer, default=0)
    medium_count = Column(Integer, default=0)
    low_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    entity = relationship("Entity", back_populates="nc_trends")
    iso_standard = relationship("ISOStandard", back_populates="nc_trends")
