from sqlalchemy import Column, String, Integer, JSON, DateTime
from datetime import datetime
from app.db.database import Base

class IntentDB(Base):
    __tablename__ = "intents"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    intent_type = Column(String, nullable=False)
    enterprise_id = Column(String, nullable=False)
    status = Column(String, default="acknowledged")
    characteristics = Column(JSON, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)