from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from app.database.base import Base
from app.utils.time import utc_now
import datetime

class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    public_id = Column(String(20), unique=True, index=True, nullable=False)
    status = Column(String(20), default="draft", nullable=False)
    ad_type = Column(String(20), nullable=False)
    ad_copy = Column(Text, nullable=False)
    landing_url = Column(String(2048), nullable=False)
    competitor_url = Column(String(2048), nullable=True)
    screenshot = Column(String(512), nullable=True)
    title = Column(String(255), nullable=True)
    
    overall_score = Column(Integer, nullable=True)
    executive_summary = Column(Text, nullable=True)
    
    scores_json = Column(JSON, nullable=True)
    strengths_json = Column(JSON, nullable=True)
    weaknesses_json = Column(JSON, nullable=True)
    opportunities_json = Column(JSON, nullable=True)
    before_after_json = Column(JSON, nullable=True)
    matrix_json = Column(JSON, nullable=True)
    sections_json = Column(JSON, nullable=True)
    
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)
