from sqlalchemy import Column, Integer, String, DateTime
from app.database.base import Base
from app.utils.time import utc_now

class History(Base):
    __tablename__ = "activity_log"

    id = Column(Integer, primary_key=True, index=True)
    actor = Column(String(100), nullable=False)
    action = Column(String(255), nullable=False)
    target = Column(String(255), nullable=False)
    icon = Column(String(20), nullable=False)
    
    created_at = Column(DateTime(timezone=True), default=utc_now, index=True, nullable=False)
