from sqlalchemy import Column, Integer, String, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.database.base import Base

class AdInput(Base):
    __tablename__ = "ad_inputs"

    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"), index=True, nullable=False)
    
    ad_type = Column(String(20), nullable=False)
    ad_copy = Column(Text, nullable=False)
    competitor_url = Column(String(2048), nullable=True)
    screenshot = Column(String(512), nullable=True)
