from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database.base import Base

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"), index=True, nullable=False)
    public_id = Column(String(20), unique=True, index=True, nullable=False)
    
    problem = Column(Text, nullable=False)
    why = Column(Text, nullable=False)
    fix = Column(Text, nullable=False)
    expected_lift = Column(String(100), nullable=False)
    confidence = Column(Integer, nullable=False)
