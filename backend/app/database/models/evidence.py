from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database.base import Base

class Evidence(Base):
    __tablename__ = "evidence_items"

    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"), index=True, nullable=False)
    public_id = Column(String(20), unique=True, index=True, nullable=False)
    
    priority = Column(String(10), nullable=False)
    title = Column(String(255), nullable=False)
    problem = Column(Text, nullable=False)
    evidence = Column(Text, nullable=False)
    impact = Column(Text, nullable=False)
    recommendation = Column(Text, nullable=False)
    
    confidence = Column(Integer, nullable=False)
    confidence_note = Column(Text, nullable=True)
