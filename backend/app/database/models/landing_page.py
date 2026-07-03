from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from app.database.base import Base
from app.utils.time import utc_now

class LandingPage(Base):
    __tablename__ = "landing_pages"

    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"), index=True, nullable=False)
    
    url = Column(String(2048), nullable=False)
    title = Column(String(512), nullable=True)
    meta_description = Column(Text, nullable=True)
    hero_text = Column(Text, nullable=True)
    
    headings_json = Column(JSON, nullable=True)
    paragraphs_json = Column(JSON, nullable=True)
    cta_json = Column(JSON, nullable=True)
    pricing_text = Column(Text, nullable=True)
    trust_badges_json = Column(JSON, nullable=True)
    testimonials_json = Column(JSON, nullable=True)
    forms_json = Column(JSON, nullable=True)
    buttons_json = Column(JSON, nullable=True)
    images_json = Column(JSON, nullable=True)
    faq_json = Column(JSON, nullable=True)
    
    footer_text = Column(Text, nullable=True)
    raw_html = Column(Text, nullable=True)
    
    scraped_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
