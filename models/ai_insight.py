from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from .base import Base

class AIInsight(Base):
    __tablename__ = "ai_insights"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"))
    iso_id = Column(String(50), ForeignKey("iso_standards.id"))
    insight_type = Column(String(100))
    severity = Column(String(50))
    title = Column(String(255), nullable=False)
    description = Column(Text)
    confidence_score = Column(Float)
    generated_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True))
    acknowledged = Column(Boolean, default=False)
