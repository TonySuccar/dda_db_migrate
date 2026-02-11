from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from .base import Base
class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(100))
    entity_id = Column(String(50), ForeignKey("entities.id"))
    message = Column(Text, nullable=False)
    response = Column(Text)
    context_iso = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
