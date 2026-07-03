from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database.base import Base

class Experiment(Base):
    __tablename__ = "experiments"

    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"), index=True, nullable=False)
    public_id = Column(String(20), unique=True, index=True, nullable=False)
    
    hypothesis = Column(Text, nullable=False)
    variation = Column(Text, nullable=False)
    metric = Column(String(255), nullable=False)
    expected_lift = Column(String(100), nullable=False)
