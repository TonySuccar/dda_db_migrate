from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class EvidenceFile(Base):
    __tablename__ = "evidence_files"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    entity_id = Column(String(50), ForeignKey("entities.id"))
    iso_id = Column(String(50), ForeignKey("iso_standards.id"))
    clause_id = Column(Integer, ForeignKey("iso_clauses.id"))
    file_name = Column(String(255), nullable=False)
    file_path = Column(Text, nullable=False)
    file_type = Column(String(50))
    uploaded_by = Column(String(100))
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    related_to_type = Column(String(50))
    related_to_id = Column(String(50))

    # Relationships
    clause = relationship("ISOClause", back_populates="evidence_files")
