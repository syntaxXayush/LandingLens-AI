from sqlalchemy import Column, Integer, String, JSON, DateTime
from app.database.base import Base
from app.utils.time import utc_now

class Settings(Base):
    __tablename__ = "settings"

    id = Column(Integer, primary_key=True, index=True)
    workspace_name = Column(String(255), default="My Workspace", nullable=False)
    api_key = Column(String(255), nullable=True)
    notifications_json = Column(JSON, nullable=True)
    
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)
